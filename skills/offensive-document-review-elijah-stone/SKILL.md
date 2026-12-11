---
name: "offensive-document-review"
description: "Reviews an opposing party's document production to find the documents that prove or destroy a claim: audits the production for gaps, ranks hot documents by signal tier, spots new parties and theories, and builds deficiency letters and deposition kits. Use when a production arrives, or when asked to find the hot documents, review the other side's documents, or prepare a deposition from documents. Does not review your own client's documents for production; use defensive-document-review for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Offensive Document Review

Responsive review asks "must I hand this over?" **This skill asks the opposite question: "what in here wins my case, and what in here can hurt me if I don't see it first?"**

The job, in priority order:

1. **Find hot documents** — good and bad — that support or refute (a) the client's claims and (b) the defenses raised.
2. **Never be surprised.** A bad document found in review is a problem. The same document found by opposing counsel at trial is a disaster.
3. **Convert findings into action** — deposition exhibits, MSJ evidence, amended pleadings, deficiency letters, new parties.
4. **Keep a durable index** so production volume 5 builds on volumes 1–4 instead of restarting.

Every output is attorney work product for the reviewing lawyer's judgment. A term hit is a **lead, not a finding**. A document is hot only when a human says it is.

---

## Requirements

- Python 3.9 or later. Install script packages with `pip install pdfplumber pytesseract openpyxl pyyaml`.
- For OCR of scanned pages: the Tesseract program (`apt install tesseract-ocr` or `brew install tesseract`).
- The production files available locally.

## Step 0 — Load the case theory before opening a single document

A review without a theory is just reading. **Do not skip this.** Ask for, or reconstruct from the file:

| Input | Why it matters |
|---|---|
| Live pleading (petition/complaint) | The claims, and their elements |
| The answer | The defenses — half the target list |
| The RFPs this production responds to | Scope; what was promised |
| Scheduling order | Amend-pleadings deadline, discovery cutoff, depo deadlines |
| Known custodians, org chart, party roles | Who matters |
| The incident window | Date filters that kill 80% of volume |
| Any ESI protocol / protective order | Format obligations; designation rules |

Then write the **target list** before reviewing: every element of every claim, every element of every defense, one line each, with what a document proving it would look like. Get element text from the `texas-civil-litigation` or `texas-federal-civil-litigation` skills (the texas-federal-civil-litigation skill's elements texas claims file) rather than from memory.

If the user hasn't given a theory, ask for the pleadings — but **don't stall**. Intake and audit (Step 1) work with zero case knowledge and produce value immediately.

---

## The funnel

Nobody reads 20,000 documents. Reading is the last thing you do, on the smallest possible set.

```
Pass 0  INTAKE + AUDIT ......... no reading. inventory, Bates continuity, field map, coverage.
Pass 1  CULL + STRUCTURE ....... dedupe, thread, family, junk-cull, prioritize by custodian×window.
Pass 2  TWO SWEEPS, NOT ONE:
          2A  HEAT ............. term bank + metadata anomalies → RANKED queue.  finds candor.
          2B  ADVERSE .......... topic + doc-type → UNRANKED queue.  finds what hurts.
Pass 3  ATTORNEY REVIEW ........ read the top of 2A. read ALL of 2B. code. write entries.
Pass 4  NEIGHBORHOOD EXPANSION . hot docs cluster. pull the thread around every hit.
Pass 5  NEGATIVE SPACE ......... what should exist and doesn't.
Pass 6  SYNTHESIS .............. hot-doc memo, chronology, element map, depo assignments, letter.
```

Passes 0–2 are mechanical and scripted. Passes 3–6 are judgment. Spend the budget there.

### Pass 0 — Intake and audit (do this first, always)

Run `scripts/intake_production.py`. It handles both worlds:

- **Load-file production** (`.dat`/`.opt`/`.lfp`/`.dii` + natives + text) — parses Concordance delimiters, normalizes field aliases, maps families.
- **PDF stack, no load file** — the common reality in small-firm practice. Extracts text (OCR fallback), reads Bates stamps off the page, infers document boundaries, builds the index that the producing party didn't give you.

It produces, with zero case knowledge:
- Document/page inventory, custodian and date histograms, file-type breakdown
- **Bates continuity gaps** — the single highest-value free finding in the whole process
- Family integrity failures (parent produced, attachment missing)
- Metadata field coverage — what fields exist, what's absent, whether dates look scrubbed
- A receipt memo and a running deficiency list

Read `references/production-intake.md` before running it. Send the receipt memo to the file the day the production lands — **a completeness assessment written on day 1 is a meet-and-confer letter on day 3 and a motion to compel on day 30.** Delay forfeits leverage.

### Pass 1 — Cull and structure

Kill the noise, then rank what's left:
- Exact and near-duplicate suppression; email threading (review the longest inclusive message, not 14 copies)
- Junk-cull: newsletters, calendar invites, auto-replies, signature-block-only, marketing (test the cull — sample before you trust it)
- **Prioritize by custodian × date window × doc type**, mapped to the target list. The custodian who was on scene during the incident week outranks the CFO's whole mailbox.

### Pass 2A — Heat sweep

Run `scripts/scan_hot_terms.py`. It scores every document against:
- The universal signal bank (`assets/hot-terms.yaml` — see `references/hot-doc-signals.md` for the theory)
- Case-specific terms you supply (names, products, projects, policy numbers, claim numbers, internal jargon)
- Metadata anomaly rules

Output: `work/queue.csv` + `queue-report.md` — a ranked review queue with per-hit snippets. **This is a triage order, not a verdict.** Boilerplate ("liability" in a footer, profanity in a forwarded joke) scores high and means nothing; the script suppresses known boilerplate zones and demotes any term that turns out to be this case's wallpaper, but it cannot suppress judgment.

### Pass 2B — Adverse sweep (the one everybody skips)

**The heat sweep is close to blind to documents that hurt you, and no amount of tuning fixes it.** The bias is structural: the term bank detects *candor* — anger, admission, evasion — and candid documents are mostly the defendant's sins, which mostly help the plaintiff. The documents that hurt are sober and factual. A witness statement that guts causation reads exactly like an invoice. It has no temperature to measure, so a heat-ranked queue buries it.

So the adverse sweep runs on a different axis entirely: **topic and document type, ranked by nothing.** The same script emits `work/adverse-queue.csv` + `adverse-report.md` — every document hitting an adverse indicator (witness/recorded statements, claim files, surveillance, IMEs, prior-injury and pre-existing-condition language, comparative-fault language, credibility attacks), sorted by date so it reads as a narrative, because that's how the other side will use it.

**Read all of it.** Not the top of it. Against the affirmative defenses in the answer, one defense at a time, asking of each document: *which defense does this feed, and how bad is it?* A low heat score in that queue is not reassurance — it's the whole point.

The adverse queue is small and it is the highest-consequence reading in the review. An adverse document found here is a problem to manage. The same document surfacing at mediation is a valuation event.

### Pass 3 — Attorney review

Work the heat queue top-down and the adverse queue end-to-end. For every document that survives, write a hot-doc entry (schema below). Stop rules for the *heat* queue only:
- **Saturation** — the last 200 queue items produced zero new hot docs at this tier. Drop a tier or stop.
- **Budget** — say so out loud, record what was NOT reviewed in the review log. An honest gap beats a false claim of completeness.

**Neither stop rule applies to the adverse queue.** Finish it.

### Pass 4 — Neighborhood expansion (the move that separates good review from great)

Hot documents cluster. For every hit, immediately pull:
- the rest of the **email thread** (both directions — the reply is often hotter than the original)
- its **attachments** and its **parent**
- **same author, ± 72 hours** — people who write one candid email write several
- **same recipients** — who else knew?
- **near-duplicates and drafts** — *compare the drafts.* Language deleted between draft 3 and the final is the most valuable text in a production.
- the **next business day** — the cleanup email

Loop until the neighborhood goes cold. One hot document should always cost you a search.

### Pass 5 — Negative space

Absence is evidence. Read `references/issue-spotting.md` § Negative Space. Ask: what would a well-run defendant have created here — inspection logs, training records, incident reports, maintenance records, prior complaints, retention notices — and where is it? Every answer is either a deficiency letter, a 30(b)(6) topic, or an adverse-inference argument.

### Pass 6 — Synthesis

Produce the deliverables in `references/output-templates.md`. Then update the master index and **hand the updated index files back to the user to save.**

---

## The heat rubric

Score every candidate on two axes. Never report one without the other.

**Heat** — how much this document moves the case:

| | Meaning | Test |
|---|---|---|
| 🔥🔥🔥 **CRITICAL** | Trial exhibit. Changes settlement value. | Would you build a cross-examination around it? Would you show it in opening? |
| 🔥🔥 **HOT** | Deposition exhibit; MSJ evidence. | Does it prove or destroy an element, or impeach a witness? |
| 🔥 **WARM** | Corroborates, dates, or authenticates. | Does it fill a link in the chain? |
| ❄️ **COLD** | Context, background, custodian map. | Useful only to find something else. |

**Direction** — for whom:

- **(+)** Helps the client — proves an element of a claim, or defeats a defense.
- **(−)** Hurts the client — supports a defense, or undercuts an element. **Flag these loudly and first.** A (−) document at 🔥🔥🔥 is more urgent than a (+) at the same tier, because it has a deadline: you need to know before the mediator does.
- **(±)** Cuts both ways — usually the most interesting document in the box.

Escalate immediately, mid-pass, without waiting for the memo: any 🔥🔥🔥, any (−) at 🔥🔥 or above, any spoliation indicator, any new-party lead, and anything that implicates a deadline (limitations, amend-pleadings).

---

## Hot document entry schema

Every hot doc gets an entry. Terse, mechanical, complete. Never editorialize into the quote.

```markdown
### HD-014 · 🔥🔥🔥 (−) · DEF-0004412–0004415
**Date:** 2024-03-11 09:42 CST
**Author → Recipients:** W. Smithers (Ops Mgr) → L. Leonard (Dispatch); cc: C. Carlson (Safety)
**Type / Source:** Email + attachment (Mar-2024 inspection log) · Custodian: Smithers · Prod. Vol. 2
**Quote (verbatim, ≤25 words):** "We both know that trailer shouldn't be on the road but we can't eat the downtime this week."
**Why it's hot:** Actual knowledge of the defect 6 days pre-incident, by the manager with authority to ground the unit. Speaks to knowledge + conscious indifference.
**Maps to:** Negligence — breach & proximate cause · Gross negligence (Tex. Civ. Prac. & Rem. Code § 41.001(11)(B)) — subjective awareness · Defeats "sudden emergency"
**Cuts against us:** Smithers's next email (DEF-0004420) claims he grounded it. Reconcile before using.
**Admissibility route:** Party-opponent statement, Tex. R. Evid. 801(e)(2)(D) (agent, scope, during relationship); self-authenticated by production under Tex. R. Civ. P. 193.7; attachment likely business record, Tex. R. Evid. 803(6).
**Use:** Smithers depo lead exhibit; MSJ response on gross negligence; mediation.
**Follow-up:** Pull full thread; Leonard's reply not produced → deficiency item D-07; add Smithers to 30(b)(6) topics; RFP the downtime/scheduling records.
**Reviewed:** 2026-07-15 · needs attorney verification against native
```

Rules that keep this defensible:
- **Quote verbatim and short.** If a paraphrase would do the work, paraphrase — but never paraphrase inside quotation marks.
- **Cite the Bates.** No Bates, no entry. If there's no Bates (raw subpoena return), assign an internal control number and say so.
- **Every entry maps to an element or a defense** — or it goes in the Unmapped Interest bucket (Pass 5 / issue-spotting), never silently dropped.
- **Record what cuts against it.** A hot doc memo that only argues one way will get the lawyer ambushed.
- **Admissibility route stated.** A document you can't get in isn't evidence, it's a rumor. Note the route and the anticipated objection.
- Flag anything read from OCR or a low-confidence extraction as **needs verification against the native/image**.

---

## The master index (persistence across sessions)

**Constraint to be honest about:** this environment's filesystem resets between sessions. Persistence is therefore *portable files the user keeps*, not server-side storage. The index is the deliverable that makes it work.

Canonical layout:

```
<matter-slug>-review/
├── master-index.json        # machine record — productions, custodians, coverage, counters
├── MASTER-INDEX.md          # human rollup — read this first next session
├── hot-docs/
│   ├── hot-docs.json
│   └── HOT-DOC-LOG.md
├── productions/             # one receipt memo per volume
├── issues/issue-register.md # incl. Unmapped Interest bucket
├── deficiencies/deficiency-log.md
├── chronology.md
└── review-log.md            # what was reviewed, what wasn't, by whom, when
```

**The protocol, every session:**

1. **Look for an existing index first.** Check the uploaded files for `master-index.json` or a `*-review/` folder. If the user is in a Claude Project, check project knowledge. If nothing's there, use `conversation_search` for the matter name before concluding it's a new matter.
2. **If none exists**, create the structure and say so plainly.
3. **Merge, never overwrite.** New volumes append. `HD-###` numbers are stable and never reused; supersede entries, don't renumber them.
4. **Every session ends by re-emitting the updated index** via `present_files`, with an explicit instruction: *save these back to the matter folder / upload to the Project so the next session picks up here.* If this step is skipped, the work is lost — say so.

Schema in `references/index-schema.md`. Run `scripts/build_report.py` to regenerate `MASTER-INDEX.md`, the hot-doc log, and an `.xlsx` review workbook from the JSON.

---

## Issue spotting for what isn't pled yet

An offensive review has a second job: finding the case you didn't know you had. This does not happen by "keeping an eye out" — it needs a mechanism. Read `references/issue-spotting.md` and run it deliberately at the end of every volume.

The three engines:

1. **Unmapped Interest bucket.** Any document that felt significant but maps to no pled element goes here — never in the trash. Cluster the bucket at volume close. Three documents about the same unpled thing is a new count.
2. **New-name detection.** Every person or entity in the production who isn't a party or known witness is a lead: an unnamed defendant, an agent whose conduct binds, a joint enterprise, an insurer, an indemnitor, a corporate parent. (Scripted — `scripts/intake_production.py` emits an entity roster.)
3. **Trigger checklist.** Evidence of prior similar incidents → negligent hiring/retention/supervision, gross negligence. Evidence of a policy or its absence → direct corporate liability. Evidence of concealment → fraudulent concealment + limitations tolling. Evidence of destruction → spoliation. Evidence of ratification by a vice-principal → exemplary damages against the entity. Full list in the reference.

**Every new issue carries a deadline.** New claim → check the amend-pleadings date in the scheduling order and limitations *in the same breath*. A new claim spotted after the deadline is a leave-to-amend fight; the same claim spotted a week earlier is free. Surface the date with the issue, always.

---

## Reference files

Read the one you need; don't load them all.

| File | Read it when |
|---|---|
| `references/hot-doc-signals.md` | Understanding *why* a signal is a signal; tuning the term bank; before Pass 2 |
| `references/production-intake.md` | Any new volume; load-file formats; the audit checklist; deficiency letters |
| `references/issue-spotting.md` | Pass 5–6; new claims/parties; negative space; spoliation |
| `references/index-schema.md` | Reading or writing `master-index.json` / `hot-docs.json` |
| `references/output-templates.md` | Producing any deliverable |

| Script | Does |
|---|---|
| `scripts/intake_production.py` | Ingest a volume (load file **or** PDF stack), audit it, merge into the master index |
| `scripts/scan_hot_terms.py` | Two sweeps: heat → ranked `queue.csv`; adverse → unranked `adverse-queue.csv` |
| `scripts/build_report.py` | Regenerate MASTER-INDEX.md, HOT-DOC-LOG.md, and the .xlsx workbook |

`--help` on each. All stdlib + pdfplumber/pypdf/openpyxl/PyYAML; OCR via tesseract when a page has no text layer.

Related skills: `texas-civil-litigation` and `texas-federal-civil-litigation` for elements, rule text, and the Bearstone house style; `persuasive-legal-writing` when a finding becomes brief text; `backdocket` to log findings to the matter of record.

---

## Gotchas: working rules
- **Lead, not finding.** Say it in every deliverable. The lawyer decides.
- **Read the (−) column first** in any summary you present. Bad news has a shorter fuse.
- **Never present a heat queue as if it were the whole review.** It finds candor, not adversity. If Pass 2B hasn't run, say so — an unrun adverse sweep is an unreviewed production, whatever the hot-doc count says.
- **Bates or it didn't happen.** Every assertion traces to a Bates range and a date.
- **Don't fabricate a quote.** If the text layer is garbage, say "illegible — verify against image," never guess. An invented quote in a hot-doc memo is a career event.
- **Privilege discipline.** If something looks inadvertently produced and privileged, **stop reading, flag it, and tell the user immediately** — clawback and ethics obligations attach fast and they belong to the lawyer, not the reviewer. Note it; do not mine it.
- **Confidentiality.** Productions are usually under a protective order. Honor designations in every artifact; don't stage AEO material where it doesn't belong.
- **Show the funnel math.** "18,412 docs → 2,209 after cull → 314 queued → 61 reviewed → 9 hot" tells the lawyer exactly how much risk is in the unreviewed remainder. A bare "found 9 hot docs" hides it.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
