# Exhibit index and Bates log

## Contents

- [Part 1 — Exhibit index (enclose this)](#part-1--exhibit-index-enclose-this)
- [Part 2 — Bates log (keep in the file; do not enclose)](#part-2--bates-log-keep-in-the-file-do-not-enclose)
- [Part 3 — Reconciliation (run before sending)](#part-3--reconciliation-run-before-sending)


Two artifacts. The **index** is enclosed with the demand and is what the adjuster reads. The **log**
stays in the file and is what proves, later, exactly what was sent. Conventions and assembly rules
are in `references/exhibit-package.md`.

---

## Part 1 — Exhibit index (enclose this)

```
                                  [FIRM NAME]
                                    INDEX OF EXHIBITS

     Re:   [CLIENT NAME] — [CARRIER] Claim No. [____]
           Date of loss: [DATE]
           Bates range: BSL-[MATTER]-000001 through BSL-[MATTER]-[______]
           Total exhibits: [__]      Total pages: [____]      Date: [DATE]

TAB   DESCRIPTION                                                    BATES
---   ----------------------------------------------------------    ---------------
A     Liability
A-1   [Crash / incident report]                                      000001-000___
A-2   [Scene and vehicle photographs]                                000___-000___
A-3   [Witness statements]                                           000___-000___
A-4   [Video / ECM / telematics — still frames and file manifest]    000___-000___
A-5   [Inspection or reconstruction report]                          000___-000___

B     Treatment chronology (attorney-verified)                       000___-000___

C     Medical records
C-1   [Provider] — records + Tex. R. Evid. 902(10) affidavit         000___-000___
C-2   [Provider] — records + affidavit                               000___-000___
C-3   [Provider] — records + affidavit                               000___-000___

D     Billing
D-1   Billing summary (billed / adjustments / paid or incurred)      000___-000___
D-2   [Provider] — itemized statement + § 18.001 affidavit           000___-000___
D-3   [Provider] — itemized statement + § 18.001 affidavit           000___-000___

E     Future care
E-1   [Treating physician recommendation / life-care plan]           000___-000___
E-2   [Author CV]                                                    000___-000___

F     Earnings and capacity
F-1   [Employer wage verification]                                   000___-000___
F-2   [W-2s / tax returns]                                           000___-000___
F-3   [Economist / vocational report + CV]                           000___-000___
F-4   [Household services schedule and rate source]                  000___-000___

G     Photographs of Claimant                                        000___-000___

H     Third-party statements (family, coworkers, supervisors)        000___-000___

I     Lien and subrogation schedule (disclosure only)                000___-000___

J     Legal authority                                                000___-000___
```

**Track B substitution.** On a first-party 542A file, replace tabs A–H with:

```
A     Certified policy, declarations, and endorsement schedule       000001-000___
B     Claim correspondence and handling chronology                   000___-000___
C     Claimant's estimate with segregated covered scope              000___-000___
D     Carrier's estimate, engineer report, and reinspection          000___-000___
E     Photographs, moisture readings, and inspection data            000___-000___
F     Proof of prior payments and deductible                         000___-000___
G     Contractor / public adjuster documentation                     000___-000___
H     Fee computation support (hours and rate)                       000___-000___
```

---

## Part 2 — Bates log (keep in the file; do not enclose)

| Bates start | Bates end | Tab | Document | Source / custodian | Date received | Redacted? | Unredacted master location |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**Log rules**

- One row per document, in Bates order, with no gaps and no reused numbers.
- **Redact, then number.** Record the unredacted master's location in the last column.
- Video and audio: log the native file name, duration, and hash; the Bates-numbered pages are the
  still frames and the manifest.
- **Supplements start a new block** (e.g., `-001000`) and get their own supplemental index. Never
  renumber a set that has been sent.

---

## Part 3 — Reconciliation (run before sending)

- [ ] Every index line has a Bates range, and every range exists in the log.
- [ ] Every log row appears on the index — nothing enclosed that is not listed.
- [ ] Nothing listed that is not enclosed.
- [ ] Bates numbering continuous from 000001 to the stated end, no gaps, no duplicates.
- [ ] Total page count on the index matches the assembled PDF.
- [ ] Custodian affidavit present in front of each provider's records (Tab C).
- [ ] § 18.001 affidavits present where obtained, in § 18.002 form (Tab D).
- [ ] Every author in Tabs E and F has a CV attached.
- [ ] Third-party PHI redacted; unredacted master retained and logged.
- [ ] Lien schedule complete and phrased as disclosure only.
- [ ] Nothing enclosed that the firm would not produce in discovery — no draft expert report, no
      internal valuation memo, no unfiltered client narrative.
- [ ] Assembled PDF opens and is searchable on a machine other than the one that built it.
- [ ] Page and exhibit counts recorded in `references/templates/time-limited-demand-tracker.md`.
