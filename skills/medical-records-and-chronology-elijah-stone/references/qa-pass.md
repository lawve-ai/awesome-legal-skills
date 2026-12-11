# QA — five stages

## Contents

- [Stage 1 — Page accounting (before extraction)](#stage-1--page-accounting-before-extraction)
- [Stage 2 — Legibility and format triage (before extraction)](#stage-2--legibility-and-format-triage-before-extraction)
- [Stage 3 — Extraction reconciliation (immediately after the run)](#stage-3--extraction-reconciliation-immediately-after-the-run)
- [Stage 4 — Duplicate detection](#stage-4--duplicate-detection)
- [Stage 5 — Attorney verification sample and sign-off](#stage-5--attorney-verification-sample-and-sign-off)


Two of these run before extraction and three after. Do them in order; each stage assumes the previous
one passed. The running checklist lives in `../references/templates/chronology-qa-checklist.md` and the tracking log
in `../assets/records-inventory.csv`.

---

## Stage 1 — Page accounting (before extraction)

The single highest-yield QA step, and the one most often skipped.

- **Reconcile the page count against the custodian's own number.** A Rule 902(10)(B) affidavit recites
  "Attached are ____ pages of records." A Rule 200 records deposition on written questions produces the
  same figure under oath. If the affidavit says 412 and the PDF has 388, stop and resolve it before
  anything else happens.
- **Walk the internal pagination.** Provider systems print "Page 3 of 17" on every page. Missing
  numbers are missing pages. Do this per document set, not per PDF — vendors concatenate.
- **Walk the Bates range** on any produced set. Every skipped Bates number is either a withheld
  document (which should be on a privilege log — Tex. R. Civ. P. 193.3) or a production error.
- **Check date continuity per provider.** A PT clinic that billed 24 visits and produced 19 notes has
  a five-note hole. The billing ledger is the census against which the clinical notes are counted; that
  cross-check is why the ledger is requested from every provider.
- **Confirm the categories arrived.** Against the list in `records-acquisition.md` § 7: imaging
  *reports* and *images*, itemized billing, the payment ledger, the therapy attendance log, work-status
  slips, and prior records the provider obtained from others. Their absence is silent — nothing in the
  production announces it.
- **Log every deficiency and re-request the same day.** The response clocks (15 days for a hospital
  under Tex. Health & Safety Code § 241.154(a); 15 business days for a physician under Tex. Occ. Code
  § 159.006(d)) restart on the new request, and they consume the § 18.001 window.

## Stage 2 — Legibility and format triage (before extraction)

- **Quarantine anything unreadable** — faxed-of-a-faxed pages, black-bordered scans, sideways or
  upside-down pages, handwritten notes that a human cannot read. The extractor will not tell you it
  guessed; it will produce a confident, plausible, wrong entry.
- **Rotate and de-skew** before extraction. Vision quality on a rotated page is materially worse.
- **Convert unsupported formats.** `.tif`/`.tiff` is silently ignored by the tool
  (`tool-interface.md`, input contract). Convert to PDF.
- **Split oversized PDFs by episode of care.** A single 400-page admission can exhaust the 4,096-token
  extraction budget and fail the whole file. Split at discharge boundaries.
- **Re-request illegible originals from the custodian in a better format** — electronic delivery of
  electronically stored records is a statutory option under § 241.154(b)(3) and usually produces a
  clean native PDF instead of a scan of a print of a fax.
- For genuinely handwritten records, set `ANTHROPIC_MODEL` to an Opus model for that directory and run
  it separately.

## Stage 3 — Extraction reconciliation (immediately after the run)

The run's console output is part of the work product. Read it, do not just open `chronology.md`.

- **Count `[extract]` lines against the file count.** Any file logged `FAILED:` was **skipped and the
  report says nothing about it**. Fix and re-run before proceeding.
- **Check the undated count** in the `chronology.md` header. Every undated encounter sits at the bottom
  of the timeline, receives no gap arithmetic, and is excluded from the reported date range. Date each
  one by hand from the source page, or accept that the timeline is wrong.
- **Sanity-check the date range** against the incident date and the last known treatment. A first date
  before the incident is either a genuine pre-existing record (good — it belongs in the baseline
  section) or a transcription error.
- **Check the cost line.** If it reports ~$0.0000, `ANTHROPIC_MODEL` is not in the tool's price table
  and the estimate is meaningless — not free.
- **Total `bills.csv` against the reported specials** and against the provider table in
  `chronology.md`. They should agree exactly; a discrepancy means a null amount or a parse problem.

## Stage 4 — Duplicate detection

The tool performs **no cross-file deduplication**. Duplicates inflate both the encounter count and the
specials figure, and a chronology that lists the same surgery twice is the kind of error that costs
credibility for the whole document.

- **Sort `events.csv` by date, then provider.** Same date + same provider + similar summary = candidate.
- **Sort `bills.csv` by `dateOfService`, then amount.** Identical amount on the same date from the same
  provider in two different `sourceFile` values is almost always one charge produced twice.
- **Expect duplicates specifically at these seams:** our authorization production vs. the defendant's
  Rule 194.2(b)(11) production; a hospital's own records vs. the same encounter inside a subsequent
  provider's "records received from other providers"; a radiology report inside both the imaging center
  set and the ordering physician's chart; a facility bill and a professional bill for the same
  encounter (**these are NOT duplicates** — the hospital and the physician group bill separately; keep
  both).
- **Near-duplicates matter too.** The same visit extracted from two copies of one document may differ
  in summary wording and read as two encounters. Resolve to one.
- Record every merge decision in the inventory log; the deduplication rationale becomes discoverable
  work product only if it is wrong and undocumented.

## Stage 5 — Attorney verification sample and sign-off

`chronology.md` carries a standing AI-draft warning for a reason. Nothing from it goes into a demand,
an initial disclosure, an affidavit, a pleading, or a deposition outline until this stage is complete.

**Mandatory 100% verification** — every one of these is checked against the source page, no sampling:

1. Every **significant** (starred) event: surgeries, ER visits, injections, hospital admissions,
   positive imaging.
2. Every **date** used to compute a treatment gap, and every gap length.
3. Every **dollar figure**, and the provider totals.
4. Every **diagnosis** that appears in the pleading or the demand.
5. The **first** and **last** treatment dates.

**Sampled verification** — at least 20% of remaining routine encounters, selected across providers and
across the timeline, not clustered. If the sample turns up more than one materially wrong entry,
escalate to 100% for that provider's documents.

**Record the page for every verified entry.** The tool emits only `sourceFile`, no page or Bates
citation, so the mapping has to be created here. Add a page/Bates column to `events.csv` as you verify.
Every downstream document — the demand exhibit index, the deposition outline, the trial notebook —
depends on it, and reconstructing it later costs more than building it now.

**Sign-off record.** Note in the matter file: who verified, on what date, which run folder
(`out/run-<timestamp>`), what sample rate, and every open item — undated encounters not yet resolved,
providers not yet produced, illegible pages re-requested, deduplication calls made. That note is what
makes the chronology defensible six months later when someone asks where a date came from.
