# Output Templates

## Contents

- [1. Production receipt memo](#1-production-receipt-memo)
- [What arrived](#what-arrived)
- [Load / usability](#load--usability)
- [Completeness findings](#completeness-findings)
- [Coverage snapshot](#coverage-snapshot)
- [Recommended next steps](#recommended-next-steps)
- [Not assessed](#not-assessed)
- [2. Hot document memo](#2-hot-document-memo)
- [Bottom line](#bottom-line)
- [Review scope and what wasn't looked at](#review-scope-and-what-wasnt-looked-at)
- [⚠ Adverse — read first](#adverse--read-first)
- [Favorable](#favorable)
- [Cuts both ways](#cuts-both-ways)
- [What this changes](#what-this-changes)
- [Follow-up queue](#follow-up-queue)
- [Verification status](#verification-status)
- [3. Deficiency letter](#3-deficiency-letter)
- [4. Element map](#4-element-map)
- [Claims](#claims)
- [Defenses](#defenses)
- [5. Deposition assignment sheet](#5-deposition-assignment-sheet)
- [Depo: W. Smithers (Ops Manager) — Custodian, author of HD-014](#depo-w-smithers-ops-manager--custodian-author-of-hd-014)
- [6. Chronology entry](#6-chronology-entry)


Deliverables for Pass 6. Adapt; don't pad. Every one gets the work-product header.

**Work-product header — on every artifact:**

```
ATTORNEY WORK PRODUCT — PRIVILEGED AND CONFIDENTIAL
Prepared at the direction of counsel in anticipation of litigation.
AI-ASSISTED DRAFT. Findings are leads requiring attorney verification against the source documents.
Matter: <caption> · Cause No. <no.> · Prepared: <date>
```

Formal correspondence (deficiency letters) follows the Bearstone house style in
`texas-federal-civil-litigation/references/bearstone-style-guide.md` — Montserrat 13pt, 1.5 line
spacing, the firm signature block. Internal work product (memos, logs, indices) is for the file:
prioritize scannability over typography.

---

## 1. Production receipt memo

One per volume, **the day it arrives.** This is the artifact that makes deficiency practice possible.

```markdown
# Production Receipt & Completeness Assessment — <PROD_ID>
[work-product header]

## What arrived
| | |
|---|---|
| Producing party | Kwik-E-Mart Inc. |
| Volume / Bates | Vol. 2 · DEF-0004001 – DEF-0006842 |
| Received | 2026-07-14 via SFTP (link expires 2026-07-28 — **download now**) |
| Purports to answer | RFP 1–9, 14 |
| Format | Concordance DAT + OPT, TIFF images, 61 natives, per-doc text |
| Counts | 1,204 documents · 2,842 pages · 61 natives |
| Designations | CONFIDENTIAL 340 · AEO 12 · undesignated 852 |
| Timeliness | Due 2026-06-30 per agreed extension — **14 days late** |

## Load / usability
Loaded clean. All native and text paths resolve. DAT rows (1,204) == OPT document breaks (1,204). ✓

## Completeness findings
| # | Finding | Significance | Ask |
|---|---|---|---|
| D-07 | Bates gap: DEF-0004422–0004499 (78 pages). No corresponding privilege log entry. | Unexplained gap; if withheld, undisclosed. | Produce or log by 8/1 |
| D-08 | 214 spreadsheets produced as TIFF. ESI Protocol ¶6 requires native for spreadsheets. | Formulas stripped — the formula is often the fact. | Re-produce native |
| D-09 | Custodian Smithers: ZERO documents 3/12–3/19 (incident week). 214 docs in adjacent weeks. | Volume cliff at the only week that matters. | Explain; confirm collection scope |
| D-10 | `DateCreated` == collection date on 94% of records. | Original metadata not preserved. Per EDRM this may signal a failure to produce relevant data, raise questions about the entire collection/processing/review, and support spoliation allegations. | Re-collect with metadata intact |

## Coverage snapshot
- Custodians: 6 of 9 identified in disclosures. **Missing: Leonard, Nowak, Ortega.**
- Date range: 2023-11-02 → 2024-06-30. RFP 3 asked back to 2022-01-01. **16 months short.**
- File types: .msg 71% · .pdf 18% · .xlsx 8% · .jpg 2% · other 1%. **No .txt/chat/SMS despite RFP 9.**

## Recommended next steps
1. Deficiency letter today — lead with D-10 (metadata) and D-09 (Smithers week); they unlock the most.
2. Preserve the SFTP package + hashes before the link expires.
3. Proceed to Pass 1–2 on what we have; do not wait on the letter.

## Not assessed
Privilege log not yet served — completeness of withholdings cannot be evaluated.
```

---

## 2. Hot document memo

The main deliverable. **Order: (−) first, then (+), heat-descending within each.** Bad news has a deadline.

```markdown
# Hot Document Memo — <PROD_ID> (or: through Vol. 3)
[work-product header]

## Bottom line
Three findings change posture. **DEF-0004412 (HD-014) is the case on gross negligence** — Smithers's
own words, six days out, from the manager with authority to ground the unit. One document cuts hard
against us on comparative fault (HD-021) and needs a decision before mediation. One new party lead
(Springfield Fleet Services) has a limitations clock that has already run — escalate today.

## Review scope and what wasn't looked at
1,204 documents indexed → 389 after dedup/threading/junk-cull → 112 queued by signal score →
34 read → 5 hot. **The 277 queued-but-unread documents were not reviewed.** Saturation was not
reached; this was a budget stop at the 34-doc mark. Residual risk sits in that 277.

## ⚠ Adverse — read first
### HD-021 · 🔥🔥 (−) · DEF-0005511
[entry per SKILL.md schema]

## Favorable
### HD-014 · 🔥🔥🔥 (+/−) · DEF-0004412–0004415
[entry]

## Cuts both ways
### HD-019 · 🔥🔥 (±) · DEF-0004902
[entry]

## What this changes
| Finding | Effect |
|---|---|
| HD-014 | Gross negligence survives MSJ. Exemplary damages in play → net-worth discovery. |
| HD-021 | Comparative fault is real. Re-run the settlement model before mediation. |
| ISS-004 | New party lead — limitations expired 2026-03-17. Relation-back analysis, urgently. |

## Follow-up queue
| # | Action | Owner | By |
|---|---|---|---|
| 1 | Smithers depo — HD-014 as lead exhibit | Atty | Depo notice by 8/15 |
| 2 | Deficiency letter D-07 (Leonard reply missing from HD-014 thread) | Atty | 7/17 |
| 3 | Verify HD-014 quote against native | — | Before use |
| 4 | 30(b)(6): trailer grounding authority; vendor oversight | Atty | With notice |

## Verification status
0 of 5 hot documents attorney-verified. All quotes require confirmation against the source before
use in any filing or deposition.
```

---

## 3. Deficiency letter

House style. Factual, specific, dated, with a hook per item.

```
[Bearstone letterhead per house style guide]

<date>

VIA EMAIL

<Counsel>
Re: Homer J. Simpson v. Kwik-E-Mart, Inc., et al.; Cause No. 4:99-cv-00123;
    Defendant's Second Production (DEF-0004001–DEF-0006842)

Dear <Counsel>:

We received Defendant's second production on July 14, 2026. This letter identifies deficiencies
and requests supplementation. We ask that you respond by August 1, 2026.

1.  Unexplained Bates gap — DEF-0004422 through DEF-0004499.
    The production skips 78 pages. Defendant's privilege log contains no entry corresponding to
    this range. Please produce these documents or, if they are withheld, log them with the
    information required by Rule 26(b)(5)(A).

2.  Spreadsheets produced in image format.
    Paragraph 6 of the parties' ESI Protocol requires that spreadsheets be produced in native
    format with metadata intact. Defendant produced 214 spreadsheets as TIFF images, which strips
    the formulas and renders the underlying calculations unusable. Please re-produce these
    documents natively. See also Fed. R. Civ. P. 34(b)(2)(E)(ii).

3.  Metadata not preserved.
    The DateCreated field equals the collection date on approximately 94% of produced records,
    indicating that original file metadata was not preserved during collection. Please confirm
    the collection methodology and re-collect and produce with metadata intact.

4.  Custodian Smithers — no documents from the week of the incident.
    Defendant produced 214 documents from custodian Smithers spanning November 2023 through June 2024,
    but none dated March 12–19, 2024 — the week of the incident. Please confirm whether this
    custodian's data for that period was collected, and if so, whether responsive documents were
    withheld and on what basis.

We are available to confer. Please let us know your availability this week.

[signature block per house style]
```

Sequencing note: lead with the deficiency that unlocks the most (metadata, missing custodian), not
the one easiest to win. And send it early — a completeness assessment written on day 1 is a
meet-and-confer on day 3 and a motion on day 30; the same letter in six weeks invites a waiver
argument.

---

## 4. Element map

Renders from `theory` in `master-index.json`. The one-page answer to "where are we?"

```markdown
## Claims
| Claim | Element | Status | Evidence | Gap / next |
|---|---|---|---|---|
| Negligence | Duty | ✅ supported | HD-002, HD-005 | — |
| | Breach | ✅ supported | HD-014 🔥🔥🔥 | Verify vs. native |
| | Proximate cause | ⛔ **GAP** | — | Maintenance records not produced → RFP 22; expert |
| | Damages | 🟡 partial | HD-008 | Wage records outstanding |
| Gross negligence | Subjective awareness | ✅ supported | HD-014, HD-019 | — |
| | Conscious indifference | 🟡 partial | HD-014 | Need the non-response — 30(b)(6) |

## Defenses
| Defense | Status | Evidence | Note |
|---|---|---|---|
| Sudden emergency | ✅ **refuted** | HD-014 | 6 days' knowledge defeats suddenness |
| Comparative fault | 🔴 open — supported by them | HD-021 (−) | Real. Model it before mediation. |
| Unavoidable accident | ✅ refuted | HD-014 | Same |
```

Legend: ✅ supported/refuted · 🟡 partial · ⛔ gap · 🔴 adverse.
**The gaps are the assignment.** An element map whose value is only in the ✅ column isn't doing its job.

---

## 5. Deposition assignment sheet

Per witness. Feeds `litigation-legal:deposition-prep` if that plugin is available.

```markdown
## Depo: W. Smithers (Ops Manager) — Custodian, author of HD-014
**Theory role:** The knowledge witness. Everything on gross negligence runs through him.

| Seq | Exhibit | Bates | Purpose | Lock in before showing |
|---|---|---|---|---|
| 1 | Org chart | DEF-0000112 | His authority to ground a unit | "Who could take a trailer out of service?" |
| 2 | Inspection policy | DEF-0001204 | The standard | Get him to endorse the policy first |
| 3 | **HD-014** | DEF-0004412–15 | The admission | Exhaust "did you know" denials FIRST |
| 4 | HD-019 | DEF-0004902 | His follow-up | After he's committed to a story |

**Sequencing:** exhaust denials before showing the document. A witness who denies knowledge and is
then handed his own email is finished. A witness shown the email first will explain it.

**Do not show:** HD-021 (adverse) — don't teach them what they have.

**Missing:** Leonard's reply to HD-014 was not produced. Either get it before the depo or make Smithers
testify to its contents from memory — both are useful.
```

---

## 6. Chronology entry

Feeds `litigation-legal:chronology`. One line per event; sources always.

```markdown
| Date/Time | Event | Actor | Source | Heat | Note |
|---|---|---|---|---|---|
| 2024-03-11 09:42 | Smithers emails Leonard: trailer "shouldn't be on the road" | Smithers | DEF-0004412 | 🔥🔥🔥 | HD-014 · knowledge starts here |
| 2024-03-11 10:15 | Leonard reply | Leonard | **NOT PRODUCED** | — | D-07 · gap |
| 2024-03-12 07:00 | Trailer dispatched, route 118 | Dispatch | DEF-0003001 | 🔥 | Contradicts "grounded" |
| 2024-03-17 14:22 | Incident | — | Police report | — | — |
| 2024-03-18 08:30 | Smithers: "we need to get our story straight" | Smithers | DEF-0005102 | 🔥🔥 | HD-019 · Tier B |
```

**Put non-produced events in the chronology.** A blank line where a document should be is the most
persuasive row on the page — it's the visual argument for the motion to compel, and later for the
adverse inference.
