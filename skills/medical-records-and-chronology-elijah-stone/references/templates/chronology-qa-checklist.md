# Chronology verification checklist

## Contents

- [Before extraction](#before-extraction)
- [Run](#run)
- [After extraction](#after-extraction)
- [Attorney verification — 100% items](#attorney-verification--100-items)
- [Attorney verification — sample](#attorney-verification--sample)
- [Provenance](#provenance)
- [Causation build](#causation-build)
- [Damages](#damages)
- [Predicate calendar](#predicate-calendar)
- [Open items](#open-items)


One per run. Matter: ______________________  Run folder: `out/run-________________________`
Verified by: __________  Date: __________  Records as of: __________

Method behind each item is in `../references/qa-pass.md`. This is the sign-off sheet, not the manual.

## Before extraction

- [ ] Page count reconciled against every custodian affidavit / DWQ page answer. Discrepancies: ______
- [ ] Internal pagination ("Page _ of _") walked per document set. Missing: ______
- [ ] Bates range walked; every skip is on a privilege log or explained. Gaps: ______
- [ ] Billing ledger visit count reconciled against clinical notes, per provider. Short by: ______
- [ ] Named categories confirmed present (imaging reports **and images**, itemized billing, **payment
      ledger**, therapy attendance log, work-status slips, records received from other providers).
      Missing: ______
- [ ] Illegible pages quarantined and re-requested. Pages: ______
- [ ] Unsupported formats converted (`.tif`/`.tiff` is silently ignored by the tool).
- [ ] Oversized PDFs split at episode-of-care boundaries.
- [ ] Handwritten-heavy sets routed to an Opus model in a separate run.

## Run

- [ ] Ran from the repo root; `INPUT_DIR` is a **relative** path.
- [ ] `USE_BEDROCK=true` for real client PHI. Backend used: ______
- [ ] `GAP_DAYS` set deliberately for this treatment pattern (default 45). Value(s) run: ______
- [ ] Model: ______   Cost line reported: $______ (a ~$0.0000 line means the model is not in the tool's
      price table — the estimate is meaningless, not free)

## After extraction

- [ ] `[extract]` success lines counted against the file count. **Any `FAILED:` file fixed and
      re-run.** Failures: ______
- [ ] Undated encounter count from the `chronology.md` header: ______ — each one dated by hand or
      listed as an open item.
- [ ] Reported date range sane against the incident date and last known treatment.
- [ ] `bills.csv` total reconciles to the reported specials and to the provider table.
- [ ] Duplicate sweep: `events.csv` sorted by date+provider; `bills.csv` sorted by date+amount.
      Duplicates merged: ______  (facility bill + professional bill for one encounter are **not**
      duplicates)

## Attorney verification — 100% items

- [ ] Every starred/significant event (surgery, ER, admission, injection, positive imaging) checked
      against the source page.
- [ ] Every date used in gap arithmetic, and every gap length.
- [ ] Every dollar figure and every provider total.
- [ ] Every diagnosis appearing in the pleading or the demand.
- [ ] First and last treatment dates.

## Attorney verification — sample

- [ ] ≥ 20% of remaining routine encounters, spread across providers and across the timeline.
      Sample size: ______  Errors found: ______
- [ ] If more than one material error surfaced for a provider, that provider escalated to 100%.
      Escalated: ______

## Provenance

- [ ] Page/Bates column added to `events.csv` for every verified entry (the tool emits only
      `sourceFile`).

## Causation build

- [ ] Pre-incident baseline section built, **including the negatives** and any no-records affidavits.
- [ ] Mechanism tied to anatomy, sourced to EMS / ER triage / contemporaneous account.
- [ ] First documented complaint of each claimed body part identified, with any delay explained in the
      chronology itself.
- [ ] Escalation path marked (subjective → conservative → imaging → injection → surgical).
- [ ] Pre-existing conditions delineated in the five-column table, with the **treating provider's own
      words** on aggravation — or flagged as an open item for deposition/expert.
- [ ] Every claimed condition triaged against the expert-required line; each condition needing a
      physician's causal opinion names the provider and the record foundation.
- [ ] Every flagged gap has an affirmative explanation **and the proof for it** in the file.

## Damages

- [ ] Per-provider conversion worksheet complete: billed / adjustments / paid / collectible balance /
      recoverable.
- [ ] Billed column reconciled to `bills.csv`.
- [ ] Every § 18.002(b-1) affidavit's two dollar blanks match the worksheet exactly.
- [ ] Liens, subrogation, Medicare/Medicaid, comp, LOPs, and med-pay/PIP all catalogued.
- [ ] Future care items each trace to a named provider, a date, and a page.
- [ ] The working number is labeled **"recoverable medical expenses"** — not "bills," not "specials."

## Predicate calendar

- [ ] Rule 194.2 disclosures (records and bills, or authorization in lieu; economic-damages
      calculation) — due 30 days after first answer. Due: ______  Served: ______
- [ ] § 18.001 affidavits — earlier of 90 days after answer or our expert designation. Due: ______
      Served: ______
- [ ] § 18.001(d-1) affidavits for providers first treating after the answer. Providers: ______
- [ ] **§ 18.001(d-2) notice filed with the clerk** with each service. Filed: ______
- [ ] Counteraffidavit deadline docketed (earlier of 120 days after answer or their designation).
      Date: ______
- [ ] Rule 902(10) records + affidavits served on each party ≥ 14 days before trial, with Rule 21a
      proof retained. Date: ______

## Open items

______________________________________________________________________________________
______________________________________________________________________________________
______________________________________________________________________________________

**Nothing above the line goes into a demand, a disclosure, an affidavit, a pleading, or a deposition
outline until this sheet is signed.**
