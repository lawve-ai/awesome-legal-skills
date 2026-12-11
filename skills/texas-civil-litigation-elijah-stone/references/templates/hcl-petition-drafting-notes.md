# Drafting Notes — Health Care Liability Petition (Springfield Health / Quasi-Governmental Hospitals)

## Contents

- [Step Zero — Map the defendant structure BEFORE anything else](#step-zero--map-the-defendant-structure-before-anything-else)
- [The § 101.021(2) waiver problem (governmental-unit counts)](#the--1010212-waiver-problem-governmental-unit-counts)
- [Chapter 74 requirements woven into the petition](#chapter-74-requirements-woven-into-the-petition)
- [After filing — two clocks start](#after-filing--two-clocks-start)


These notes accompany `references/templates/hcl-petition.md`. Read the relevant note before drafting that section. **Do not include these notes in the final filed petition.** They encode the two bodies of law that stack on top of ordinary Texas pleading practice in these cases: Tex. Civ. Prac. & Rem. Code **ch. 74** (the Texas Medical Liability Act, applicable to every HCLC) and **ch. 101** (the Texas Tort Claims Act, applicable only when a defendant is a governmental unit or its employee).

Statutory figures and deadlines in these notes were verified August 2026. Before filing, re-pull the current text of every cited section — run the cite-verify skill on the finished draft.

---

## Step Zero — Map the defendant structure BEFORE anything else

This is the single highest-stakes analysis in the case, because §§ 101.106(a)–(b) make your first filing an **irrevocable election**. Misidentify who employs whom and you can permanently bar the claim.

### Mixed private/governmental hospital systems (illustrated with the fictional Springfield Health System)

*The system, entities and facilities below are fictional; they illustrate a structure common among university-affiliated systems in Texas. Run this analysis on the real defendant's actual ownership and employment structure.*

Springfield Health System is a **joint venture**: Burns Health Partners (private, for-profit) holds a controlling interest and operates the hospitals; a state university system holds a minority interest. Consequences:

- **The hospitals are PRIVATE defendants.** Springfield General's legal entity is **Springfield Regional Hospital, LLC** (d/b/a Springfield General / Springfield Health System). Shelbyville General is operated by a parallel Burns Health Partners JV entity (believed to be Shelbyville Hospital, LLC — **confirm the exact entity and its registered agent via the Texas Secretary of State SOSDirect and the Texas HHS hospital-license lookup before filing**; the same goes for any other Springfield Health System facility). These LLCs get **no sovereign immunity, no TTCA caps, no § 101.101 notice**. Sue them like any private hospital under ch. 74.
- **Many of the physicians are STATE employees.** Springfield State University Health Science Center — a state institution (confirm the current component-institution name in Tex. Educ. Code § 65.02 or the governing statute for the real system) — has hired hundreds of physicians as faculty (e.g., "clinical assistant professor") who practice inside the private Burns Health Partners hospitals. A Springfield State University faculty physician acting in the scope of that state employment is protected by § 101.106 even though the building, the billing, and the nursing staff are all private.
- **The same split can appear at other quasi-governmental systems** (county hospital districts staffed by private physician groups are the mirror image: governmental hospital, private doctors). Always run the analysis both ways.

### The investigation, before drafting

For **every** physician and mid-level in the chain of care, determine the actual employer:

1. Pre-suit records and the § 74.052 authorization production — look at billing entities, letterhead, employment references.
2. Springfield State University faculty directory / provider profile pages (faculty titles signal state employment).
3. Texas Medical Board profile (practice addresses, employers).
4. If ambiguous, address the § 74.051 notice to the physician at both the hospital and the university and resolve before filing.

Classify each potential defendant into one of three buckets, which drive the petition paragraphs used:

| Bucket | Examples | Petition treatment |
|---|---|---|
| Private institution | Springfield Regional Hospital, LLC; private physician groups; Burns Health Partners staffing entities | ¶ 4; ordinary ch. 74 count (Count I) |
| Governmental unit | Springfield State University (or its health science center); a hospital district | ¶ 5, ¶ 11; TTCA count (Count II); § 101.021(2) analysis mandatory |
| Individual who is a government employee | Springfield State University faculty physician acting in scope | **Generally do NOT name individually** — see § 101.106 below |

### The § 101.106 election-of-remedies trap

Quote-level rules (verified against current text):

- **(a)** Filing suit **against the governmental unit** "constitutes an irrevocable election … and immediately and forever bars any suit or recovery … against any individual employee … regarding the same subject matter."
- **(b)** Filing suit **against any employee** "immediately and forever bars any suit or recovery … against the governmental unit regarding the same subject matter unless the governmental unit consents."
- **(e)** If you sue both, the employees "shall immediately be dismissed" on the unit's motion.
- **(f)** A suit against an employee for scope-of-employment conduct that "could have been brought under this chapter against the governmental unit … is considered to be against the employee in the employee's official capacity only," and on the employee's motion the suit "shall be dismissed unless the plaintiff files amended pleadings dismissing the employee and naming the governmental unit as defendant on or before the 30th day after the date the motion is filed."

*Franka v. Velasquez*, 332 S.W.3d 367 (Tex. 2011), holds that "could have been brought under this chapter" is satisfied for **all common-law tort claims, including medical malpractice, regardless of whether the TTCA actually waives immunity**. So suing a Springfield State University faculty physician individually buys you (1) a § 101.106(f) motion, (2) a forced 30-day substitution of Springfield State University, and (3) a defendant against whom the § 101.021(2) waiver probably fails — while § 101.106(b) may have already barred a voluntary suit against the unit. There is no individual-capacity malpractice recovery against a government physician acting in scope; recovery is limited to what the TTCA affords.

**Practical drafting posture:** where the negligent actors are the *private* hospital's nurses/staff or private-group physicians, build the case on the private defendants and do not name government-employed physicians at all. Name the governmental unit only when (a) a government employee's negligence is essential to recovery AND (b) you have a genuine § 101.021(2) tangible-property theory AND (c) you accept the § 101.023(a) caps. Where you must proceed against a government employee's conduct, sue the **unit**, never the employee (subject to the scope-of-employment exception in (f) — pleading a physician was acting *outside* scope, e.g., moonlighting under a purely private arrangement, defeats (f), but plead it only with a good-faith basis).

If a § 101.106(f) substitution happens to you mid-case: the 120-day § 74.351 expert-report clock **restarts** as to the substituted governmental unit from the date the amended petition names it. *Springfield Health Sci. Ctr. at Houston v. Cheatham*, 357 S.W.3d 747 (Tex. App.—Houston [14th Dist.] 2011, pet. denied).

---

## The § 101.021(2) waiver problem (governmental-unit counts)

The TTCA waives immunity for personal injury "caused by a condition or use of tangible personal or real property" only. The controlling gloss is *Univ. of Tex. Med. Branch v. York*, 871 S.W.2d 175 (Tex. 1994): **information is not tangible property**, even when written down. The consistent case line means:

- **No waiver:** misdiagnosis, failure to diagnose, failure to order a test, misreading or failing to act on lab/EKG/imaging *results*, failure to follow a manual or protocol, negligent medical judgment.
- **Potentially waived:** actual misuse of the physical instrumentality itself — the wrong drug administered, defectively operated equipment, contaminated or broken devices, property furnished in a defective condition that causes the injury.

If the theory against the governmental unit is pure medical judgment, the unit will win a plea to the jurisdiction. In that situation the honest advice is usually: build the case against the private defendants and leave the unit out. When a tangible-property theory exists, plead it with specificity in the Factual Background and Count II — name the property, the use or condition, the employee using it, and the causal chain.

**Caps that come with the unit (§ 101.023(a), state government):** $250,000 per person / $500,000 per occurrence for bodily injury or death; $100,000 per occurrence for property damage. These stack with, and are separate from, the ch. 74 noneconomic caps below.

---

## Chapter 74 requirements woven into the petition

### ¶ 1 — Discovery level

HCLCs do not fit Level 2 defaults well: § 74.351(s) stays most discovery until the expert report is served (limited written-discovery carve-outs; § 74.351(u) caps all claimants at **two depositions** pre-report). Standard practice is a Level 3 order (Tex. R. Civ. P. 190.4) sequenced around the report. Pleading Level 3 signals this; Level 2 (Rule 190.3) is acceptable at filing.

### ¶ 2 — Relief statement vs. § 74.053

§ 74.053: "Pleadings in a suit based on a health care liability claim shall not specify an amount of money claimed as damages." The Rule 47(c) bracket statement is still required — it states a range, not an amount, and the dual-citation sentence in the shell makes the reconciliation explicit. If a defendant special-excepts on jurisdiction, § 74.053 then requires informing the court and defendant in writing of the total dollar amount claimed.

### ¶ 3 — Representative-capacity alternate (wrongful death / survival)

> Plaintiff [name] is an individual and a resident of [county] County, Texas, [address]. Plaintiff sues individually, as a statutory wrongful-death beneficiary of [decedent] pursuant to *Tex. Civ. Prac. & Rem. Code* § 71.004, and as [personal representative of the Estate of [decedent] / heir at law, no administration being pending or necessary] pursuant to § 71.021. [ID-number disclosures per § 30.014 as in the base paragraph.]

### ¶¶ 4–6 — Party identification

For the hospital LLC, pull the current registered agent from SOSDirect the week of filing — Burns Health Partners entities change agents. Plead the d/b/a: sue "**[Entity], LLC d/b/a Springfield Health [City]**" so the judgment reaches the operating name. For the governmental unit, § 101.102(b) is a pleading command: "The pleadings of the suit must name as defendant the governmental unit against which liability is to be established" — name the unit itself (e.g., The University of Texas at Tyler), not "UT System" generically and not a d/b/a. Given the Educ. Code § 65.02 / ch. 74 subch. K naming lag after the HSC-Tyler merger, confirm the current official entity name before filing (UT System Office of General Counsel will confirm; so will recent pleadings on file in Springfield County). § 101.102(c): in a suit against the state, serve citation on the Secretary of State.

### ¶ 9 — Venue

§ 101.102(a) makes TTCA venue mandatory in the county where the cause of action or a part of it arose — for Springfield General that is Springfield County; for Shelbyville General, Shelbyville County. When only private defendants are sued, ordinary § 15.002 venue applies (same counties on these facts, via § 15.002(a)(1)).

### ¶ 10 — Notice pleading (mandatory)

§ 74.051(b) requires that pleadings "state that all those notice requirements have been fully complied with" — the shell paragraph does this. Keep the certified-mail green cards and the served authorization form; the judge may require evidence of compliance.

### ¶ 11 — TTCA notice

Six months from the incident, contents per § 101.101(a): the damage or injury, the time and place, and the incident. Actual notice under § 101.101(c) is a fallback, not a plan — it requires the unit's actual subjective awareness of its possible fault, not just knowledge that an injury occurred. Plead the specific facts if relying on it.

### Count I — the ch. 74 negligence count against private defendants

Elements are ordinary negligence with medical standards of care: duty, breach, proximate cause, damages. Practice points:

- **Vicarious liability:** plead respondeat superior for the hospital's employees (nurses, techs). For physicians who are *not* hospital employees (nearly all of them at Springfield Health System — they are either Springfield State University faculty or private-group physicians), direct hospital liability requires ostensible/apparent agency (plead the *Baptist Mem'l Hosp. Sys. v. Sampson*, 969 S.W.2d 945 (Tex. 1998) elements) or an independent theory (negligent credentialing, understaffing, systems failures).
- **Emergency care:** if the claim arises out of emergency medical care in a hospital ER, in an obstetrical unit, or in a surgical suite immediately following ER evaluation/treatment, § 74.153 raises the standard to **willful and wanton negligence** proved by a preponderance. Carve-outs (§ 74.153(b)): post-stabilization nonemergency care; care unrelated to the emergency; and a provider whose negligence *caused* the stable patient to need emergency care. Assess this before drafting — it changes the breach paragraphs and the expert-report theory.
- **Expert qualification preview:** the report and trial experts must satisfy § 74.401 (physicians) / § 74.402 (other providers) — same-field, active-practice, knowledge-of-standards requirements. Line the experts up before filing, not after.

### Damages section

Plead categories, never amounts (§ 74.053). Caps applied at judgment, not pleaded:

- **§ 74.301 noneconomic caps:** $250,000 per claimant against all physicians/non-institution providers combined; $250,000 per claimant per health care institution; $500,000 per claimant aggregate across all institutions. Economic damages are uncapped against private defendants.
- **§ 74.303 wrongful death/survival cap:** $500,000 per claimant (all damages including exemplary) — but that figure is a **1977 baseline indexed to CPI under § 74.303(b)**, so the real number at judgment is several times higher (compute at judgment); necessary medical/custodial expenses are excluded from the cap (§ 74.303(c)).
- **§ 101.023(a)** governs any governmental-unit defendant instead ($250k/$500k, all damages) — the tighter of the two regimes controls recovery against the unit.

### Limitations and repose (calendar these at intake)

§ 74.251(a): two years from (1) the breach, (2) completion of the treatment at issue, or (3) completion of the hospitalization at issue. Minors under 12 have until their 14th birthday; **minors 12 and over get no extension**. § 74.251(b) is a 10-year statute of repose. Proper § 74.051 notice tolls limitations 75 days as to **all parties and potential parties** (§ 74.051(c)) — but tolling attaches to the *notice*, and case law ties full tolling to serving the § 74.052 authorization with it, so treat notice-without-authorization as no tolling. The 75-day tolling does **not** extend the § 74.351 expert-report deadline.

---

## After filing — two clocks start

1. **§ 74.351 expert report:** due 120 days after **each defendant's original answer** (per-defendant clocks), served with each expert's CV. Miss it and dismissal is **with prejudice plus fees** on motion (§ 74.351(b)). One 30-day cure extension exists only for a timely-served-but-deficient report (§ 74.351(c)). A § 74.353 preliminary-determination motion (filed within 30 days of an answer) can move the deadline where HCLC status is disputed.
2. **Discovery stay** (§ 74.351(s), (u)) until the report is served — written discovery per Rule 192.7, depositions on written questions per Rule 200, nonparty discovery per Rule 205, and no more than two oral depositions collectively.

The full pre-suit sequence, with dates, lives in `references/templates/hcl-presuit-checklist.md`.
