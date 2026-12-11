# Removal and remand in a first-party insurance case

## Contents

- [1. The structural problem](#1-the-structural-problem)
- [2. The Fifth Circuit rule](#2-the-fifth-circuit-rule)
- [3. Planning the forum](#3-planning-the-forum)
- [4. Amount in controversy](#4-amount-in-controversy)
- [5. Timing and procedure](#5-timing-and-procedure)
- [6. Fees on remand](#6-fees-on-remand)
- [7. Post-removal checklist](#7-post-removal-checklist)


Verified cases, with midpage links, are in `authorities.md`. For federal procedure, pleading, and
local-rule mechanics, use `texas-federal-civil-litigation`; for state-court pleading and venue, use
`texas-civil-litigation`. This file covers only what is specific to a first-party carrier case.

Bearstone files land in NDTX and EDTX. Forum is usually decided in the first thirty days, and in a
Chapter 542A case it is usually decided by the carrier, not by the plaintiff.

---

## 1. The structural problem

The carrier is diverse. The adjuster — a Texas resident or a Texas-based adjusting firm — is not.
Naming the adjuster has historically been the way to keep the case in state court. Chapter 542A
largely dismantled that.

**Section 542A.006 election.** The insurer may elect in writing to accept whatever liability its agent
(defined in § 542A.001(1) to include an **adjuster**) might have to the claimant. A pre-suit election
means no cause of action exists against the agent and any suit against the agent must be dismissed
with prejudice; a post-filing election requires dismissal with prejudice. The election is
irrevocable. See `chapter-542a.md` for the full mechanics, including the conditional-election defect
in § 542A.006(e) and the deposition sanction in § 542A.006(d).

## 2. The Fifth Circuit rule

*Advanced Indicator & Manufacturing, Inc. v. Acadia Insurance Co.*, 50 F.4th 469 (5th Cir. 2022):

- Improper joinder is assessed on **the plaintiff's possibility of recovery against the non-diverse
  defendant at the time of removal**.
- An insurer's § 542A.006 election made **after suit was filed in state court but before removal**
  renders the adjuster **improperly joined**, because the statute's mandate that the agent be
  dismissed with prejudice means the plaintiff has no possibility of recovery against him.
- The differences between § 542A.006(b) (pre-suit election) and § 542A.006(c) (post-suit election) are
  **not material** so long as the insurer elects before removal.
- **Improper joinder is an exception to the voluntary-involuntary rule**, which otherwise provides
  that a case non-removable when commenced becomes removable only by the plaintiff's voluntary act.
- Judge Engelhardt, concurring, wrote that the holding "all but eviscerates the voluntary-involuntary
  rule," because a defendant can now take a post-filing, pre-removal action that negates the claim
  against the in-state defendant. Cite the concurrence as a concurrence if the point is made.

The same opinion applies the Texas concurrent-causation doctrine and confirms that the insured carries
the burden of segregating damage attributable solely to the covered event — see
`causation-and-exclusions.md`.

## 3. Planning the forum

Decide before filing, not after removal.

**If state court matters** (a favorable county, a faster docket, TRCP practice, an unfavorable federal
judge):

- **Move fast after the § 542A.003 notice.** The carrier has 61 days of warning and will often elect
  during that window. There is no way to prevent a pre-suit election.
- **Consider whether the adjuster claim is worth having at all.** Post-election it is worthless as an
  anchor, and § 542A.006(g) means the adjuster's conduct is still triable against the insurer and the
  judgment must include any liability that would have been assessed against the agent. The substance
  is preserved; only the party is gone.
- **Look for a genuinely non-diverse, non-"agent" defendant** — the independent engineering firm, the
  estimating vendor, the insurance agent who sold the policy (an agent-placement claim is not a claim
  against an "agent ... who performs any act on behalf of an insurer" *related to the claim*, and it
  is worth analyzing separately). Do not name a defendant without a good-faith basis; improper-joinder
  litigation is expensive and Rule 11 applies.
- **Watch the amount in controversy.** See § 4.

**If federal court is acceptable or preferable,** stop fighting the forum and spend the effort on the
merits. In NDTX and EDTX the local rules, the disclosure regime, and the summary-judgment practice are
predictable — see `texas-federal-civil-litigation`.

## 4. Amount in controversy

Diversity removal requires more than $75,000, exclusive of interest and costs. In a first-party case
the components are the unpaid policy benefits, Chapter 541 actual damages, treble damages where
pleaded, attorney's fees where recoverable by statute, and (subject to the "exclusive of interest"
language) an argument about § 542.060 interest, which is denominated **as damages** by the statute
rather than as interest on a judgment. Expect that fight; the § 542.060(a)/(c) text calling the
interest "damages" is the hook.

**Texas pleading interacts with this.** Tex. R. Civ. P. 47(c) requires a damages range statement in
the petition, and the range selected is the first thing a removing defendant quotes. Coordinate the
Rule 47(c) election with the forum strategy — the rule text is in `texas-civil-litigation`; do not
quote it from memory. A binding stipulation that damages will not exceed the jurisdictional amount is
the classic tool where staying in state court is genuinely worth capping the case, and it must be
filed with or before the petition to be effective against removal. Never cap a case the client cannot
afford to cap.

## 5. Timing and procedure

Handled in `texas-federal-civil-litigation`; the deadlines that matter here:

- The 30-day removal clock, and the "other paper" trigger when a later document first reveals
  removability.
- The one-year outer limit on diversity removals, and its bad-faith exception.
- The 30-day deadline to move to remand for a **procedural** defect (28 U.S.C. § 1447(c)); subject-
  matter jurisdiction defects are not waivable and may be raised at any time.
- Consent of all properly joined and served defendants.

## 6. Fees on remand

*Martin v. Franklin Capital Corp.*, 546 U.S. 132 (2005):

- **Absent unusual circumstances, a court may award fees under § 1447(c) only where the removing party
  lacked an objectively reasonable basis for seeking removal**; where an objectively reasonable basis
  exists, fees should be denied.
- "May" connotes discretion; fees are not automatic on remand.
- Unusual circumstances may include the plaintiff's delay in seeking remand or failure to disclose
  facts necessary to determine jurisdiction.

**Realistic assessment for this practice area.** After *Advanced Indicator*, a removal following a
timely § 542A.006 election has an objectively reasonable basis, and a fee motion will fail. Reserve
§ 1447(c) fee requests for removals with a genuine defect — an untimely notice, a missing consent, a
removal by a non-party, or an amount in controversy asserted without support.

## 7. Post-removal checklist

- [ ] Was the election **written**, delivered **to the claimant**, and made **before removal**? An
      election after removal does not create jurisdiction that did not exist at removal.
- [ ] Was the election **conditioned** in a way that lets the insurer avoid liability for claim-related
      damage caused by the agent? § 542A.006(e) makes a conditioned election ineffective to obtain
      dismissal — this is the one direct attack.
- [ ] Was the insurer **in receivership** when the action was commenced? § 542A.006(h) bars the
      election and requires the court to disregard any prior election.
- [ ] Serve a **notice of intent to depose the adjuster** immediately. If the carrier cannot produce
      the adjuster at a reasonable time and place, § 542A.006(d) turns off §§ 542A.007(a), (b), and
      (c) — the entire fee cap — unless the court makes one of three findings.
- [ ] Was every properly joined and served defendant's consent obtained?
- [ ] Was the notice of removal timely on the correct trigger?
- [ ] Is the amount in controversy actually supported, or merely asserted?
- [ ] Calendar the 30-day remand deadline for procedural defects.
- [ ] Re-plead in federal form and satisfy the certificate of interested persons and any AI-citation
      disclosure required by the district's local rules — `texas-federal-civil-litigation`.
