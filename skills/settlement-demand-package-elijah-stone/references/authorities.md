# Verified authorities

## Contents

- [Cases](#cases)
- [Statutes](#statutes)
- [Named but NOT verified in this skill](#named-but-not-verified-in-this-skill)


Every entry below was verified through midpage — statutes with `Midpage:analyzeLaw`, cases with
`Midpage:analyzeCaseDocument` — on **2026-07-25**. Propositions and quotations are taken from the tool output,
not from memory.

**How to use this file.** Read it before running fresh research; it is the cache. Re-verify an entry
when (a) it is about to be quoted in a document that will be served or filed, (b) roughly six months
have passed since the date above, or (c) the Legislature has acted in the subject area. Record the
new verification date here rather than starting a parallel list.

**On treatment.** Nearly every foundational Texas insurance case in this area carries **Caution**.
That reflects three decades of courts distinguishing and confining these opinions on their facts,
not that they are bad law. Caution means *read the treatment before relying*, and it means the
proposition-level check — `Midpage:analyzeCaseDocument`'s `supportedPropositions` and `doesNotAddress` — is doing the real work.

---

## Cases

### *G.A. Stowers Furniture Co. v. American Indemnity Co.*, 15 S.W.2d 544 (Tex. Comm'n App. 1929, holding approved)

- midpage: https://app.midpage.ai/document/g-a-stowers-furniture-co-3923453
- Treatment: **Caution** · cited by 404
- Greenbook form: the subsequent-history parenthetical **"holding approved"** is part of the
  citation and is routinely dropped. Do not drop it. midpage's metadata line renders the court as
  "(Tex. 1929)"; the correct form is *Tex. Comm'n App. 1929, holding approved*.
- Core holding (verified): where the policy gives the insurer complete and exclusive control of the
  suit, the insurer assumes the responsibility to act as the exclusive and absolute agent of the
  assured and "ought to be held to that degree of care and diligence which an ordinarily prudent
  person would exercise in the management of his own business," judged "from the standpoint of the
  assured." 15 S.W.2d at 547.
- Supporting analysis (verified): an agent in that position "is bound to give the rights of his
  principal at least as great consideration as he does his own." Also: the insurer's internal rule
  never to settle for more than half the policy limit was admissible on negligence.
- Does **not** address: the content requirements of a demand letter, whether the duty exists absent
  a formal demand, or refusals of above-limits demands. Those come from *Garcia* and after.

### *American Physicians Insurance Exchange v. Garcia*, 876 S.W.2d 842 (Tex. 1994)

- midpage: https://app.midpage.ai/document/american-physicians-insurance-exchange-v-2455788
- Treatment: **Caution** · cited by 287
- **The three elements** (core holding, at 849): "The Stowers duty is not activated by a settlement
  demand unless three prerequisites are met: (1) the claim against the insured is within the scope of
  coverage, (2) the demand is within the policy limits, and (3) the terms of the demand are such that
  an ordinarily prudent insurer would accept it, considering the likelihood and degree of the
  insured's potential exposure to an excess judgment." Same passage: "A demand above policy limits,
  even though reasonable, does not trigger the Stowers duty to settle."
- **The release requirement** (core holding, at 848–49): "Generally, a Stowers settlement demand must
  propose to release the insured fully in exchange for a stated sum of money, but may substitute
  'the policy limits' for a sum certain."
- **No affirmative duty to make or solicit offers** (supporting analysis): the *Stowers* remedy "is
  inappropriate absent proof that the insurer was presented with a reasonable opportunity to prevent
  the excess judgment by settling within the applicable policy limits."
- **No stacking** (core holding): consecutive policies covering distinct policy periods cannot be
  stacked to multiply coverage for a single claim involving indivisible injury; where one occurrence
  triggers several policies, the indemnity limit is the highest limit applicable at a single point
  in time.
- Does **not** address: whether the duty is triggered when the insured offers to fund the excess; how
  the duty operates when a settlement requires funding from multiple insurers and no single insurer
  can fund within its own limits.
- Watch `opinionSection`: an `Midpage:analyzeCaseDocument` pass returns a **Hightower dissent** proposition on
  covenants not to execute alongside the majority's holdings. Do not cite it as a holding.

### *State Farm Lloyds Insurance Co. v. Maldonado*, 963 S.W.2d 38 (Tex. 1998)

- midpage: https://app.midpage.ai/document/state-farm-lloyds-insurance-co-1494727
- Treatment: **Caution** · cited by 62
- Core holding (verified): a $1.3 million demand against a $300,000 policy "was not an unconditional
  offer to settle within policy limits and therefore did not trigger the Stowers doctrine."
- Secondary (verified): the Court declined to decide whether the duty is triggered when the insured
  unconditionally offers to fund the excess, because there was no evidence the carrier knew of such
  an offer "at a point when it had a reasonable amount of time to respond." That phrase is the source
  of the acceptance-window analysis in `stowers-demand.md`.
- Also holds (unrelated to demand drafting but useful): a judgment entered without a genuine contest
  of issues is not a judgment after "actual trial" within the meaning of that policy condition.

### *Texas Farmers Insurance Co. v. Soriano*, 881 S.W.2d 312 (Tex. 1994)

- midpage: https://app.midpage.ai/document/texas-farmers-insurance-co-v-1660634
- Treatment: **Caution** · cited by 101
- Core holding (verified): "when faced with a settlement demand arising out of multiple claims and
  inadequate proceeds, an insurer may enter into a reasonable settlement with one of the several
  claimants even though such settlement exhausts or diminishes the proceeds available to satisfy
  other claims."
- Core holding (verified): to show that settlement was unreasonable, the insured "must show that a
  reasonably prudent insurer would not have settled the [particular] claim when considering solely
  the merits of the [particular] claim and the potential liability of its insured on the claim." The
  comparative seriousness of the other claims is not evidence of unreasonableness.
- Supporting analysis (verified): after a partial exhaustion, the carrier is not liable for failing
  to settle the remaining claims unless it negligently rejected a demand **within the remaining
  limits** or the first settlement was itself unreasonable.
- Secondary (verified): the Court "never recognized a cause of action for breach of the duty of good
  faith and fair dealing where the insurer fails to settle third-party claims against its insured" —
  the *Arnold* / *Aranda* / *Lyons* line is first-party.
- Does **not** address: any duty to interplead.

### *In re Farmers Texas County Mutual Insurance Co.*, 621 S.W.3d 261 (Tex. 2021)

- midpage: https://app.midpage.ai/document/in-re-farmers-texas-county-4680795
- Treatment: **Caution** · cited by 159
- Core holding (verified): "We have consistently recognized the requirement that an insured be liable
  in excess of policy limits — whether as a result of judgment or settlement — in order to bring a
  Stowers claim. … We decline to extend Stowers to cases in which there is no liability in excess of
  policy limits."
- Core holding (verified): restates the three elements, citing *Garcia*, 876 S.W.2d at 849, and
  *Phillips v. Bramlett*, 288 S.W.3d 876, 879 (Tex. 2009).
- Core holding (verified): an insured can become "legally responsible" for damages — triggering the
  duty to indemnify — through a settlement as well as a judgment.
- Supporting analysis (verified): a within-limits mishandling claim sounds in **contract**, not in
  *Stowers*; tort principles are unnecessary to give the insured a remedy for damages within limits.
- Does **not** address: application of *Stowers* to UM/UIM or first-party claims; severance of
  extra-contractual claims from a UIM contract claim.

### *Brainard v. Trinity Universal Insurance Co.*, 216 S.W.3d 809 (Tex. 2006)

- midpage: https://app.midpage.ai/document/lilith-brainard-v-trinity-universal-3008463
- Treatment: **Caution** · cited by 55
- Core holding (verified): "the UIM insurer is under no contractual duty to pay benefits until the
  insured obtains a judgment establishing the liability and underinsured status of the other
  motorist."
- Supporting analysis (verified): "Neither requesting UIM benefits nor filing suit against the
  insurer triggers a contractual duty to pay." Neither a settlement with nor an admission of
  liability by the tortfeasor establishes UIM coverage.
- Core holding (verified): under Tex. Civ. Prac. & Rem. Code ch. 38, "a claim for UIM benefits is not
  presented until the trial court signs a judgment establishing the negligence and underinsured
  status of the other motorist."
- Core holding (verified): "UIM insurance covers prejudgment interest that the underinsured motorist
  would owe the insured."
- Does **not** address: whether a demand letter satisfies presentment for extra-contractual claims.

### *Haygood v. De Escabedo*, 356 S.W.3d 390 (Tex. 2011)

- midpage: https://app.midpage.ai/document/aaron-glenn-haygood-v-margarita-2829381
- Treatment: **Caution** · cited by 134
- Core holding (verified): "section 41.0105 limits a claimant's recovery of medical expenses to those
  which have been or must be paid by or for the claimant."
- Core holding (verified): "[s]ince a claimant is not entitled to recover medical charges that a
  provider is not entitled to be paid, evidence of such charges is irrelevant to the issue of
  damages" — and any residual relevance is substantially outweighed by likely confusion.
- Secondary (verified): § 18.001 "is purely procedural, providing for the use of affidavits to
  streamline proof of the reasonableness and necessity of medical expenses. The statute does not
  establish that billed charges are reasonable and necessary."
- Does **not** address: future medical expenses; balance billing where the insurer disputes the
  charge or the provider is out of network.
- Watch `opinionSection`: a Lehrmann dissent proposition is returned alongside the majority's.

### *Great American Insurance Co. v. Hamel*, 525 S.W.3d 655 (Tex. 2017)

- midpage: https://app.midpage.ai/document/great-american-insurance-company-and-4221351
- Treatment: **Caution** · cited by 26
- Supporting analysis (verified), restating *State Farm Fire & Casualty Co. v. Gandy*, 925 S.W.2d 696
  (Tex. 1996): a defendant's assignment of his claims against his insurer to a plaintiff is invalid
  if (1) it is made before adjudication of the plaintiff's claim in a fully adversarial trial, (2) the
  insurer tendered a defense, and (3) either the insurer accepted coverage or made a good-faith effort
  to adjudicate coverage first.
- Core holding (verified): "In no event … is a judgment for plaintiff against defendant, rendered
  without a fully adversarial trial, binding on defendant's insurer or admissible as evidence of
  damages in an action against defendant's insurer by plaintiff as defendant's assignee."
- Core holding (verified): "proceedings lose their adversarial nature when, by agreement, one party
  has no stake in the outcome and thus no meaningful incentive to defend itself." A formal written
  pretrial agreement eliminating the insured's financial risk creates a **strong rebuttable
  presumption** that the judgment was not adversarial; its absence creates the opposite presumption.
- Supporting analysis (verified): where the insurer wrongfully refused to defend, the parties may
  relitigate the underlying liability and damages in the coverage suit rather than the insurer
  taking judgment.
- **Note on *Gandy* itself:** midpage reports *Gandy*, 925 S.W.2d 696, with **Negative** treatment
  and 307 citing references. Cite *Hamel* for the modern statement and, if *Gandy* must be cited
  directly, run `Midpage:analyzeCaseDocument` on it and read the negative treatment first.

---

## Statutes

| Citation | Verified content | midpage |
|---|---|---|
| Tex. Ins. Code § 542A.003 | Notice not later than the **61st day before** filing, to each person from whom damages are sought, as a prerequisite to filing. (b) contents: acts/omissions; the **specific amount alleged to be owed** for damage to or loss of covered property; attorney's fees incurred as of the notice date, computed from hours actually worked "as reflected in contemporaneously kept time records" times a customary rate. (c) attorney must give the claimant a copy and say so in the notice. (d) excused only for limitations impracticability or counterclaim. (e) court **shall dismiss without prejudice** an action relating to the claim commenced before the 61st day by a notice recipient against the claimant. (f) does not relieve other notice obligations; may be combined. (g) notice is admissible. (h) giving notice does not limit the evidence of fees, damage, or loss offerable at trial. | https://app.midpage.ai/laws/tx-codes/in/t5/stC/c542A/s542A_003 |
| Tex. Ins. Code § 542A.006 | (a) insurer party may elect by **written notice to the claimant** to accept the agent's liability. (b) pre-suit election → no cause of action against the agent; court **shall dismiss with prejudice**. (c) post-filing election → **dismiss with prejudice**. (d) after election, if served with a notice of intent to depose the agent and the insurer fails to make the agent available at a reasonable time and place, **§§ 542A.007(a), (b), and (c) do not apply**, absent one of three court findings. (e) an election **conditioned** so the insurer avoids liability for claim-related damage caused by the agent is **ineffective** to obtain dismissal. (f) irrevocable and not nullifiable. (g) agent's acts still triable; judgment against the insurer must include the agent's liability; prevails over Ch. 33. (h) no election if the insurer is in receivership when the action commences. | https://app.midpage.ai/laws/tx-codes/in/t5/stC/c542A/s542A_006 |
| Tex. Ins. Code § 542A.007 | (a) fees are the **lesser of** (1) reasonable and necessary fees found by the trier of fact, (2) fees available under other law, or (3) the ratio product — judgment amount for the policy claim for damage to or loss of covered property **divided by** the amount alleged to be owed in a notice under the chapter, multiplied by total reasonable and necessary fees. (b) ratio **≥ 0.8** → court **shall** award full fees, subject to (d). (c) ratio **< 0.2** → court **may not** award fees. (d) if a defendant pleads and proves it was entitled to but not given a § 542A.003(b)(2) notice at least 61 days before filing, **no fees incurred after that pleading is filed**; the pleading is due not later than the 30th day after the original answer. | https://app.midpage.ai/laws/tx-codes/in/t5/stC/c542A/s542A_007 |
| Tex. Ins. Code § 541.154 | (a) written notice not later than the **61st day before** filing an action under subchapter D. (b) must advise of the **specific complaint** and the **amount of actual damages and expenses, including attorney's fees reasonably incurred**. (c) excused for limitations impracticability or counterclaim. The section itself does not supply an abatement mechanism. | https://app.midpage.ai/laws/tx-codes/in/t5/stC/c541/scD/s541_154 |
| Tex. Ins. Code § 542.101 | The only claim-information right in ch. 542 subch. C runs **to the named insured**, not to a third-party claimant, and only as to the **disposition** of a claim (claimant names, amount paid, settlement, judgment, how it will be paid). The request must be made not later than **six months after the date of disposition**. "Liability insurance" here means general, professional, commercial auto, and the liability portion of commercial multiperil. **This is not a pre-suit policy-limits disclosure statute.** | https://app.midpage.ai/laws/tx-codes/in/t5/stC/c542/scC/s542_101 |
| Tex. Bus. & Com. Code § 17.505 | (a) DTPA damages suit requires written notice **at least 60 days before** filing, advising in reasonable detail of the specific complaint and the amount of economic damages, mental-anguish damages, and expenses including attorney's fees. During the 60 days the defendant may request inspection of the goods. (b) excused for limitations impracticability or counterclaim. (c) plea in abatement due not later than the 30th day after the original answer; (d) **automatic abatement on the 11th day** if the plea is verified and not controverted by affidavit before that day; (e) abatement continues until the 60th day after compliant notice is served. | https://app.midpage.ai/laws/tx-codes/bc/t2/c17/scE/s17_505 |
| Tex. Civ. Prac. & Rem. Code § 41.0105 | "In addition to any other limitation under law, recovery of medical or health care expenses incurred is limited to the amount actually paid or incurred by or on behalf of the claimant." | https://app.midpage.ai/laws/tx-codes/cp/t2/stC/c41/s41_0105 |
| Tex. Civ. Prac. & Rem. Code § 18.001 | (b) an uncontroverted affidavit that the amount charged was reasonable and the service necessary is sufficient evidence to support those findings, **but is not evidence of causation**. (d) affidavit served by the earlier of **90 days after the defendant's answer**, the court-ordered expert-designation date, or the TRCP designation date; (d-1) for providers first rendering services after the answer, by the earlier of the two designation dates; (d-2) notice of service filed with the clerk; the affidavit itself need not be filed before trial. (e) counteraffidavit served by the earlier of **120 days after the answer** or the designation dates; (e-1) if the affidavit came under (d-1), by the later of 30 days after service or the designation dates. (f) the counteraffidavit must give reasonable notice of the basis for controverting, be sworn, and be **made by a person qualified by knowledge, skill, experience, training, education, or other expertise** to testify in contravention. | https://app.midpage.ai/laws/tx-codes/cp/t2/stB/c18/scA/s18_001 |
| Tex. Civ. Prac. & Rem. Code § 71.004 | (a) a wrongful-death action is for the **exclusive benefit of the surviving spouse, children, and parents** of the deceased. (b) one or more may bring it for the benefit of all. (c) if none has begun the action within **three calendar months** after death, the executor or administrator **shall** bring it unless all of them request otherwise. | https://app.midpage.ai/laws/tx-codes/cp/t4/c71/scA/s71_004 |
| Tex. Civ. Prac. & Rem. Code § 71.021 | (a) a personal-injury cause of action does not abate on the death of the injured person or of the person liable. (b) it **survives to and in favor of the heirs, legal representatives, and estate** of the injured person, and against the liable person and that person's legal representatives. (c) suit may be instituted and prosecuted as if the liable person were alive. | https://app.midpage.ai/laws/tx-codes/cp/t4/c71/scB/s71_021 |
| Tex. Fin. Code § 304.105 | (a) if judgment is **equal to or less than** the amount of a **defendant's** settlement offer, prejudgment interest does not accrue on the judgment during the period the offer may be accepted. (b) if judgment exceeds the offer, interest does not accrue **on the amount of the offer** during that period. Note the asymmetry: the statute operates on the *defendant's* offer, not the claimant's demand. | https://app.midpage.ai/laws/tx-codes/fi/t4/stA/c304/scB/s304_105 |

---

## Named but NOT verified in this skill

Do not state what these say without running the protocol first. They are listed because they are the
correct starting points, not because their content is settled here.

- *State Farm Fire & Casualty Co. v. Gandy*, 925 S.W.2d 696 (Tex. 1996) — **Negative** treatment on
  midpage. Use *Hamel* above unless *Gandy* itself is needed.
- *Phillips v. Bramlett*, 288 S.W.3d 876 (Tex. 2009) — cited inside *In re Farmers* for the elements;
  not independently analyzed.
- Tex. Civ. Prac. & Rem. Code ch. 33 generally, and § 33.012 settlement credits specifically.
- Tex. Prop. Code ch. 55 (hospital liens), Tex. Lab. Code § 417 (comp subrogation), 42 U.S.C. § 1395y
  and 42 C.F.R. pt. 411 (Medicare secondary payer), 29 U.S.C. § 1132 (ERISA).
- Tex. Disciplinary R. Prof'l Conduct 1.06, 1.08(f) — court-promulgated rules; midpage will not have
  them as a searchable rulebook. Confirm from the State Bar's published text.
- Tex. R. Civ. P. 11, 192.3(f), 202 and Tex. R. Evid. 902(10) — rules; take the text from
  `texas-civil-litigation`.
