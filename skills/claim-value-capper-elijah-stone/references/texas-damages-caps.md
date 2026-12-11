# Texas and federal damages caps — reference tables

## Contents

- [A. Medical malpractice and other health care liability claims (CPRC ch. 74)](#a-medical-malpractice-and-other-health-care-liability-claims-cprc-ch-74)
- [B. Claims against Texas governmental entities](#b-claims-against-texas-governmental-entities)
- [C. Federal claims](#c-federal-claims)
- [D. Exemplary damages (CPRC ch. 41)](#d-exemplary-damages-cprc-ch-41)
- [E. Charitable organizations (CPRC ch. 84)](#e-charitable-organizations-cprc-ch-84)
- [F. Employment](#f-employment)
- [G. First-party insurance and bad faith](#g-first-party-insurance-and-bad-faith)
- [H. Categories with no statutory cap](#h-categories-with-no-statutory-cap)
- [I. Workers' compensation](#i-workers-compensation)
- [Verification notes and open questions](#verification-notes-and-open-questions)


Supporting reference for the `claim-value-capper` skill. Section letters
match the decision tree in SKILL.md.

**Verify before external use.** Dollar figures other than § 74.303 are fixed
nominal amounts and change only by legislation — confirm the section has not
been amended in the most recent session before relying on one in a filing.
The § 74.303 figure is indexed and must be recomputed every time
(SKILL.md § 3). Run `cite-verify` on anything leaving the firm.

## A. Medical malpractice and other health care liability claims (CPRC ch. 74)

| Cap | Amount | Indexed? | Notes |
|---|---|---|---|
| § 74.301(a) noneconomic — physicians + non-institutional providers | $250,000/claimant | No | Inclusive of all vicarious-liability entities |
| § 74.301(b)–(c) noneconomic — per health care institution | $250,000/claimant | No | |
| § 74.301(c) noneconomic — all institutions aggregate | $500,000/claimant | No | Adding a 3rd+ hospital adds nothing |
| § 74.303(a) **wrongful death / survival — all damages** | **RECOMPUTE — see SKILL.md § 3** (was $2,653,502 at July 2026 CPI-W SA 325.850) | **Yes**, CPI-W SA from Aug. 1977 | Excludes only medical/hospital/custodial care. Includes exemplary damages and PJI. One cap per decedent, across all defendants. |

**Prejudgment interest split:** PJI is *outside* the § 74.301 noneconomic cap (*Chesser*, 356 S.W.3d at 641 — PJI is economic) but *inside* the § 74.303 total cap (*Perea*, 329 S.W.3d at 592). PJI on the excluded medical expenses is fully recoverable and uncapped. *Auld*, 34 S.W.3d at 891.

**Structural points for valuation:**
- **A surviving catastrophically injured plaintiff is worth far more than a dead one.** § 74.303 reaches only "a wrongful death or survival action," and *Lucas* leaves common-law personal injury claims free of any economic-damages cap. A living plaintiff faces only the $250k/$500k noneconomic caps; economic damages are uncapped. Resist framing that converts a survival case out of a living claim.
- **Adding non-institutional corporate defendants** (management companies, staffing entities, physician groups, pharmacies) opens additional § 74.301(a) buckets. That is the only lever that expands the noneconomic ceiling — and it does nothing to § 74.303 in a death case.
- **Document the medical/hospital/custodial bucket exhaustively.** In a lingering-death case it is the only uncapped component and can exceed the capped bucket.
- **Recharacterization does not work.** § 74.001(a)(13) is broad and *Diversicare Gen. Partner, Inc. v. Rubio*, 185 S.W.3d 842, 851 (Tex. 2005), forecloses recasting. The narrow exits are *Ross v. St. Luke's Episcopal Hosp.*, 462 S.W.3d 496 (Tex. 2015) (safety-standard claims need a substantive nexus to health care — the visitor slip-and-fall line) and *Loaisiga v. Cerda*, 379 S.W.3d 248, 256–57 (Tex. 2012) (rebuttable presumption; conduct wholly outside any medical procedure).
- **EMTALA is capped too.** 42 U.S.C. § 1395dd(d)(2)(A) awards "those damages available for personal injury under the law of the State." Its value is as a strict-liability liability theory, not as a cap workaround.

## B. Claims against Texas governmental entities

| Defendant tier | Per person | Per occurrence | Property | Statute |
|---|---|---|---|---|
| State government (incl. state universities, health science centers) | $250,000 | $500,000 | $100,000 | § 101.023(a) |
| Unit of local government (county, ISD, hospital district) | $100,000 | $300,000 | $100,000 | § 101.023(b) |
| Municipality | $250,000 | $500,000 | $100,000 | § 101.023(c) |
| Emergency service organization | $100,000 | $300,000 | $100,000 | § 101.023(d) |
| Individual public servant | $100,000 | — | — | § 108.002 |
| Certified charitable nonprofit hospital (noneconomic only) | $100,000 | $300,000 | — | Health & Safety Code § 311.0456(f) |
| Supported medical/dental school, medical unit | § 101.023(a) levels | | | Health & Safety Code § 312.006 |

None are inflation-adjusted; the § 101.023 figures have been fixed since 1997.

**"Per single occurrence" is usually the binding number.** A school-bus crash injuring six children is capped at $300,000 *total*, not $100,000 each. Identify every claimant at intake and price the pro rata share.

**Before the cap, four thresholds that zero the claim out entirely:**
- § 101.021 — waiver reaches only motor-vehicle operation and condition/use of tangible property.
- § 101.022 — premises claims drop to the **licensee** standard (actual knowledge required, no duty to inspect) unless the claimant paid for use of the premises. Special defects and § 101.060 traffic-control failures are excepted.
- § 101.055(3) — no claim from the failure to provide, or the method of providing, police or fire protection; § 101.055(2) — emergency-response exception, defeasible by proof of non-compliance with applicable emergency law or conscious indifference.
- § 101.057 — **no claim arising out of assault, battery, false imprisonment, or any other intentional tort.** This is why excessive-force and custodial-assault cases must be federal.

**§ 101.106 election of remedies.** Suing the employee bars the unit (b); suing the unit bars the employee (a); suing both lets the unit dismiss the employee on motion (e); and (f) requires dismissal of any scope-of-employment employee unless within **30 days** the plaintiff amends to drop him and name the unit. *Mission Consol. ISD v. Garcia*, 253 S.W.3d 653 (Tex. 2008) (all tort theories are "under" the Act); *Franka*, 332 S.W.3d at 380 (the two conditions "are met in almost every negligence suit against a government employee"). Calendar the 30 days the day any (f) motion is filed.

**§ 108.002 is conditional and has a federal carve-out.** The $100,000 individual cap attaches only if the public servant is actually covered for the first $100,000 by ch. 104 indemnity, ch. 102 indemnity, E&O insurance, or an interlocal agreement — and it does not apply at all "in an action arising under the constitution or laws of the United States." That asymmetry is a standing reason to plead the federal claim against individuals.

**Recreational use (ch. 75).** § 75.002(f) drops a governmental unit's duty to the **trespasser** standard for anyone engaged in recreation on its premises; § 75.002(d) preserves liability for gross negligence, malicious intent, or bad faith; § 75.003(g) makes ch. 75 control over ch. 101. Chapter 75 supplies the *duty standard*; the § 101.023 dollar caps then apply independently. Note § 75.004's $500,000/$1M/$100,000 limit is a **private landowner** provision, not the TTCA schedule. City park, municipal pool, and school athletic-field cases should be screened hard at intake.

## C. Federal claims

| Regime | Limit |
|---|---|
| **FTCA**, 28 U.S.C. § 2674 | No punitive damages, no prejudgment interest. State substantive damages law applies via § 1346(b)(1) — **including Texas ch. 74 caps**. *Ellis ex rel. A.M.G. v. United States*, 673 F.3d 367 (5th Cir. 2012). Ch. 74 periodic-payment scheme (§ 74.503) also applies. *Lee v. United States*, 765 F.3d 521 (5th Cir. 2014). |
| **FTCA sum certain**, 28 U.S.C. § 2675(b) | Suit may not exceed the amount stated on the SF-95 absent newly discovered evidence or intervening facts. **The single most expensive clerical decision in an FTCA case** — the number is fixed before discovery, the life-care plan, and the economist. State it generously. |
| **FTCA attorney fees**, 28 U.S.C. § 2678 | 25% of a judgment or post-suit settlement; **20%** of an administrative settlement under § 2672. Criminal penalty for exceeding it. |
| **FQHC / deemed federal**, 42 U.S.C. § 233 | Converts a private clinic med-mal case into an FTCA case: federal procedure *plus* Texas ch. 74 caps. Strictly worse on both axes. Check HRSA deemed status **for the specific year of the incident** — deeming is annual and does not carry forward. |
| **42 U.S.C. § 1983** | **No damages cap.** State caps do not apply. Punitive damages available against individuals (*Smith v. Wade*, 461 U.S. 30 (1983)) but **not against municipalities** (*City of Newport v. Fact Concerts, Inc.*, 453 U.S. 247, 271 (1981)). § 1988 fees uncapped. Qualified immunity and *Monell* are probability discounts, not ceilings. |
| **PLRA**, 42 U.S.C. § 1997e(e), (d) | Physical-injury requirement for mental/emotional damages, and a fee regime capping fees at ~150% of the judgment with up to 25% of the judgment applied to fees. Both apply only to an action "brought by a prisoner **confined**." An estate's or beneficiaries' wrongful-death suit for a decedent who died in custody should fall outside both — *Kerr v. Puckett*, 138 F.3d 321 (7th Cir. 1998); *Harris v. Garner*, 216 F.3d 970 (11th Cir. 2000) (en banc). **No published Fifth Circuit holding located on the survivor question.** In a custodial-death case death satisfies the physical-injury predicate regardless; plead wrongful death and survival separately and plead the physical injury explicitly. |

**Practical consequence for jail-death files:** the federal § 1983 claim is uncapped and carries § 1988 fees; the parallel state-law claim against the county is barred outright by § 101.057 for anything sounding in assault or intentional tort, and capped at $100,000/$300,000 otherwise. Value those files on the federal side.

## D. Exemplary damages (CPRC ch. 41)

**§ 41.008(b) cap — the greater of:**
1. two times economic damages, **plus** noneconomic damages found by the jury not to exceed $750,000; or
2. $200,000.

Not indexed. Applies **per defendant** (§ 41.006 — no joint and several liability for exemplary damages).

**New and adverse:** *K&K Inez Properties, LLC v. Kolle*, No. 24-0045 (Tex. May 22, 2026) — the 2× multiplier now runs off the percentage of economic damages the jury attributed to *that defendant's* conduct, not the gross award. This is a real haircut in multi-defendant cases.

**The cap is the rule, not the exception, and the plaintiff must plead around it.** *Zorrilla v. Aypco Constr. II, LLC*, 469 S.W.3d 143 (Tex. 2015): the cap applies automatically, is not an affirmative defense, and is never waived by a defendant's failure to plead it. This overruled *Wackenhut Corrections Corp. v. De La Rosa*, 305 S.W.3d 594 (Tex. App.—Corpus Christi 2009, no pet.).

**§ 41.008(c) cap-busters** (conduct described as a felony under these Penal Code sections, committed **knowingly or intentionally** except as noted):

19.02 murder · 19.03 capital murder · 20.04 aggravated kidnapping · 22.02 aggravated assault · 22.011 sexual assault · 22.021 aggravated sexual assault · 22.04 injury to a child, elderly, or disabled individual *(not if the conduct occurred while providing health care as defined by § 74.001)* · 21.02 continuous sexual abuse of young child or disabled individual · ch. 20A trafficking of persons · 32.21 forgery · 32.43 commercial bribery · 32.45 misapplication of fiduciary property · 32.46 fraudulent securing of document execution · 32.47 fraudulent destruction/removal/concealment of writing · ch. 31 theft *(third-degree felony or higher only)* · **49.07 intoxication assault** and **49.08 intoxication manslaughter** *(no knowing/intentional showing required)*.

Two things that are **not** on the list: ordinary manslaughter (§ 19.04) and simple assault (§ 22.01).

**Practical read:** §§ 49.07/49.08 make DWI the single most reliable cap-buster in the personal-injury practice, because the mens rea requirement does not apply. Everywhere else, gross negligence findings do not get you past the cap — you need a criminal-law knowing or intentional state directed at the enumerated conduct.

**Other ch. 41 mechanics worth modeling:** § 41.003 (clear and convincing evidence; jury unanimity on liability *and* amount under (d)–(e)); § 41.004(a) (no exemplary damages without more than nominal actual damages); § 41.004(b) (electing multiplied recovery under another statute forfeits exemplary damages); § 41.007 (**no prejudgment interest on exemplary damages**); § 41.009 (bifurcation on timely motion); § 41.0115 (net-worth discovery requires a prima facie showing).

**§ 41.002(d) — chapter 41 does not apply to:** Bus. & Com. Code § 15.21 (antitrust); DTPA actions except as provided in § 17.50; Human Resources Code ch. 36 (Medicaid Fraud Prevention Act); Insurance Code ch. 21. *(That last is a legacy reference to former art. 21.21, recodified as ch. 541 in 2005 — whether (d)(4) now reaches ch. 541 actions is unresolved.)*

**§ 41.0105 "paid or incurred."** Recovery of medical expenses is limited to the amount actually paid or incurred. *Haygood v. De Escabedo*, 356 S.W.3d 390 (Tex. 2011): write-offs and negotiated adjustments are neither recoverable nor admissible. Three downstream effects: the past-medicals board number shrinks 60–80% for an insured plaintiff; the anchor for noneconomic damages shrinks with it; and **every dollar of write-off costs two dollars of § 41.008(b) exemplary headroom.** The LOP counterweight is *In re K & L Auto Crushers, LLC*, 627 S.W.3d 239 (Tex. 2021) — provider negotiated rates and costs are discoverable on reasonableness, and LOP providers forfeit some third-party protection. SB 30 (89th Leg. 2025), which would have rewritten this area, did not pass.

## E. Charitable organizations (CPRC ch. 84)

| Defendant | Cap | Statute |
|---|---|---|
| Nonhospital charitable organization | $500,000/person, $1,000,000/occurrence BI or death; $100,000/occurrence property | § 84.006 |
| Employee of a charitable organization | same $500k/$1M/$100k | § 84.005 |
| Volunteer | **Immune**, not capped — except for motor-driven equipment, to the extent of ch. 601 required and existing coverage | § 84.004(a), (d) |
| Hospital or hospital system (charity care) | **$500,000 per act or omission** | § 84.0065 |

**Two high-yield plaintiff attacks:**
1. **§ 84.007(g) conditions §§ 84.005 and 84.006 on actual liability insurance in effect** at the $500k/$1M/$100k floors. A charity with no coverage, or coverage below the floor, loses the caps **entirely**. Discovery item #1 is the declarations page.
2. **§ 84.007(a)** — chapter 84 does not apply at all to conduct that is "intentional, wilfully negligent, or done with conscious indifference or reckless disregard for the safety of others." That maps closely onto § 41.001(11) gross negligence. Plead it.

**The hospital cap (§ 84.0065) has four conditions**, all required: (1) hospital or hospital system defendant; (2) the care was charity care, "not administered for or in expectation of compensation"; (3) the patient or responsible person **signed a written acknowledgment** of both the charity-care character and the damages limitation (excused only where the patient was incapacitated, or a minor/incompetent whose responsible person was not reasonably available); and (4) § 84.007(a) conduct is absent. If the file shows billing, an insurance submission, or a hospital lien, condition (2) fails. There is **no charity-care percentage requirement** anywhere in § 84.0065.

*Note:* § 84.007(e)'s hospital exclusion and § 84.007(g)'s insurance condition both name only §§ 84.005 and 84.006 — neither names § 84.0065. Whether the hospital cap is itself insurance-conditioned is an open textual question with no case resolving it.

## F. Employment

| Employer size | Tex. Lab. Code § 21.2585(d) | 42 U.S.C. § 1981a(b)(3) |
|---|---|---|
| 15–100 employees | $50,000 | $50,000 |
| 101–200 | $100,000 | $100,000 |
| 201–500 | $200,000 | $200,000 |
| 501+ | $300,000 | $300,000 |

Per complainant. Neither is indexed (federal tiers unchanged since 1991; Texas since 1999). The cap covers only future pecuniary losses, emotional pain, mental anguish, other nonpecuniary losses, **and punitive damages**, summed.

**Outside the cap:** back pay, interest on back pay, front pay under § 21.258(b), and attorney's fees. In a long-tenured, high-earner termination the uncapped component usually dwarfs the capped one — build the model that way.

**Not capped by § 1981a:** 42 U.S.C. § 1981 race claims. ADEA provides no compensatory or punitive damages at all (liquidated damages for willful violations instead); FLSA provides liquidated damages equal to unpaid wages.

*Both statutes contain a literal drafting gap at exactly 101, 201, and 501 employees ("more than 100 and fewer than 201").*

## G. First-party insurance and bad faith

| Provision | Effect |
|---|---|
| Ins. Code § 541.152(b) | Trebling of actual damages on a **knowing** finding — permissive ("may"), not automatic; unavailable against TWIA |
| CPRC § 41.004(b) | Electing ch. 541 multiplied damages **forfeits** exemplary damages — an election made at judgment, not at pleading |
| Ins. Code § 542.060(a) | 18% per year prompt-pay penalty — **for non-542A claims only** |
| Ins. Code § 542.060(c) | For **ch. 542A** claims (property damage from forces of nature, § 542A.001(2)(C)): 18% is replaced by **simple interest at 5% + the Finance Code § 304.003 rate, fixed on the date of judgment** |
| Ins. Code § 542A.007 | Attorney's fee formula — functions as a hard cap |

**§ 542A.007 is the provision that actually prices a first-party property case.** The fee award is the *lesser* of the fee proved, the fee available under other law, or the fee multiplied by the ratio of judgment to presuit demand:

- ratio ≥ 0.8 → full reasonable and necessary fee (§ 542A.007(b))
- ratio 0.2–0.8 → fee multiplied by the ratio (§ 542A.007(a)(3))
- ratio < 0.2 → **no fee award at all** (§ 542A.007(c))
- no § 542A.003(b)(2) presuit notice at least 61 days before suit, pled and proved → no fees incurred after that pleading (§ 542A.007(d))

The denominator is **your own presuit demand number**, fixed before discovery. Demand $500,000 and recover $90,000 and you recover zero fees on a case you won. The operating rule: the § 542A.003(b)(2) number must be a defensible, estimator-supported figure, not an opening position.

**The appraisal trap.** *Rodriguez v. Safeco Ins. Co. of Indiana*, 684 S.W.3d 789 (Tex. 2024): an insurer that invokes appraisal and pays the appraised amount plus statutory interest **extinguishes the fee claim entirely** — the numerator of the § 542A.007(a)(3) fraction never exists, so the value is zero and § 542A.007(c) bars any award. A carrier can do this at essentially any point in the case. Applied uniformly since: *Homeowners of Am. Ins. Co. v. Menchaca*, No. 01-23-00633-CV (Tex. App.—Houston [1st Dist.] July 31, 2025) ("in this case and others like it, there will never be a non-zero amount of permissible attorney's fees under the formula").

## H. Categories with no statutory cap

| Practice area | No cap, but the real constraints |
|---|---|
| **Auto / trucking** | Policy limits and UM/UIM limits; § 41.0105 paid-or-incurred; § 33.001 proportionate responsibility; § 18.091 (future damages must be presented in present value) |
| **Premises (private)** | Invitee/licensee status; § 33.001; ch. 75 if recreational |
| **Products** | CPRC ch. 82 (§ 82.003 innocent-seller protection; § 82.007 pharmaceutical rebuttable presumption) |
| **Dram shop** | Alco. Bev. Code ch. 2 has **no cap**. § 2.02(b) requires "obviously intoxicated to the extent that he presented a clear danger"; § 2.03(c) is the **exclusive** cause of action for provision to anyone 18 or older — no negligent hiring/training/premises theory survives. § 106.14 safe harbor requires **all three** of: employer requires commission-approved seller training, the employee **actually attended**, and no direct or indirect employer encouragement to violate. Discovery targets: TABC certification for the specific server on shift, training rosters, refusal logs, sales-incentive plans, prior TABC violations. |
| **Consortium, bystander, mental anguish** | No statutory cap. The limits are doctrinal: *Boyles v. Kerr*, 855 S.W.2d 593 (Tex. 1993) (no independent NIED claim — mental anguish must be tethered to breach of an independent duty); *Parkway Co. v. Woodruff*, 901 S.W.2d 434 (Tex. 1995) (evidence of nature, duration, severity, and of the amount); *United Servs. Auto. Ass'n v. Keith*, 970 S.W.2d 540 (Tex. 1998) (bystander requires contemporaneous sensory observance — arriving during rescue is not enough) |

## I. Workers' compensation

| Posture | Limit |
|---|---|
| **Subscriber, work death by gross negligence** | Exemplary damages only (Lab. Code § 408.001(b); Tex. Const. art. XVI, § 26), recoverable **only by the surviving spouse and heirs of the body** — parents of an adult decedent are outside the class. The CPRC § 41.008 cap **does apply**; the constitutional provision does not override it. *Goodyear Tire & Rubber Co. v. Rogers*, 538 S.W.3d 637 (Tex. App.—Dallas 2017). Note § 41.002(d) does **not** exclude workers'-comp actions. |
| **Non-subscriber** | Lab. Code § 406.033 — no cap, and the employer loses contributory negligence, assumption of the risk, and fellow-servant defenses |

Also: § 74.001(a)(13) expressly excludes § 406.033(a) and § 408.001(b) claims against an employer from the definition of a health care liability claim — so a non-subscriber suit against a hospital employer is **not** subject to ch. 74 caps.

---


---

## Verification notes and open questions

- **CPI inputs** were taken from the statutorily named series (CPI-W, seasonally adjusted, U.S. City Average, All Items — BLS CWSR0000SA0) at 61.400 (Aug. 1977) and 325.850 (July 2026), cross-checked against the BLS CPI news release for July 2026, which reports CPI-W at 327.104 **not seasonally adjusted**. The statute names the seasonally adjusted series, so 325.850 is the correct input; the unadjusted figure would yield $2,663,713. Seasonally adjusted values are revised annually, so a defendant may argue a different vintage — state your index month and value on the face of the judgment.
- **No independent citator run was performed** on the authorities below. The firm's CiteLaw account hit its 75-call monthly research limit during preparation. *Perea* and *Villarreal* carry Caution/Neutral treatment flags in Midpage; both show "pet. denied" and no reversal was found, but a Shepard's/KeyCite pass is advisable before any of this goes into a filing.
- **Open questions flagged above, not resolved:** whether court costs fall outside the § 74.303 cap; whether CPRC § 41.002(d)(4) now reaches Insurance Code ch. 541 actions; whether the § 84.0065 hospital cap is insurance-conditioned; whether PLRA § 1997e(e)/(d) reaches a deceased detainee's survivors in the Fifth Circuit; and whether *Virlar v. Puente*, 664 S.W.3d 53 (Tex. 2023), leaves any as-applied open-courts theory available against ch. 74 damages provisions.
- **Not independently verified:** *Univ. of Tex. Med. Branch v. York*, 871 S.W.2d 175 (Tex. 1994) (cited through quoting opinions); the current Finance Code § 304.003 postjudgment rate; and the case law on § 74.303 as applied specifically to lost earning capacity and loss of household services, where the statutory text rather than a square holding is the support.
