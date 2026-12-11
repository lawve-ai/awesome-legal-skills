# QC and Production — The Second Look and the Door

Read at Stage 5 (second look) and Stage 7 (produce). The organizing idea: **errors are assumed.** The first review will miscode something; the assembly step will pick up a wrong file eventually; a redaction will be drawn as a rectangle instead of burned. The second look and the door checklist are not ceremony — they are the layers that catch what the first layer missed. The Sedona Conference's *Commentary on Defense of Process* (2016) frames it correctly: reasonableness is judged on the process you can show, ex ante, not on hindsight perfection.

Contents: §1 The second look · §2 Sampling the cull · §3 Search-term validation · §4 Redaction integrity · §5 The door checklist · §6 Assembly mechanics · §7 The defensibility memo · §8 After it ships

---

## §1 The second look (Stage 5)

Independent means a second reviewer where the firm has one; where it doesn't, the same attorney on a different day, working from the checklist rather than memory, reviewing against the coding rather than re-reading cold. Four components, all recorded in `qc/`:

**1a. Privilege calls, both directions.**

- *Withhold/redact → re-examine.* For each: is it actually a communication for the purpose of legal services (or work product prepared in anticipation), or is it business/ordinary-course with a lawyer cc'd? Any third party in the circle? Does the log entry as drafted prove the elements? Over-designation is not the safe direction — it invites log challenges, in camera review, and credibility loss on the calls that matter. *In re E.I. DuPont*, 136 S.W.3d 218 (Tex. 2004) (prima facie proof required when challenged).
- *Produce → re-sweep.* Run the full matter screen (`priv_screen.py`) over everything coded produce. Expected hits: zero. Every hit is either a miscode or a documented, deliberate release (e.g., waived thread, 511(a) analysis done). This direction is the disaster-prevention direction; it is never skipped, whatever the volume.

**1b. Sensitive-document pass.** The handling attorney personally reads every document flagged `sensitive` that is going out: harmful admissions, prior injuries, impeachment material, intimate content. Output per document: (i) confirm produce (almost always), (ii) designation and redaction decisions, (iii) a line in the sensitive-doc memo so valuation, mediation posture, and deposition prep absorb it before opposing counsel raises it. The pass creates knowledge; it never creates a withhold. If an attorney concludes something flagged here is actually withholdable, that is a privilege/objection decision made under §1a and Stage 6 paperwork — through the front door.

**1c. `needs_attorney` queue to zero.** Nothing ships and nothing is culled while any document is coded `needs_attorney`.

**1d. Decision log.** Close calls, with reasoning, contemporaneously — the interpretation calls, the released screen hits, the family splits, the proportionality lines drawn. One paragraph each. This becomes the affidavit skeleton if any of it is challenged.

## §2 Sampling the cull

The not-responsive pile is the certification's blind spot: no one is planning to read it again. Sample it before it's final:

- Draw a random sample of documents coded `not_responsive` (at small-firm volumes: ~10% capped at 100, floor of 25, or all of it when the cull is under 25 — adjust with counsel's judgment and record the choice).
- Blind-review the sample against the response map. Any responsive document found → recalibrate (fix the term, the date filter, or the coder's understanding of the request), then re-review the affected slice, then re-sample.
- Record sample size, method, hit count, and disposition in the defensibility memo. A clean sample is affirmative evidence of a reasonable process; a dirty sample caught in QC is a correction; a dirty cull found by opposing counsel is a 193.6/26(g) problem.

This is elusion testing scaled to small collections — the same logic validation protocols use in TAR matters (*In re Broiler Chicken Antitrust Litig.* (N.D. Ill. 2018)), without the machinery.

## §3 Search-term validation

Where search terms did culling or routing work: keep the term list versioned; run hit reports per term; sample false positives before killing a noisy term; sample non-hits before trusting the list (that is *Victor Stanley*'s holding about privilege screens, and it generalizes: an untested search is an untestable certification, 250 F.R.D. 251, 259–63 (D. Md. 2008)); log every iteration in the memo.

## §4 Redaction integrity

The failure mode is famous: a black rectangle drawn over live text, which copy-paste defeats — the Manafort filing (2019) is the standing example. The rule: **a redaction is complete only when the underlying text does not exist in the delivered file.**

Verification (scripted in `build_production.py`, verified by a human):

1. Flatten redacted pages to image; regenerate the text layer by OCR of the redacted image only.
2. Text-search the final production files for the redacted strings and screen terms (`priv_screen.py --leak-check`). Expected hits: zero.
3. Spot-open redacted documents and attempt select/copy over the redaction boxes.

For any native files produced: check hidden content — tracked changes, comments, hidden rows/columns, speaker notes, embedded objects — and scrub per the ESI protocol *without* stripping metadata fields the protocol requires be produced. When in doubt, produce the rendered PDF and preserve the native for inspection on request.

## §5 The door checklist (nothing ships without it)

Run in order; initial each line in the QC report:

1. **Validation clean:** `build_production.py` reports no produce+privilege conflicts, no unmapped produced documents, no `needs_attorney` residue.
2. **Bates continuity:** unbroken, unique, correct prefix, no collision with prior volumes.
3. **Family completeness:** every produced parent's attachments produced or slip-sheeted with the withholding basis; no orphan attachments.
4. **Redactions burned:** §4 verification run and clean.
5. **Leak check:** screen sweep over the final assembled set — zero unexplained hits. (Yes, again. The screen ran at Stage 3 over the collection; this run is over the exact bytes leaving the building. Assembly bugs, late adds, and wrong-file-attached errors happen between the two.)
6. **Designations:** protective-order legends present on designated documents; spot-check that designations match coding.
7. **Manifest:** file count, page count, and hashes match the media/transfer package; the production log records volume, Bates range, date, method, recipient.
8. **Withholding paperwork synced:** every `withhold`/`redact` row is on the log or carries a `log_exempt` basis; the withholding statement or log matches the coding exactly.
9. **The transfer itself:** the delivery package contains this volume and nothing else. Open the zip/link contents and read the file list before sending — the Jones production was a transfer error. Password-protect or use expiring links for sensitive volumes; confirm the recipient address.
10. **Certification review:** counsel reads the response + production summary and asks the 191.3(c)/26(g) question one final time.

## §6 Assembly mechanics

- **Bates:** `<PREFIX>-######` (prefix from `matter-config.yaml`, e.g., `SIMPSON-000001`), stamped lower-right by default, sequential across volumes, assigned once and never reused. Withheld documents consume no Bates number (they get log numbers); slip sheets do.
- **Confidentiality legends** stamped opposite corner (lower-left), text per the protective order's exact defined terms.
- **Non-PDF sources:** images and message threads render to PDF for the stamped set; the export files and natives are preserved in `collection/` and offered on request per the stated form of production.
- **Slip sheets** for withheld family members: one page, Bates-stamped, "Document withheld — see privilege log entry PRIV-0xx" (or "withheld per objection to Request No. x — see response").
- **Volume folder:** `productions/VOL001/` containing the stamped PDFs, `manifest.csv` (Bates range, source doc_id, hash, designation, requests), the QC report, and the transmittal letter.

## §7 The defensibility memo

One running document (`defensibility-memo.md`), updated at every stage, work-product headed. Contents: sources mapped and their disposition; hold instructions sent/confirmed (dates); collection methods per source; screen configuration and validation results; term iterations; sampling results; the decision log; production events; snap-back events if any. It is written contemporaneously because that is when it has evidentiary value — *Commentary on Defense of Process*, Principle 13 (courts need a factual record), and because a challenge under 26(g)/191.3 is answered with this memo or with nothing.

## §8 After it ships

- Update `production-index.json`: volume, Bates range, request mapping, designation counts.
- Re-emit the index files to the user to save (the persistence rule).
- Calendar: the Texas log request could arrive any day (15-day fuse once it does); supplementation triggers reviewed at 30/60/90-day intervals and at trial-minus-45.
- Feed the sensitive-doc memo to mediation/deposition prep — the point of knowing first is using the head start.
