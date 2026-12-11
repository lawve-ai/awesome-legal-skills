---
name: "defensive-document-review"
description: "Collects, reviews and produces your own client's documents in response to discovery: legal hold and collection plan, responsiveness coding against each request, privilege review and log, quality control, and a Bates-numbered production. Use when a client must respond to requests for production or needs a privilege log. Does not mine the other side's production for hot documents; use offensive-document-review for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Defensive Document Review

The offensive skill asks "what in here wins my case?" **This skill asks the producing party's questions: "what must go out, is it safe to send, and can I sign the certification?"**

The job, in priority order:

1. **Identify, reasonably, the non-privileged documents responsive to each request.** The standard is not perfection — it is the signing certification: a complete response "based on all information reasonably available … after a reasonable inquiry." Tex. R. Civ. P. 193.1, 191.3(c); Fed. R. Civ. P. 26(g)(1). Counsel signs it personally, and sanctions for a false certification are mandatory in federal court. Fed. R. Civ. P. 26(g)(3).
2. **Let nothing privileged leave.** One raw phone export produced unscreened is how Alex Jones's counsel handed opposing counsel two years of his client's texts and then blew the ten-day snap-back. Screen first, screen again at the door.
3. **Protect the client's own evidence.** An untimely-produced document is an *excluded* document — Tex. R. Civ. P. 193.6 makes exclusion automatic, and Fed. R. Civ. P. 37(c)(1) is close behind. The defensive review guards the admissibility of everything the client will need at trial. Under-production hurts the client twice.
4. **Produce the harmful documents too.** "Bad for the case" is not a privilege. Tex. Disciplinary R. 3.04(a) forbids concealing documents with evidentiary value. The sensitive-document pass exists so the attorney *knows before opposing counsel does* — never so anything gets buried.
5. **Keep a durable index** so response set 3 builds on sets 1–2, and the supplementation duty has a memory.

Every output is attorney work product for the reviewing lawyer's judgment. A screen hit is a **lead, not a coding decision**. A document is privileged, responsive, or produced only when a human says it is.

---

## Requirements

- Python 3.9 or later. Install script packages with `pip install pyyaml pdfplumber pdf2image pypdf reportlab`.
- For OCR of scanned pages: Tesseract and Poppler (`apt install tesseract-ocr poppler-utils` or `brew install tesseract poppler`).
- The client's documents available locally.

## Stage 0 — Posture: read the requests before touching a document

Ask for, or reconstruct from the file:

| Input | Why it matters |
|---|---|
| The RFPs (every set, verbatim) | The unit of work. Every coding decision maps to a request number |
| Live pleading + answer | Responsiveness turns on the claims and defenses actually in the case |
| Scheduling order / DCP | Response deadline, discovery period, trial date (the 193.5 30-day presumption runs from it) |
| Protective order / ESI order | Designation tiers, form of production, privilege-log protocol, 502(d) |
| Forum | TRCP or FRCP mechanics — they differ where it hurts (see the clock table) |
| Prior responses & productions | What was promised, what's already out, what Bates number is next |
| Required disclosures already due | Tex. R. Civ. P. 194.2(b)(6), (10)–(11) and Fed. R. Civ. P. 26(a)(1) overlap the RFPs; E.D. Tex. Local Rule CV-34 adds request-triggered medical/wage authorization duties |

Then build the **response map**: one line per request — plain-English scope as reasonably interpreted, objection candidates with their stated reasons, and what a responsive document would look like. Read `references/responding-rules.md` before drafting any objection; boilerplate is waiver in both forums.

**The clock table — calendar these the day the requests arrive:**

| Event | Texas | Federal |
|---|---|---|
| Written response + production | 30 days after service (196.2(a)) | 30 days after service; early-served requests run from the 26(f) conference (34(b)(2)(A), 26(d)(2)) |
| Privilege log | Only if requested, then **15 days** (193.3(b)) | Per the 26(f)/scheduling-order protocol — negotiate it (26(f)(3)(D), 16(b)(3)(B)(iv), both amended eff. Dec. 1, 2025) |
| Snap-back / clawback | **10 days from actual discovery** of the inadvertent production, by amended response (193.3(d)) | "Promptly" (FRE 502(b)(3); 26(b)(5)(B)) — get a 502(d) order so it never turns on reasonableness |
| Produce after objection overruled | 30 days after ruling (193.4(b)) | As ordered |
| Supplementation | "Reasonably promptly"; <30 days before trial presumed NOT prompt (193.5(b)) | "In a timely manner" (26(e)(1)(A)) |

---

## The pipeline

```
Stage 0  POSTURE ............ read the requests, calendar the clocks, build the response map.
Stage 1  PRESERVE + COLLECT . hold instructions to the client, source-map interview,
                              SUPERVISED self-collection, provenance log.
Stage 2  INTAKE .............. normalize, dedupe, inventory, thread the messages.  scripted.
Stage 3  PRIVILEGE SCREEN .... counsel filter FIRST — before responsiveness, before anything.
Stage 4  RESPONSIVENESS ...... code every document against every request. judgment work.
Stage 5  SECOND LOOK ......... independent QC: privilege both directions, sensitive-document
                              pass, cull sampling.  a different reviewer, or a different day.
Stage 6  PAPER ............... written responses & objections, withholding statement or log.
Stage 7  PRODUCE ............. Bates, legends, redactions burned, leak check, transmittal.
Stage 8  SUPPLEMENT .......... the duty is ongoing. tracker + triggers.
```

Stages 2, 3, and 7 are mechanical and scripted. Stages 1, 4, 5, and 6 are judgment. Spend the budget there.

### Stage 1 — Preserve and collect (counsel's job, not the client's)

Unsupervised self-collection by an interested party draws sanctions — the certification requires counsel's "knowledge of, supervision over, or participation in" the search. *EEOC v. M1 5100 Corp.* (S.D. Fla. 2020); *DR Distributors, LLC v. 21 Century Smoking, Inc.*, 513 F. Supp. 3d 839 (N.D. Ill. 2021) (oral hold + client self-collection + no follow-up = fees against client *and* counsel). What a small firm can do, and this skill does, is **guided self-collection**: written hold instructions the day representation begins (auto-delete OFF, old phones kept, social media frozen — deletion is a sanctions event, *Allied Concrete Co. v. Lester* (Va. 2013)); a recorded source-map interview; written per-source collection steps the client executes while supervised; and an attorney verification pass against the source map.

Read `references/collection-playbook.md`. It has the hold letter, the interview checklist, per-source mechanics (iPhone/Android texts, Gmail Takeout, DYI exports, photos with EXIF intact, portals), and the provenance log every item gets.

### Stage 2 — Intake

Run `scripts/intake_collection.py`. It ingests the collection folder — PDFs (OCR fallback), images (EXIF dates preserved), .eml/.mbox email, iMazing-style CSV message exports, SMS Backup & Restore XML, WhatsApp chat exports, Facebook/Instagram DYI JSON, office documents — then dedupes by hash, threads messages into reviewable conversation documents, and emits:

- `work/collection.csv` — one row per logical document, with source, participants, dates, provenance
- `work/coding.csv` — the coding workbook, one empty row per document (**this file is precious**; it accumulates attorney decisions and is never regenerated over)
- The inventory report the intake script writes to the collection folder — counts, date histograms, source coverage, gaps to chase

Coverage check before moving on: every source in the source map either appears in the inventory or has a written reason why not. A source mapped but not collected is tomorrow's "reasonable inquiry" problem.

### Stage 3 — Privilege screen (before responsiveness, always)

**Why this order:** a document coded responsive on Monday and screened Thursday is a document that can slip out in between. Screen first, so everything downstream carries its privilege flag with it.

Fill in `assets/matter-config.yaml` — every attorney, staffer, firm domain, and **firm phone number** (text collections make phone numbers the highest-value screen term), prior and consulted counsel, experts, funding entities. Then run `scripts/priv_screen.py`. It sweeps participants *and* body text against the matter config plus the generic bank in `assets/priv-terms.yaml`, and emits `work/priv-queue.csv` (potentially privileged — human review required both to confirm and to release) and `work/sensitive-queue.csv` (PII, medical/mental-health, financial, intimate content — designation and redaction candidates).

The traps the screen is built for, from `references/privilege-review.md`: the client's phone export contains texts **with this firm**; the Gmail Takeout contains the intake thread; the diary the client kept *at counsel's request* is work product while the symptom log kept for the doctor is not; the funding file; the consulted-but-not-retained lawyer (still privileged). Families travel together: an attachment is never dispositioned apart from its parent.

### Stage 4 — Responsiveness coding

Work request-by-request from the response map, document-by-document in `coding.csv`. The discipline:

- **Reasonable interpretation, recorded.** Where a request is ambiguous, write down the interpretation used — it goes in the response ("Plaintiff interprets this request to mean…") and it is the defense when scope is later fought.
- **Code to the request number**, not to a vibe of relevance. `responsive_to: "2;7"` or it didn't happen.
- **Withholding is a decision with paperwork.** Anything withheld on objection requires the objection to say so (Fed. R. Civ. P. 34(b)(2)(C)); anything withheld as privileged goes through the 193.3(a) withholding statement or the log protocol. Nothing is ever silently dropped.
- **Not-responsive is a coding, not a shrug.** The cull gets sampled in Stage 5.
- **Flag sensitive while coding** — harmful admissions, prior injuries, impeachment risks, embarrassing content. Producing them is (almost always) mandatory; being surprised by them is optional.

Proportionality belongs to the producing party too: an individual plaintiff resists forensic phone imaging and all-accounts fishing with *In re Weekley Homes* (Tex. 2009) and its federal cousins, and offers the targeted export instead. The fights that recur — medical scope, tax returns, social media — are pre-briefed in `references/responding-rules.md` § The usual fights.

### Stage 5 — Second look (the stage that earns its existence at the door)

Independent QC before anything is papered or produced — a second reviewer where the firm has one, the same attorney on a different day with a checklist where it doesn't. Read `references/qc-and-production.md` § Second look. Four moves:

1. **Privilege, both directions.** Every withhold/redact call re-examined against the elements (was it legal advice, or business? was a third party on the thread?) — over-designation invites log fights and in camera review. Every *produce* call re-swept with the full screen. The second direction is the one that prevents disasters.
2. **Sensitive-document pass.** The handling attorney personally reads every sensitive-flagged document going out. This feeds valuation, deposition prep, and the no-surprises rule. It is a knowledge pass, never a suppression pass.
3. **Sample the cull.** Random sample of not-responsive codings and search non-hits (elusion at small scale). Responsive documents surfacing in the sample means recalibrate and re-review, and the sample results go in the defensibility memo either way. *Victor Stanley* teaches that an untested screen is an indefensible one.
4. **Decision log.** Close calls and their reasoning, contemporaneously. Reasonableness is judged ex ante — the memo is the evidence. The Sedona Conference, *Commentary on Defense of Process* (2016).

### Stage 6 — Paper

Draft from `references/output-templates.md`: responses and objections (forum-correct), the withholding statement (Texas) or privilege log (per protocol), interpretation statements, and the 34(b)(2)(C) withholding disclosures. Objection craft rules live in `references/responding-rules.md`; log craft in `references/privilege-review.md` § The log. Texas quirk that saves hours: privileged attorney-litigation communications created after counsel was consulted about *this* claim need no withholding statement and no log at all. Tex. R. Civ. P. 193.3(c). Federal practice gets the same result only if the 26(f) protocol says so — say so.

### Stage 7 — Produce

Run `scripts/build_production.py`. From `coding.csv` it validates (no produce+privileged conflicts, families complete, every produced doc mapped to a request), assembles the volume (Bates numbers with the matter prefix, confidentiality legends per the protective order, non-PDFs rendered to PDF, withheld-family slip sheets), and emits the draft privilege log, production log entry, hash manifest, QC report, and transmittal letter.

Then the gate — no volume leaves without `references/qc-and-production.md` § The door checklist: Bates continuity, family completeness, **redaction burn-in verified by text-searching the redacted output** (a black rectangle over live text is the Manafort filing), leak check (`priv_screen.py --leak-check` over the final set — expected hits: zero), designation spot-check, manifest counts matching the media.

### Stage 8 — Supplement

The response is a snapshot; the duty is a subscription. Every new client document, new provider, new employer, new social post is a supplementation trigger. `production-index.json` carries the tracker; review it at every session start and before every deadline. The 30-day-before-trial presumption (193.5(b)) means the practical cutoff is trial-minus-45. What isn't timely produced, the client doesn't get to use — 193.6(a) says "may not introduce," and means it.

---

## The coding schema

One row per document in `work/coding.csv`. The columns that matter:

| Column | Values | Rule |
|---|---|---|
| `resp_status` | `responsive` / `not_responsive` / `needs_attorney` | Nothing ships, and nothing is culled, while `needs_attorney` |
| `responsive_to` | request numbers, `;`-separated (`"2;7"`) | Empty iff not_responsive |
| `privilege` | `none` / `ac` / `wp` / `ac+wp` / `spousal` / `medical` / `funding` / `other` | A claim, pending attorney confirmation |
| `priv_action` | `produce` / `withhold` / `redact` | `withhold`/`redact` require `privilege` ≠ none and a log/statement path |
| `log_exempt` | `193.3(c)` / `protocol` / *(empty)* | Why a withheld doc isn't on the log |
| `sensitive` | *(empty)* / short reason | Triggers the Stage 5 attorney read |
| `designation` | *(empty)* / `CONFIDENTIAL` / `AEO` | Per the protective order's definitions |
| `redact_pii` | `;`-separated: `ssn`,`acct`,`dob`,`minor`,`addr`,`med-unrelated` | Tex. R. Civ. P. 21c / Fed. R. Civ. P. 5.2 categories |
| `produce_status` | `pending` / `produced` / `withheld` / `supplemental` | Set by `scripts/build_production.py`, with Bates + volume |
| `coded_by` / `second_look_by` | initials + date | The certification trail |

Stage 5 is not complete until `second_look_by` is filled for every `withhold`, every `redact`, every `sensitive`, and the cull sample.

---

## The master index (persistence across sessions)

Load `references/master-index-protocol.md` at the start and end of every session, to find, merge and re-save the master index.

## Reference files

Read the one you need; don't load them all.

| File | Read it when |
|---|---|
| `references/responding-rules.md` | Stage 0 and 6 — deadlines, objection craft, forum differences, the usual fights, supplementation law |
| `references/collection-playbook.md` | Stage 1 — hold letter, source-map interview, per-source collection mechanics, provenance |
| `references/privilege-review.md` | Stages 3, 5, 6 — privilege catalog, screen construction, log craft, snap-back/clawback, waiver traps |
| `references/qc-and-production.md` | Stages 5 and 7 — second look, sampling, redaction integrity, the door checklist, defensibility memo |
| `references/index-schema.md` | Reading or writing `production-index.json` / `coding.csv` |
| `references/output-templates.md` | Producing any deliverable |

| Script | Does |
|---|---|
| `scripts/intake_collection.py` | Ingest the client collection, dedupe, thread messages, emit collection.csv + coding.csv + inventory |
| `scripts/priv_screen.py` | Privilege + sensitive sweep → queues; `--leak-check` mode for final-set verification |
| `scripts/build_production.py` | Validate coding, Bates-stamp and assemble the volume, draft log + transmittal + QC report |

`--help` on each. All stdlib + pdfplumber/pypdf/reportlab/Pillow/PyYAML; OCR via tesseract when a page has no text layer.

Related skills: `texas-civil-litigation` / `texas-federal-civil-litigation` for rule text, response-document formatting, and the Bearstone house style; `offensive-document-review` for the incoming side of the same matter (share the matter slug); `backdocket` to log deadlines and productions to the matter of record.

---

## Gotchas: working rules
- **Lead, not coding.** A screen hit means "look here," never "withhold this." The lawyer decides; the schema records who and when.
- **Nothing unscreened leaves. Ever.** The leak check runs on the final assembled set even when every document was individually screened — that redundancy is the point. The Jones production was a transfer mistake, and only the missed snap-back made it a catastrophe; assume mistakes and build the net.
- **Produce the bad ones.** If it's responsive and not privileged, it goes. The sensitive flag routes it to the attorney's eyes first, and that is all the flag does.
- **The certification is the standard.** When deciding how much review is enough, ask the 191.3(c)/26(g) question: could counsel sign, today, that this response is complete and correct after reasonable inquiry? If the honest answer is no, the gap goes on the record and gets closed — an honest "still collecting from source X, supplementing by [date]" beats a false certificate.
- **Interpretations in writing.** Every scope call that narrows a request is stated in the response, not held in reserve.
- **Snap-back is a fire drill, not a memo.** Inadvertent production discovered → tell the user immediately, draft the 193.3(d) amended response (identify + assert) or the 502(b)/26(b)(5)(B) notice the same day. "Please disregard" creates no legal duty on anyone.
- **Deadlines ride every deliverable.** Response due dates, the 15-day log clock, the 10-day snap-back, trial-minus-30: surface the applicable clock in every summary.
- **Show the funnel math.** "1,912 items collected → 1,540 after dedupe → 483 responsive → 61 privileged (57 log-exempt) → 422 produced (VOL001, SIMPSON-000001–001206)" tells the lawyer what the certification is standing on. A bare "production's ready" hides it.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `offensive-document-review`: Offensive Document Review: Find the Hot Docs

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
