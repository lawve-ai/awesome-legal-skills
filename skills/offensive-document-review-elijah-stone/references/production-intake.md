# Production Intake and Audit

## Contents

- [What arrived?](#what-arrived)
- [Load-file productions](#load-file-productions)
- [The PDF stack (no load file)](#the-pdf-stack-no-load-file)
- [Field alias normalization](#field-alias-normalization)
- [The audit checklist](#the-audit-checklist)
- [Bates](#bates)
- [Deficiency practice](#deficiency-practice)
- [Rule hooks](#rule-hooks)


Everything for Pass 0. Read before ingesting any new volume.

**Contents**
- [What arrived?](#what-arrived)
- [Load-file productions](#load-file-productions)
- [The PDF stack](#the-pdf-stack-no-load-file)
- [Field alias normalization](#field-alias-normalization)
- [The audit checklist](#the-audit-checklist)
- [Bates](#bates)
- [Deficiency practice](#deficiency-practice)
- [Rule hooks](#rule-hooks)

---

## What arrived?

Triage the delivery before touching content:

| Shape | Typical source | Path |
|---|---|---|
| `VOL001/` with `DATA/`, `IMAGES/`, `NATIVES/`, `TEXT/`, `LOADFILES/` | Relativity, Everlaw, Concordance, iPro export | Load-file path |
| `.dat` + `.opt` (+ natives) | Standard Concordance production | Load-file path |
| `.dii` | Summation | Load-file path |
| One giant Bates-stamped PDF | Small-firm defense counsel, insurers, hospitals, most subpoena returns | PDF-stack path |
| Folder of per-document PDFs, Bates-named | Mid-size defense firm without a vendor | PDF-stack path |
| Loose files, no Bates | Non-party subpoena return, records custodian, client's own files | Assign internal control numbers |
| Paper / scans | Older matters, medical records | OCR, then PDF-stack path |

**Realism note:** in plaintiff-side practice the PDF stack is the norm, not the exception. `intake_production.py` treats it as a first-class input, not a degraded one. A production with no load file is also itself a **deficiency data point** if an ESI protocol required otherwise — note it, then get on with the work.

Record on arrival, always: date received, transmittal method, cover letter, what RFPs it purports to answer, confidentiality designations, and whether it was timely. All of that is `master-index.json` → `productions[]`.

---

## Load-file productions

A production package is typically three things bound together:

- **`.DAT`** — the Concordance metadata load file. One document per line, first line is headers. This is the packing slip: it enforces that every document has a unique identifier, usually the Bates number.
- **`.OPT`** — the Opticon image cross-reference. One **page** per line, mapping Bates → image path, with a document-break flag. This is what tells you where document 1 ends and document 2 begins in a single-page TIFF world. (`.LFP` is the IPRO analogue.)
- **Natives / images / text** — the content, usually named by Bates.

**Delimiters.** Concordance DAT files do not use commas. The convention is ASCII control characters, which look like garbage in a text editor and break naive CSV parsers:

| Role | ASCII | Char |
|---|---|---|
| Field separator | 20 | `¶` (pilcrow) |
| Text qualifier | 254 | `þ` (thorn) |
| Multi-value / newline | 174 | `®` (registered) |

`intake_production.py` sniffs for these and falls back to comma/tab. If a DAT looks mangled, check the delimiter first — that's the bug 90% of the time.

**OPT format:** `BatesNumber,VolumeLabel,ImagePath,DocumentBreak,PageCount,,` — the document-break flag (`Y` on the first page of each document) is how you reconstruct document boundaries and verify the page count the DAT claims.

**Field checks that matter:**
- Does every DAT row have an image/native/text path that actually resolves on disk? Broken paths = a re-production request.
- Does `BEGATTACH`/`ENDATTACH` describe families that are actually all present?
- Does the DAT row count match the delivered document count and the OPT document breaks? Mismatch = something didn't make it.

---

## The PDF stack (no load file)

You have to build the index the producing party didn't give you.

`intake_production.py --mode pdf` does this:

1. **Text layer test** per page. If absent → OCR via tesseract (flag the volume as OCR-derived; every quote from it needs verification against the image).
2. **Bates recognition.** Regex the stamp from the page margins — pattern is usually `PREFIX` + zero-padded digits (`DEF-0001234`, `SMITH 000045`, `ABC_00001`). The script auto-detects the dominant pattern, prefix, and pad width from the corpus rather than guessing.
3. **Document boundary inference.** No `.OPT`, so infer. Signals, in order of reliability:
   - Bates discontinuity (a jump) — strongest
   - Page-1 markers: letterhead, `From:`/`To:`/`Subject:` header block, "Page 1 of N", a new form number, a signature block on the prior page
   - Layout change (font/margin shift), blank-page separators
   - **Always mark inferred boundaries as inferred.** Report the confidence. A wrong boundary produces a wrong Bates range on an exhibit, which is an embarrassment in front of a judge.
4. **Email header parsing** where present → From/To/CC/Date/Subject, so the corpus becomes queryable like a real load file.
5. **Emit** a synthetic DAT-equivalent (`documents.csv`) so downstream passes don't care which path you came from.

---

## Field alias normalization

Every platform names fields differently. Normalize on ingest or nothing downstream works. The DAT you receive will use *some* of these:

| Canonical | Seen as |
|---|---|
| `beg_bates` | BEGDOC, BEGBATES, PRODBEG, BATESBEGIN, BEGNO, STARTBATES, DOCID, Bates Begin |
| `end_bates` | ENDDOC, ENDBATES, PRODEND, BATESEND, ENDNO |
| `beg_attach` | BEGATTACH, ATTRANGE, BEGFAMILY, ATTACHRANGE |
| `end_attach` | ENDATTACH, ENDFAMILY |
| `custodian` | CUSTODIAN, CUSTODIANS, SOURCE, OWNER, ALLCUSTODIANS |
| `author` | AUTHOR, FROM, EMAIL FROM, SENDER, DOCAUTHOR |
| `recipients` | TO, EMAIL TO, RECIPIENT, RECIPIENTS |
| `cc` / `bcc` | CC, EMAIL CC / BCC, EMAIL BCC |
| `date_sent` | DATESENT, SENTDATE, DATE SENT, SENT |
| `date_created` | DATECREATED, CREATEDATE, DOCDATE, DATE |
| `date_modified` | DATELASTMOD, LASTMODIFIED, DATEMOD, MODDATE |
| `subject` | SUBJECT, EMAIL SUBJECT, TITLE, DOCTITLE |
| `filename` | FILENAME, FILE NAME, DOCFILENAME, NATIVEFILENAME |
| `file_ext` | FILEEXT, EXTENSION, FILETYPE, DOCEXT |
| `page_count` | PGCOUNT, PAGES, PAGECOUNT, NUMPAGES |
| `md5` | MD5HASH, HASH, MD5, SHA1 |
| `native_path` | NATIVELINK, NATIVEPATH, LINK, FILEPATH |
| `text_path` | TEXTPATH, TEXTLINK, OCRPATH, EXTRACTEDTEXT |
| `confidentiality` | CONFIDENTIALITY, DESIGNATION, CONFDESIGNATION |
| `redacted` | REDACTED, REDACTION, HASREDACTIONS |

The script's alias table is extensible — add to `FIELD_ALIASES` when a new platform shows up. **Unmapped fields are never dropped**; they're preserved under `extra` so nothing is lost silently.

---

## The audit checklist

Run every item on every volume. Each failure is a letter, a topic, or a motion.

**Completeness**
- [ ] Bates range continuous? Every gap logged with its exact span.
- [ ] Volume count matches the cover letter / transmittal?
- [ ] DAT rows == documents delivered == OPT document breaks?
- [ ] Every referenced path resolves?
- [ ] Every family complete? (parent+all attachments)
- [ ] Any RFP with **zero** responsive documents? Is that plausible, or is it a hole? (See `issue-spotting.md` § Negative Space.)

**Form**
- [ ] Complies with the ESI protocol / RFP-specified form? If none specified: Fed. R. Civ. P. 34(b)(2)(E)(ii) — a form in which it is ordinarily maintained or a reasonably usable form. Texas: Tex. R. Civ. P. 196.4.
- [ ] Spreadsheets native, or flattened to image? (Formulas = facts.)
- [ ] Text searchable? Scanned-without-OCR is a deficiency.
- [ ] Color where color carries meaning (photos, highlighted docs, marked drawings)?
- [ ] Databases/structured data as usable exports, not screenshots?
- [ ] Modern attachments — cloud/hyperlinked documents actually produced, not just linked?

**Metadata**
- [ ] Which of the canonical fields are present? Absent?
- [ ] Do `date_created` values cluster on the collection date → **metadata not preserved**. Flag hard; per EDRM this may result in the failure to produce relevant data, raise questions about the entire collection, processing, and review process, and might lead to allegations of spoliation.
- [ ] Any `date_modified` inside the litigation or post-hold window?
- [ ] Custodian populated per document? "All custodians" lumping is a dodge.
- [ ] Hash values present (dedup verification, and integrity later)?

**Designations and privilege**
- [ ] Confidentiality designations consistent with the protective order? Over-designation is challengeable.
- [ ] Privilege log served? Contemporaneous? Element-complete per entry?
- [ ] Redactions logged with a basis? Any redaction on a non-privileged basis (e.g., "irrelevant") — usually improper absent an order.
- [ ] Any **apparently privileged document inadvertently produced**? → **STOP. Do not read further. Notify the lawyer immediately.** Clawback duties are immediate and personal; a reviewer who mines it creates a disqualification problem. Note the Bates and stop.

**Timing**
- [ ] Served on time? Late production is leverage.
- [ ] Rolling? Get the completion date in writing.
- [ ] Supplemental after a motion/hearing? That sequence is itself an argument.

---

## Bates

- **Continuity is a right, not a courtesy.** Gaps have exactly four explanations: (1) withheld as privileged — then it's on the log; (2) redacted/withheld as non-responsive — usually improper without agreement; (3) numbering artifact — they should say so; (4) nobody knows. Ask in writing. Track the answer in the deficiency log.
- **Ranges, never single numbers.** An exhibit is `DEF-0004412–0004415`. Citing only the first page invites "that's not what the document says."
- **Prefixes are evidence.** Different prefixes across volumes often mean different collections, different custodians, or a different vendor — and sometimes a different search that nobody told you about.
- **Never renumber a producing party's Bates.** Reference theirs; use your own control numbers only for unnumbered material, and label them distinctly (`BSL-CTRL-000123`) so nobody confuses them at a deposition.
- Cross-volume duplicates with *different* Bates numbers are normal. Cross-volume duplicates with different *content* are a finding.

---

## Deficiency practice

The audit's output is a letter. Speed is the whole point — a completeness assessment on day 1 becomes a meet-and-confer on day 3 and a motion on day 30. Sitting on it for six weeks converts a strong objection into "you waived it."

EDRM's guidance is to conduct a preliminary review of the data immediately upon receipt and provide a memo about what was received and an assessment as to completeness and ability to load the data — including what's missing and what it will cost to fix. That memo is the letter's skeleton.

Structure (template in `output-templates.md`):
1. What was received (volume, Bates range, count, date, format)
2. Each deficiency: **what was promised → what arrived → why the gap matters → what's requested → by when**
3. Cite the hook: the ESI protocol, the RFP, the rule, the agreement, the order
4. Offer to confer; propose a date; preserve the record

Keep it factual and specific. "Your production is deficient" gets a shrug. "Volume 2 skips DEF-0000422 through DEF-0000499; no privilege log entry corresponds to that range; please produce or log by August 1" gets a document or an admission.

**Sequence the asks.** Lead with the deficiency that unlocks the most — usually metadata or a missing custodian, not the one that's easiest to argue.

---

## Rule hooks

Verify current text with `texas-civil-litigation` / `texas-federal-civil-litigation` (both bundle the full rules) rather than relying on memory here.

**Federal**
- **Fed. R. Civ. P. 34(b)(2)(E)** — production procedures: (i) as kept in the usual course of business, or organized and labeled to correspond to the categories in the request; (ii) if no form specified, a form in which it is ordinarily maintained or a reasonably usable form; (iii) need not produce the same ESI in more than one form.
- **Rule 26(f)** / **Rule 16(b)(3)(B)(iii)** — the ESI protocol; the Committee Note to Rule 26(f)(3) contemplates that parties may be able to reach agreement on the forms of production, making discovery more efficient. If you negotiated a form, enforce it.
- **Rule 26(e)** — supplementation duty.
- **Rule 26(b)(5)(B)** / **Fed. R. Evid. 502(d)** — clawback; a 502(d) order is usually in the protective order. Know which regime governs before you touch a privileged stray.
- **Rule 37(e)** — ESI spoliation (prejudice → curative measures; intent to deprive → the serious sanctions).
- **Fed. R. Evid. 801(d)(2)** — an opposing party's statement offered against them, including one made by the party's agent or employee on a matter within the scope of that relationship and while it existed. This is the engine of the whole review.
- **Fed. R. Evid. 902(11)/(13)/(14)** — self-authentication of business records and electronic data by certification; plan for it, since there's no federal analogue to Tex. R. Civ. P. 193.7.

**Texas**
- **Tex. R. Civ. P. 196.3(c)** — produce as kept in the usual course of business or organize and label to correspond with the categories in the request.
- **Tex. R. Civ. P. 196.4** — electronic or magnetic data: requesting party must specify the form; responding party produces what's reasonably available in the ordinary course or objects; if compelled, the requesting party pays the reasonable expenses of extraordinary retrieval steps. **Specify the form in the RFP or you lose the argument later.**
- **Tex. R. Civ. P. 193.7** — production self-authenticates against the producing party unless they object within ten days of actual notice of intended use, stating a specific basis in good faith. **Give notice of intended use early and in writing** — it starts the clock and usually ends the authentication fight before it starts.
- **Tex. R. Civ. P. 193.3** — privilege assertion and the withholding statement; **193.3(d)** — the snap-back for inadvertent production.
- **Tex. R. Evid. 801(e)(2)** — statement by a party-opponent (not hearsay by definition).
- **Tex. R. Evid. 803(6)** / **902(10)** — business records and the affidavit route.
