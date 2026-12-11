---
name: "claim-value-capper"
description: "Finds the legal ceiling on a Texas claim: every statutory damages cap, governmental and federal immunity limit, exemplary-damages cap and fee restriction that bounds recovery, with a calculator for the CPI-indexed medical-liability cap. Use when asked what a case could be worth at most, whether caps apply, or before a demand or valuation. States what is impossible, not what is likely: it does not value the case."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Claim Value Capper

## Requirements

- Python 3.9 or later for `scripts/cap_74303.py` (standard library only).
- The current CPI-W value from the Bureau of Labor Statistics (network access, or the user supplies it).

## What this skill does

It answers one question: **what is the most this claim can recover, and what
facts move that ceiling?**

It does **not** assign a value. Valuation — liability strength, causation,
venue, jury profile, collectibility, comparables — is the attorney's
judgment, and an affirmative valuation engine is future work. Do not let a cap analysis masquerade as a
case evaluation. A cap says what is impossible, not what is likely.

Caps bite from the top down, so they matter in two situations and are noise
everywhere else:

1. The claim's plausible value approaches the ceiling — the cap is the real
   number and negotiation strategy changes.
2. The defendant's status is unresolved — the same facts are worth $2.65M or
   $250,000 or nothing, and **resolving status is worth more than refining
   the damages model.**

Say which of those applies. If neither does, say the caps are non-binding at
the current working value and stop. That is a complete answer.

## Protocol

### 1. Gather the cap-relevant facts

Pull from Backdocket (claim record, custom fields, ledger) and the matter
file. These are the only facts that drive the analysis:

- **Who each defendant is** — entity type, corporate form, ownership, and
  governmental affiliation. Not the trade name; the legal entity.
- **Who each individual provider or actor is employed by**, and who controls
  the details of their work.
- **Injury or death**, and for death, whether wrongful death, survival, or
  both.
- **Practice area** — health care, premises, auto, products, employment,
  first-party insurance, civil rights, dram shop, workers' comp.
- **Damages categories with amounts** — medical/hospital/custodial care
  separated from all other economic damages, separated from noneconomic.
  The split is what the caps operate on.
- **Whether exemplary damages are in play**, and on what conduct.
- **Date of loss and expected judgment/settlement date** — one cap is
  indexed to it.

Anything you cannot establish is an **open status question**, not an
assumption. Name it and say what would resolve it.

### 2. Run the decision tree

Work in this order. The first question usually decides the case.

**Q1 — Is any defendant governmental, or deemed governmental?**
Check the entity's enabling statute, not its name. Watch for the entities
that are governmental without looking it: hospital districts and
authorities; hospital-district management contractors (Health & Safety Code
§ 285.072); supported medical schools, their faculty and residents (Health
& Safety Code §§ 312.006–.007); economic development corporations; housing
authorities; transit authorities. If yes → `references/texas-damages-caps.md`
§ B, and check the § 101.106 election trap before anyone files anything.

**Q2 — Is any defendant federal, or deemed federal?**
FQHCs and their contracted practitioners are deemed federal employees under
42 U.S.C. § 233 — check HRSA deemed status **for the year of the incident**;
deeming is annual and does not carry forward. If yes → § C. Flag the SF-95
sum-certain ceiling immediately; it is set before discovery and cannot
usually be raised.

**Q3 — Is this a health care liability claim?**
The definition is broad (§ 74.001(a)(13)) and recharacterization does not
work. If yes → § A, and apply § 74.301 and § 74.303 in that order.

**Q4 — What practice-area caps apply?** → § D–I.

**Q5 — Are exemplary damages capped, and is a cap-buster available?**
→ § D. In a wrongful-death HCLC, exemplary damages sit *inside* the
§ 74.303 cap, so their value is pressure, not recovery.

**Q6 — Is there a fee cap?**
Fee restrictions are part of the ceiling on firm recovery even when damages
are uncapped: Ins. Code § 542A.007, FTCA 28 U.S.C. § 2678, PLRA 42 U.S.C.
§ 1997e(d). Model these; they routinely matter more than the damages cap.

### 3. Recompute the indexed cap — every single time

CPRC § 74.303 is the only cap that moves. Never carry a figure forward from
a prior memo or from this skill's references. Recompute it:

1. Get the current **CPI-W, seasonally adjusted, U.S. City Average, All
   Items** — BLS series `CWSR0000SA0`. The statute names this series on its
   face; CPI-U and the unadjusted series are both wrong.
2. Run `scripts/cap_74303.py <current_index>`, or compute
   `$500,000 × (current ÷ 61.400)`.
3. Report the index **month and value** alongside the figure, and put them
   on the face of any proposed judgment.

Seasonally adjusted values are revised annually, so state your vintage.
Because the cap is measured at final judgment or settlement, **delay raises
it** — the opposite of every other cap here.

### 4. Report

Use this format. Never output a single blended number.

> **PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT**
>
> **Matter · Backdocket claim ID · date of analysis**
>
> **Ceiling:** [amount, or "uncapped"] — [which cap, cited]
>
> | Damages bucket | Amount / status | Cap applied | Capped to |
> |---|---|---|---|
> | Medical, hospital, custodial care | | | |
> | Other economic | | | |
> | Noneconomic | | | |
> | Exemplary | | | |
> | Prejudgment interest | | | |
>
> **Binding constraint:** [the one cap that actually limits recovery, or
> "none at the current working value"]
>
> **Open status questions:** [each, with what resolves it and what it is
> worth — state both outcomes in dollars]
>
> **Fee ceiling:** [if any]
>
> **Not determined:** [what you could not establish, and why]

Rules for the report:

- **Show both branches.** When status is unresolved, give the capped and
  uncapped figures side by side. Never average them and never pick one.
- **Cite every cap** to its section. Anything going outside the firm runs
  through `cite-verify` first.
- **Separate the uncapped bucket.** In a wrongful-death HCLC, necessary
  medical/hospital/custodial care rides outside the cap entirely and is
  often the largest recoverable component — say so, because it changes what
  the file should be spending money to document.
- **Silent-zero applies.** If Backdocket, CiteLaw, or any source did not
  answer, say which and mark the section incomplete. Never report a missing
  source as a clean result.

### 5. Writes are gated

Backdocket is the system of record for claim values. Writing "Estimated
Settlement Value," "Top Value," or "Settlement Value Analysis" is a
case-file write under `firm-core`: show the exact payload and get an
explicit yes. One yes per field. Never write a cap figure into a value
field — a ceiling is not an estimate, and the fields are read as estimates.

## Conventions this skill assumes

`firm-core` governs — systems of record, the approval matrix, PHI lanes,
silent-zero, and the work-product label. Medical records supporting the
damages model stay in the records lane (Backdocket, SharePoint, Mary,
Tavrn/Chart Squad); Slack and Asana get de-identified summaries only.

Portfolio figures are **gross planning values**, never revenue, cash, or
probability-weighted forecasts, and active and pending matters report
separately.

## Composes with

- `backdocket` — pulling the claim record and damages fields
- `legal-research` — when a cap's application to a defendant is genuinely
  contested and needs authority
- `cite-verify` — mandatory before any cap analysis leaves the firm
- `texas-civil-litigation`, `texas-federal-civil-litigation`,
  `texas-workers-compensation` — substantive background
- `settlement-demand-package` (bearstone-firm) — the demand number must
  respect the ceiling this skill produces

## References

- `references/texas-damages-caps.md` — the full cap tables by practice area,
  with statutory citations, controlling cases, and the traps behind each.
- `scripts/cap_74303.py` — the § 74.303 CPI calculator.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `legal-research`: Legal Research Orchestrator (Six Engines)
- `cite-verify`: Cite-Verify: Pre-Filing Citation Gate
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `settlement-demand-package`: Texas Stowers & 542A Demand Packages
- `texas-workers-compensation`: Texas Workers' Compensation Act & DWC Rules

## Gotchas

- Check a defendant's enabling statute, not its name: hospital districts, their management contractors, supported medical schools and their residents, and several authorities are governmental without looking it.
- Federal deeming of health centers is annual. Check deemed status for the year of the incident, not today.
- The SF-95 sum certain is fixed before discovery and usually cannot be raised later, so flag it on day one.
- Never carry the § 74.303 figure forward. Recompute it from the seasonally adjusted CPI-W series the statute names; CPI-U and the unadjusted series are both wrong.
- In a wrongful-death health-care claim, exemplary damages sit inside the § 74.303 cap, so they are pressure, not extra recovery.
- Fee caps often matter more than damages caps. Model them.

## Internal tools mentioned

`firm-core` is the author's internal tooling and not published. Skip any step that depends on it, or point it at your own equivalent.

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
