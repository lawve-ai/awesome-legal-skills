---
name: "texas-insurance-coverage-and-bad-faith"
description: "Analyzes Texas first-party insurance claims and bad-faith exposure: reads the policy and endorsements, maps covered and excluded causes, runs the claim timeline against the Chapter 541 and 542 deadlines, and handles 542A notice, appraisal, claim-file discovery, removal and remand. Use for a denied or underpaid property, hail, wind, water, fire or business-interruption claim, or any claim against an insurer or adjuster. Does not draft the demand itself; use settlement-demand-package for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Texas First-Party Insurance Coverage & Bad Faith

The firm's lead practice area. This skill governs the substantive analysis: what the policy covers,
whether the carrier's handling violated the Insurance Code, what may be pleaded, and what the
statutory machinery does to fees, deadlines, and forum.

**Scope.** First-party claims by an insured against its own carrier (and the carrier's adjuster).
Out of scope and delegated: third-party *Stowers* demands and liability-policy duty-to-defend work;
workers' compensation, which has its own regime — see `texas-workers-compensation` and the
Ruttiger note in `references/common-law-duty.md`. Health, life, and disability first-party claims
use the same Chapter 541/542 spine but not Chapter 542A.

## Requirements

- No connector or runtime: the references and templates are bundled.
- A research connector or the cite-verify skill to verify authorities before filing.

## Sourcing the law (mandatory)

midpage is the preferred source of law. This skill bundles no rule text; everything codified
(Tex. Ins. Code, Tex. Civ. Prac. & Rem. Code, Tex. Bus. & Com. Code, 28 Tex. Admin. Code, U.S.C.)
and **all case law** come from midpage: `Midpage:searchLaws` → `Midpage:analyzeLaw` for statutes and regulations,
`search` → `Midpage:analyzeCaseDocument` for cases. `Midpage:analyzeLaw` is required before citing any
statute or regulation; `Midpage:analyzeCaseDocument` is required before citing any case; citator `treatment` is
read before relying on either. Never state what a statute or a case says from memory or from a web
snippet. Procedural rules (TRCP, TRE, FRCP, FRE, NDTX/EDTX local rules) are **not** statutes — take
those from `texas-civil-litigation` and `texas-federal-civil-litigation`, never from `Midpage:searchLaws`.

Read `references/legal-research-protocol.md` before the first citation in a session and follow it
exactly. `references/authorities.md` holds this skill's already-verified authorities with their
midpage deeplinks and verification date — read it first and re-verify only what is stale, has moved,
or is about to be quoted in a filing.

## The fixed workflow

Run these six steps in order. Skipping step 1 to get to step 3 is the characteristic way a
first-party case is lost.

**1. Read the policy as a document.** Get the *complete* certified policy, not the adjuster's
summary. Work the declarations page, then the forms and endorsement schedule, then each listed form.
Establish: named-peril or open-peril; each coverage part and its limit; deductibles (including
percentage wind/hail deductibles); RCV vs. ACV and the recoverable-depreciation holdback conditions;
ordinance or law; matching; business-interruption period of restoration; and every endorsement that
modifies the base form. Confirm that each form number on the schedule is actually in the production —
missing endorsements are common and change the answer. Work from
`references/templates/policy-and-timeline-worksheet.md`; the substantive reading guide is
`references/reading-the-policy.md`.

**2. Build the coverage timeline, then the causation map.** One row per event from binding through
the last denial: date, actor, document, and what it triggered. This single artifact drives the
prompt-pay analysis, the bad-faith narrative, and the adjuster deposition. Then map causation: which
perils contributed, in what sequence, and whether the policy has an anti-concurrent-causation clause.
Under the Texas doctrine of concurrent causes the **insured** carries the burden to segregate covered
from non-covered damage, and failure to segregate defeats recovery. An anti-concurrent-causation
clause displaces the common-law doctrine entirely and asks what *in fact* triggered the loss, not
what would have been sufficient. See `references/causation-and-exclusions.md`.

**3. Run the timeline against the statutory layer.** Three chapters, in this order:

- **Chapter 542, Subchapter B (prompt pay)** — acknowledge/investigate/request within 15 days;
  accept or reject within 15 business days of receiving all items; pay within 5 business days of
  accepting; and the outside 60-day payment clock. Violation carries statutory interest as damages
  plus reasonable and necessary attorney's fees. The rate is **18% per year** under § 542.060(a) —
  but in a Chapter 542A action it is instead simple interest at the Finance Code § 304.003 rate plus
  five percentage points. Getting that backwards is the single most common error in this area.
- **Chapter 541 (unfair settlement practices)** — the enumerated conduct, the two-year limitations
  period, actual damages, fees, and up to treble damages for a knowing violation.
- **Chapter 542A** — if the claim is a first-party claim on real property caused wholly or partly by
  forces of nature, 542A governs and reshapes everything: a 61-day pre-suit notice stating the
  *specific amount* owed, the carrier's election of legal responsibility that dismisses the adjuster
  with prejudice, and a fee formula in which an inflated demand destroys the fee award.

`references/chapter-542-prompt-pay.md`, `references/chapter-541-and-menchaca.md`,
`references/chapter-542a.md`.

**4. Apply Menchaca before pleading damages.** *USAA Texas Lloyds Co. v. Menchaca*, 545 S.W.3d 479
(Tex. 2018), states five rules governing whether extra-contractual liability can produce a recovery.
The operative question is never "did the carrier behave badly" — it is "does this plaintiff have a
right to policy benefits, or an injury independent of the loss of benefits?" Plead to a specific
Menchaca rule and know which jury findings that rule requires.

**5. Decide appraisal deliberately, before the carrier does.** Appraisal fixes the *amount of loss*,
not liability or coverage. It is fast and cheap and it also strips the file of its leverage: full
payment of an appraisal award discharges the contract claim, moots benefits-based bad-faith damages,
and — under *Rodriguez v. Safeco Insurance Co. of Indiana*, 684 S.W.3d 789 (Tex. 2024) — zeroes the
§ 542A.007 fee formula. Never invoke appraisal on a 542A file without pricing that consequence.
`references/appraisal.md`.

**6. Test the common-law claim separately.** The duty of good faith and fair dealing survives in
first-party insurance, but *Stoker* forecloses bad faith where a not-covered claim was promptly
denied, and the damages model is narrower than the Insurance Code's.
`references/common-law-duty.md`.

## First moves on a new file

Order matters more than speed. Before any letter goes out:

1. **Request the certified policy in writing**, plus the underwriting file and five years of renewal
   declarations. Nothing else in the workflow is reliable until the forms are in hand.
2. **Run the Chapter 542A screen** on the worksheet. It changes the notice, the interest rate, the fee
   math, and the forum, and it is a three-question test.
3. **Calendar three dates immediately**: the policy's own Suit Against Us clause, the Chapter 541
   two-year date, and the notice send-by date computed backward from the earlier of those two with the
   61-day period and a possible abatement built in. Enter them in Backdocket the same day.
4. **Audit the post-loss conditions** — notice, proof of loss, EUO, mitigation, prior claims — while
   the client's memory and documents are fresh. `references/duties-after-loss.md` has the intake list.
5. **Retain the causation expert with the segregation instruction in writing**, not after the
   carrier's engineer report lands.

## Gotchas: failure modes this skill exists to prevent
Each of these has a specific consequence, and each is preventable at the stage named.

- **Analyzing from a remembered form.** Texas carriers file thousands of company-specific forms and
  endorsements; the endorsement schedule decides the case. Step 1, every time.
- **Quoting 18% on a weather claim.** The Chapter 542A interest regime is different, and a demand or
  petition that states the wrong rate signals the file was not worked.
- **Writing the demand number as a negotiating position.** It becomes the denominator of the fee award
  for the rest of the case. Model the ratio before sending.
- **Naming the adjuster before the forum analysis.** The election moots the party and moves the case;
  the adjuster's conduct remains triable against the carrier either way.
- **Letting the carrier choose appraisal.** On a 542A file, appraisal plus payment plus interest ends
  the fee exposure. Price it before it is offered, not after.
- **Retaining an expert who cannot allocate.** A causation opinion that cannot segregate leaves no
  partial recovery if the jury disbelieves the "all of it" theory.
- **Treating a bona fide coverage dispute as bad faith.** A losing coverage position is not a
  Chapter 541 case; the pretextual investigation, the manufactured reason, or the delay after internal
  recognition of liability is.

## Decision rules that invert the intuitive answer

- **No coverage, no benefits-based bad faith.** Prove the contract claim first. An extra-contractual
  theory is not a substitute for coverage.
- **The insured segregates; the carrier pleads.** Exclusions are the carrier's affirmative defense
  under Tex. Ins. Code § 554.002, but once pleaded the insured must segregate covered damage.
- **A 542A demand is a fee calculation, not a negotiating position.** The judgment-to-demand ratio
  sets the fee award; below 0.2 the court may award no fees at all. Draft the number that can be
  proved, and document it.
- **The election moots the adjuster and usually the remand.** A § 542A.006 election made before
  removal makes the non-diverse adjuster improperly joined. *Advanced Indicator & Manufacturing, Inc.
  v. Acadia Insurance Co.*, 50 F.4th 469 (5th Cir. 2022). Plan the forum before suing the adjuster.
- **An appraisal award is not an admission of liability** — and payment of one does not automatically
  extinguish the prompt-pay claim, but it does extinguish the contract claim and the benefits-based
  extra-contractual damages.
- **Prompt-pay damages require an underlying liability finding.** Deadline violations alone are not
  enough; the carrier must accept liability or be adjudicated liable.

## Deliverables and hand-offs

Produce a coverage analysis from `references/templates/coverage-analysis-memo.md`. Attack the carrier's denial or
reservation-of-rights letter with `references/templates/coverage-position-letter-attack.md`. Build carrier
discovery from `references/templates/claim-file-discovery-checklist.md`, which is written around the *In re
National Lloyds* limits on comparable-claim discovery.

Hand off: the § 542A pre-suit notice and any demand package to `settlement-demand-package`; the
petition, venue, and state-court procedure to `texas-civil-litigation`; removal, remand, and NDTX or
EDTX filing to `texas-federal-civil-litigation` and `references/removal-and-remand.md`; citation
form, the Protagonist Rule, and formatting to `style-and-citation`; claim, deadline, and
document-management entries to `backdocket`; comp-carrier conduct to `texas-workers-compensation`.

## Reference files

- `references/legal-research-protocol.md` — the midpage-first sourcing protocol and citation surfaces.
- `references/authorities.md` — verified authority table: citation, proposition, treatment, deeplink.
- `references/reading-the-policy.md` — dec page, forms schedule, ISO and Texas forms, named vs. open
  peril, RCV/ACV holdback, ordinance or law, matching, business interruption, burden allocation.
- `references/causation-and-exclusions.md` — concurrent causes, the segregation burden,
  anti-concurrent-causation clauses, ensuing loss, and the exclusion-drafting patterns that decide
  hail and water files.
- `references/chapter-542-prompt-pay.md` — every deadline, the two interest regimes, elements, and
  the appraisal-payment cases.
- `references/chapter-542a.md` — notice, abatement, election, and the fee formula, with the drafting
  and forum consequences.
- `references/chapter-541-and-menchaca.md` — the enumerated practices, remedies, limitations, and the
  five Menchaca rules with the jury findings each requires.
- `references/appraisal.md` — when to invoke, scope, waiver, setting an award aside, and what
  payment does and does not moot.
- `references/common-law-duty.md` — Arnold, Stoker, Giles, Simmons, and the Ruttiger boundary.
- `references/duties-after-loss.md` — notice and the prejudice rule, proof of loss, EUOs, cooperation,
  suit-limitation clauses, and the assignment and appraisal-participation traps.
- `references/removal-and-remand.md` — amount in controversy, improper joinder, the post-election
  removal problem, and § 1447(c) fees.

## Assets

- `references/templates/policy-and-timeline-worksheet.md` — policy intake fields and the coverage-timeline grid.
- `references/templates/claim-file-discovery-checklist.md` — the carrier-directed document and deposition list.
- `references/templates/coverage-position-letter-attack.md` — a structured attack on a denial or ROR letter.
- `references/templates/coverage-analysis-memo.md` — the output template for a coverage opinion.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `midpage`: Midpage Deep-Read Engine Manual
- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `settlement-demand-package`: Texas Stowers & 542A Demand Packages
- `texas-workers-compensation`: Texas Workers' Compensation Act & DWC Rules

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
