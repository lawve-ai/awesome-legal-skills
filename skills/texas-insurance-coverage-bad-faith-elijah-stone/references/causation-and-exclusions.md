# Causation, concurrent causes, and exclusions

## Contents

- [1. Burden allocation](#1-burden-allocation)
- [2. The common-law doctrine of concurrent causes](#2-the-common-law-doctrine-of-concurrent-causes)
- [3. Anti-concurrent-causation clauses](#3-anti-concurrent-causation-clauses)
- [4. Ensuing loss](#4-ensuing-loss)
- [5. Exclusion families to work through on every property file](#5-exclusion-families-to-work-through-on-every-property-file)
- [6. Pleading and charge implications](#6-pleading-and-charge-implications)


This is where Texas first-party cases are won and lost, and where the intuitive answer is usually
wrong. Two entirely different frameworks apply depending on one clause in the policy.

Verified citations for everything below are in `authorities.md`. Re-verify before filing.

---

## 1. Burden allocation

**Open-peril policy.** The insured proves a fortuitous direct physical loss to covered property in
the policy period. The insurer then bears the burden to plead and prove an exclusion — Tex. Ins. Code
§ 554.002 makes exclusion language an avoidance or affirmative defense, and *JAW The Pointe, L.L.C.
v. Lexington Insurance Co.*, 460 S.W.3d 597 (Tex. 2015), states the shift: if the insurer proves an
exclusion applies, the burden shifts back to the insured to show an exception to the exclusion brings
the claim back within coverage.

**Named-peril policy.** The insured proves the loss was caused by a listed peril. There is no
burden-shift on the grant.

**But once an exclusion is pleaded, the insured's segregation burden attaches in both.**
*Travelers Indemnity Co. v. McKillip*, 469 S.W.2d 160 (Tex. 1971), is the anchor: where the insurer
pleads an exclusion, the insured must prove and secure findings that the damage was caused *solely*
by the covered peril, or segregate the damage caused by the covered peril from that caused by the
excluded peril, and must produce evidence affording a reasonable basis for estimating the amount or
proportion attributable to the covered risk. Proving that the covered peril was the "dominant
efficient cause" is not enough. The Fifth Circuit applied the same rule in *Advanced Indicator &
Manufacturing, Inc. v. Acadia Insurance Co.*, 50 F.4th 469 (5th Cir. 2022).

**Operational consequence.** Segregation is an *expert* problem, not a briefing problem. Retain the
engineer or contractor with the segregation opinion in mind from the first inspection, and instruct
the expert in writing to (a) identify each contributing cause, (b) allocate damage among them, and
(c) state the methodology. A retained expert who says "the hail caused all of it" and cannot allocate
if the jury disbelieves him hands the carrier a directed verdict on a record that would otherwise
have supported a partial recovery.

## 2. The common-law doctrine of concurrent causes

Where covered and non-covered perils combine to create a loss, the insured recovers only the portion
of the damage caused **solely by the covered peril**. This is not an affirmative defense; it is an
expression of the rule that the insured recovers only for covered events, so failure to segregate
defeats recovery entirely rather than merely reducing it.

The pairs that generate this in Texas practice:

| Covered | Non-covered / excluded | Where it bites |
|---|---|---|
| Wind, hail | Wear and tear, deterioration, faulty workmanship, faulty design, pre-existing damage | Every roof claim. The carrier's engineer will testify the roof was at end of life. |
| Wind | Flood, surface water, storm surge | Coastal and hurricane files. |
| Sudden and accidental discharge of water | Continuous or repeated seepage or leakage over weeks or months | Slab and plumbing leaks; the carrier's position is almost always "long-term." |
| Storm-created opening admitting rain | Rain entering through an opening not created by a covered peril | Interior water damage claims. |
| Hail | Prior hail event outside the policy period, or before the insured's ownership | Serial-storm markets like DFW. The date-of-loss fight *is* the coverage fight. |
| Physical damage | Mold, rot, corrosion (subject to exclusions and any ensuing-loss clause) | *Fiess* territory. |

**Date of loss is a coverage element in a serial-hail market.** Pull the NOAA/NWS storm-report data
and any hail-verification vendor report for every candidate date, and lock the date down with the
insured's own contemporaneous evidence (photographs, contractor invoices, HOA notices, neighbor
claims) before the carrier's engineer picks a date outside the policy period.

## 3. Anti-concurrent-causation clauses

If the policy contains an anti-concurrent-causation ("ACC") clause — typically a lead-in stating the
insurer will not pay for loss caused **directly or indirectly** by the listed exclusions, "regardless
of any other cause or event contributing concurrently or in any sequence to the loss" — then the
common-law doctrine of concurrent causes does **not** apply. *JAW The Pointe* is the controlling
Texas Supreme Court statement:

- Read with a flood exclusion, an ACC clause excludes **any** damage caused by a combination of wind
  and water; only damage caused exclusively by wind is covered.
- The clause displaces the common-law doctrine the Court had applied to policies without one.
- The inquiry is **what in fact triggered the loss, not what in theory was sufficient**. In *JAW*
  the insured argued the wind damage alone exceeded the 50% substantial-damage threshold and would
  have triggered the ordinances by itself. That was irrelevant: because the excluded flood damage in
  fact contributed to the enforcement, the policy excluded the ordinance-compliance costs.
- Because the claim was not covered, the statutory bad-faith claim failed with it.

**How to attack an ACC clause on a plaintiff's file:**

1. **Confirm it is actually in the operative form and applies to the exclusion the carrier is
   invoking.** ACC lead-ins are often attached to only one group of exclusions. An exclusion in a
   different section may not carry the lead-in.
2. **Separate the property, not the cause.** *State Farm Lloyds v. Johnson*, 290 S.W.3d 886 (Tex.
   2009), distinguishes a single injury with competing causes from different types of damage to
   *different items* of property. If the roof was destroyed by wind before any water arrived, and the
   contents were destroyed by water, those are different items of property with different causes —
   the ACC clause has nothing to combine.
3. **Attack the sequence factually.** Establish wind damage that was complete before the excluded
   peril arrived, with timestamps: weather-radar sequencing, tide and surge gauges, 911 and utility
   outage records, security-camera and neighbor footage, and the insured's own timeline.
4. **Read the exception structure.** Some forms exclude flood but except ensuing loss, or except
   damage from a specific covered peril; the burden is back on the insured once the exclusion is
   proved.
5. **Look for the coverage that sits outside the ACC lead-in** — additional coverages, debris
   removal, ordinance or law with its own trigger language, business income at a *dependent* property
   that was not itself flooded.

## 4. Ensuing loss

An ensuing-loss clause returns coverage for a loss that *follows from* an excluded peril. *Fiess v.
State Farm Lloyds*, 202 S.W.3d 744 (Tex. 2006), sets the Texas construction and it is narrow:

- An "ensuing loss" is a loss that follows as a consequence of a preceding event; the covered
  intervening cause must be the **result**, not the cause, of the excluded peril.
- The "if the loss would otherwise be covered under this policy" proviso makes the ensuing-loss
  sentence yield to the exclusion, not the other way around.
- A mold exclusion cannot be evaded by deeming all mold to be "water damage." Applying *noscitur a
  sociis* alongside neighbors like "building collapse" and "glass breakage," "water damage" in that
  clause means something more substantial than every tiny leak or seep.

Practical read: plead ensuing loss only where the sequence genuinely runs excluded-peril → covered
intervening event → the damage claimed, and where the intervening event is itself substantial. An
ensuing-loss theory that simply renames the excluded damage will not survive summary judgment.

## 5. Exclusion families to work through on every property file

Run this list against the actual form before conceding anything:

- **Wear and tear, deterioration, inherent vice, latent defect, marring, mechanical breakdown.**
- **Faulty, inadequate, or defective design, workmanship, construction, materials, or maintenance** —
  often with an ensuing-loss carve-back. In new-construction and post-remodel files this is the
  carrier's main argument.
- **Water** — flood, surface water, waves, tidal water, overflow, water below the surface of the
  ground, and (in many forms) water backup unless endorsed.
- **Earth movement** — settling, cracking, shrinkage, bulging, expansion of foundations, pavements,
  patios, walls, floors, roofs, or ceilings; often with a carve-out for ensuing loss caused by water
  damage.
- **Continuous or repeated seepage or leakage** over a stated period (14 days, 30 days, "a period of
  weeks, months or years") — the plumbing-leak battleground. The temporal threshold is a *fact*
  question, and the carrier will try to prove it with a plumber's tuberculation observation. Get an
  independent plumbing and moisture-mapping opinion.
- **Mold, fungus, rot, wet or dry rot, bacteria** — with sublimits and remediation caps.
- **Neglect** — the insured's failure to use all reasonable means to save and preserve property at
  and after the loss. This overlaps with the mitigation duty in `duties-after-loss.md`.
- **Vacancy** — commercial forms typically suspend or reduce coverage for specified perils after a
  stated vacancy period. Check the definition of "vacant" (percentage of the building rented or used
  for customary operations) before conceding it.
- **Ordinance or law** — excluded in the base form; see `reading-the-policy.md`.
- **Wind/hail exclusion or roof-surfaces limitation endorsements** — check the schedule.
- **Cosmetic damage endorsements** on metal roofs.

## 6. Pleading and charge implications

- Plead the coverage theory precisely. If the loss is a combination and the policy has no ACC clause,
  plead the covered portion and be prepared to prove the allocation.
- If the carrier pleads exclusions, expect (and prepare for) a *McKillip*-style submission asking the
  jury for the proportion attributable to the excluded peril. Under *McKillip* the trial court erred
  in refusing to submit a question on whether the damage was caused by a combination and, if so, the
  percentage attributable to the excluded peril. Design the expert opinion to answer that question.
- Charge design is governed by the Texas Pattern Jury Charges, which are copyrighted and are not in
  midpage or in this skill. Build the element list from the verified statutes and cases here, then
  cross-check the PJC volume in the office.
- If the file is in NDTX or EDTX, coordinate the segregation expert with the Rule 26(a)(2)(B) report
  deadline through `texas-federal-civil-litigation`; a segregation opinion disclosed late is a
  segregation opinion excluded.
