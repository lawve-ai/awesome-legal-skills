---
name: "medical-records-and-chronology"
description: "Turns medical records into a verified, causation-focused treatment chronology, a billed, adjusted and paid summary under Texas paid-or-incurred rules, and an admissible records package with business-records and section 18.001 affidavits and their deadlines. Use when ordering, summarizing, auditing or proving up medical records or bills in an injury case. Does not evaluate medical-malpractice merits or Chapter 74 expert reports."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Medical Records & Chronology

Two things happen here, and they must not be confused. `bearstone-med-chrono` extracts encounters
and charge lines from a pile of PDFs and produces a draft timeline. **Everything that makes that
timeline legally useful happens after the tool exits** — the acquisition record that proves the
production is complete, the affidavits that make it admissible, the causation architecture that
survives a defense expert, and the billed-versus-paid arithmetic that determines what the jury may
even hear. Treat the tool output as a first-pass index, never as the work product.

## Requirements

- No connector or runtime required.
- The medical records and bills available to read; network access only when ordering records.
- The firm's private extraction tool described in `references/tool-interface.md` is not included. Extract by reading the records directly or with any extraction tool; every step after extraction works without it.

## When to use

Records have arrived (or need to be ordered) in any injury case: auto, premises, trucking,
catastrophic PI, wrongful death, UM/UIM, or the medical component of a first-party or comp claim.
Also use when auditing an existing chronology, preparing a § 18.001 affidavit package, answering a
defense attack on a treatment gap, or building the specials number for a demand.

Do not use for: medical-malpractice merit review (Chapter 74 expert reports are a different animal),
or DWC medical-dispute work — see `texas-workers-compensation`.

## Sourcing the law (mandatory)

midpage is the preferred source of law. Bundled text in the sibling `texas-civil-litigation` skill
governs the TRCP and TRE; everything codified (the Texas codes, U.S.C., C.F.R.) and **all case law**
come from midpage: `Midpage:searchLaws` → `Midpage:analyzeLaw` for statutes and regulations, `search` → `Midpage:analyzeCaseDocument` for cases. Never route a TRCP or TRE rule number through
`Midpage:searchLaws` — court-promulgated rules are not in the statute corpus and it will return codified
lookalikes. Read `references/legal-research-protocol.md` before the first citation in a session.

**Protagonist warning specific to this skill.** The controlling authority on medical damages —
*Haygood v. De Escabedo*, *In re K & L Auto Crushers*, *Guevara v. Ferrer* — is authority the
**plaintiff lost**. Know every word of it; never cite it in support of our position. See
`style-and-citation` (Protagonist Rule) and `references/billing-and-damages.md`.

## Workflow

**1 — Fix scope and authority before ordering anything.** Identify every provider, including ones
the client forgot: EMS, the ER's separate physician group, radiology reads, anesthesia, DME,
pharmacy. Decide the pre-incident look-back window and write down the reason for it; that number
gets attacked. Confirm the release satisfies Tex. R. Evid. 509(f) and HIPAA. See
`references/records-acquisition.md`.

**2 — Order on the right instrument.** Authorization for speed, records deposition on written
questions when a self-proving affidavit is the point, nonparty subpoena when the custodian is
hostile or the request is broad. The instruments and their tradeoffs are in
`references/records-acquisition.md`; track every request in `assets/records-inventory.csv`.

**3 — Intake QA before extraction.** Page-account every production against the custodian's page
count, log gaps in Bates or internal pagination, and quarantine illegible pages for re-request.
Garbage in produces a confident, wrong chronology. Run `references/qa-pass.md` §§ 1–2.

**4 — Run the tool.** From the repo root:
`npm run sample` on the synthetic fixture, `npm run dev` on the case. For real client PHI set
`USE_BEDROCK=true` so inference stays in the firm's AWS account. Full interface, env flags, the
`GAP_DAYS` threshold, and the tool's real failure modes are in `references/tool-interface.md`.

**5 — Attorney verification pass.** Every date and every dollar figure is checked against the source
page. Nothing from `chronology.md` goes into a demand, a disclosure, or a pleading until it has been
read against the record. Run `references/qa-pass.md` §§ 3–5 and `references/templates/chronology-qa-checklist.md`.

**6 — Rebuild for causation.** Re-sequence the verified timeline around the pre-incident baseline,
the mechanism, the first documented complaint, and the escalation to objective findings. Delineate
pre-existing conditions affirmatively — do not let the defense do it. Characterize every gap before
the defense characterizes it. See `references/causation-chronology.md`.

**7 — Build the damages number correctly.** The tool totals *charges*. Texas recovery is limited to
amounts actually paid or incurred. Separate billed, adjusted, and paid per provider before any
number leaves the office. See `references/billing-and-damages.md`.

**8 — Lock the predicate.** Serve the § 18.001 affidavits and the Rule 902(10) business-records
affidavits on the statutory clocks below. Missing these is how a proven case loses its specials.
See `references/predicate-and-affidavits.md` and `references/templates/business-records-affidavit.md`.

## Deadlines that drive everything (Texas state court)

| Obligation | Deadline | Authority |
|---|---|---|
| Initial disclosures — **all medical records and bills reasonably related** to the injuries, or an authorization in lieu; plus the amount and method of calculating economic damages | 30 days after the first answer or general appearance | Tex. R. Civ. P. 194.1(a), 194.2(a), (b)(4), (b)(10)–(11) |
| Serve § 18.001 affidavit on every other party | earlier of 90 days after defendant's answer **or** the offering party's expert-designation date | Tex. Civ. Prac. & Rem. Code § 18.001(d) |
| Same, for a provider who first treats **after** the answer | earlier of the offering party's expert-designation dates | § 18.001(d-1) |
| File notice with the clerk that the affidavit was served | when serving the affidavit | § 18.001(d-2) |
| Opponent's controverting counteraffidavit | earlier of 120 days after the answer **or** its expert-designation date | § 18.001(e); § 18.001(e-1) if the affidavit came under (d-1) |
| Serve the record **and** the business-records affidavit on each other party | at least 14 days before trial | Tex. R. Evid. 902(10)(A) |
| Records deposition on written questions — notice on the witness and all parties | at least 20 days before the deposition | Tex. R. Civ. P. 200.1(a) |
| Cross-questions and objections to direct questions | 10 days after service of notice + direct questions (redirect 5, re-cross 3) | Tex. R. Civ. P. 200.3(b) |
| Notice to produce under Rule 205.3, before the subpoena is served | at least 10 days | Tex. R. Civ. P. 205.2 |
| Nonparty production subpoena | reasonable time before the response is due and no later than 30 days before the end of the discovery period | Tex. R. Civ. P. 205.3(a) |
| Hospital's response to an authorization | not later than the 15th day after the request and fee are received | Tex. Health & Safety Code § 241.154(a) |
| Physician's response to a written request | not later than the 15th **business** day | Tex. Occ. Code § 159.006(d) |

Federal cases run on FRCP 26 and the district's scheduling order instead of Rule 194 — see
`texas-federal-civil-litigation`.

## Gotchas: decision rules
- **A gap is a fact, not a defect.** Every flagged gap gets an affirmative explanation in the file
  before the deposition: no insurance, work or childcare, provider waitlist, COVID-era closure,
  a course of prescribed home exercise, or genuine improvement followed by relapse. Silence is what
  converts a gap into a defense argument.
- **Never state a total from `bills.csv` as "medical specials."** It is a sum of charges. Convert it
  before it is spoken aloud.
- **A no-records affidavit is evidence, not a dead end.** Tex. R. Evid. 803(7) makes the absence of
  a record admissible to prove the matter did not occur, and Rule 902(10) covers a 803(7) affidavit.
  A clean "no records" from the pre-incident provider is affirmative proof of no prior treatment.
- **Undated encounters are the tool's blind spot.** They sort to the bottom of `chronology.md`, carry
  no gap arithmetic, and are excluded from the date range. Date them by hand or the timeline lies.
- **Two productions of one encounter double-count.** The tool does not deduplicate across files.
- **PHI never leaves the box unrouted.** `input/` and `out/` are gitignored; use `USE_BEDROCK=true`
  for real records. Never paste record text into a chat prompt or a commit.

## Reference files

- **`references/legal-research-protocol.md`** — the midpage-first research protocol: tool sequences,
  the bundled-rules-vs-midpage split, currency rules, verification gates, the two citation surfaces.
- **`references/tool-interface.md`** — the real `bearstone-med-chrono` interface: scripts, every env
  var and its default, input and output contracts, cost model, and the eight ways it silently
  produces an incomplete chronology.
- **`references/records-acquisition.md`** — the four ways records arrive, drafting a records DWQ,
  the nonparty subpoena mechanics, HIPAA's satisfactory-assurance and qualified-protective-order
  paths, privilege and the patient-litigant exception, statutory fee caps, and the no-records affidavit.
- **`references/predicate-and-affidavits.md`** — Rule 902(10) and 803(6)–(7), the § 18.001/§ 18.002
  package, what the affidavit does and does not prove, counteraffidavit attack and defense.
- **`references/causation-chronology.md`** — building the timeline for causation: baseline,
  mechanism, first complaint, objective findings; pre-existing condition delineation; the
  expert-required line; gap taxonomy and rebuttal.
- **`references/billing-and-damages.md`** — billed vs. adjusted vs. paid, § 41.0105 and *Haygood*,
  letters of protection, liens and subrogation, discovery on reasonableness, future care.
- **`references/qa-pass.md`** — the five-stage QA: page accounting, legibility, extraction
  reconciliation, duplicate detection, and the attorney verification sample.

## Assets

- **`assets/records-inventory.csv`** — the per-provider request/receipt/QA tracking log.
- **`references/templates/dwq-records-packet.md`** — records deposition on written questions: notice skeleton and
  the direct-question sequence that yields a self-proving, gap-free production.
- **`references/templates/business-records-affidavit.md`** — the Rule 902(10)(B) form, the § 18.002(b-1) medical-
  expense form, and the no-records variant.
- **`references/templates/chronology-qa-checklist.md`** — the print-and-run verification checklist for step 5.

## Related skills

`texas-civil-litigation` (TRCP/TRE text), `texas-federal-civil-litigation` (FRCP/FRE, NDTX and EDTX),
`texas-workers-compensation` (comp records, DWC dispute), `texas-insurance-coverage-and-bad-faith`
(UM/UIM and first-party medical proof), `backdocket` (filing the chronology and provider contacts to
the claim), `style-and-citation` (Protagonist Rule, citation form, .docx output),
`offensive-document-review` (high-volume review method), `settlement-demand-package` (the demand and
§ 542A notice this chronology becomes the exhibit set for), `persuasive-legal-writing` (argument
architecture), `docx` (generating the deliverable).

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `midpage`: Midpage Deep-Read Engine Manual
- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `offensive-document-review`: Offensive Document Review: Find the Hot Docs
- `settlement-demand-package`: Texas Stowers & 542A Demand Packages
- `texas-insurance-coverage-and-bad-faith`: Texas Insurance Coverage & Bad Faith
- `texas-workers-compensation`: Texas Workers' Compensation Act & DWC Rules

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.

## Old patterns and dated facts

Figures and states of the world below were true when this skill was written. Re-check them before relying on them.

- Current as of 2026-07-25.
