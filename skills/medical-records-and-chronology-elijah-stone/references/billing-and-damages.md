# Billed, adjusted, paid — the Texas paid-or-incurred analysis

## Contents

- [1. The three numbers](#1-the-three-numbers)
- [2. The controlling law](#2-the-controlling-law)
- [3. Reasonableness discovery — what the defense will take, and what we take back](#3-reasonableness-discovery--what-the-defense-will-take-and-what-we-take-back)
- [4. Liens, subrogation, and the netting problem](#4-liens-subrogation-and-the-netting-problem)
- [5. Future medical care](#5-future-medical-care)
- [6. The conversion worksheet](#6-the-conversion-worksheet)


The chronologizer's `totalSpecials` is the sum of the `amount` field on every extracted charge line.
For almost every real production that means **billed charges**. Under Texas law that number is not
recoverable and, worse, is not even admissible. Converting it is not bookkeeping; it is the difference
between a damages model that survives a motion in limine and one that does not.

---

## 1. The three numbers

| Number | Where it lives | What it is |
|---|---|---|
| **Billed** | UB-04 / CMS-1500, the "charges" column of the ledger | The provider's list or chargemaster price |
| **Adjusted** | The ledger's contractual-adjustment / write-off / courtesy-adjustment lines; the EOB's "provider responsibility" | The amount the provider has agreed, or is legally required, to forgo |
| **Paid or payable** | The ledger's payment lines plus the balance the provider still has a right to collect | What was actually paid, plus what remains legally owed |

Build the table **per provider, per date of service**, sourced to the payment ledger — not to the
billing statement, which usually shows only charges. The categories that trip people up: patient
copays and deductibles are *paid* (by or on behalf of the claimant, so they count); Medicare and
Medicaid statutory reductions are *adjusted*; a hospital-lien balance is *payable* and stays in;
a charity-care write-down is *adjusted*; a prompt-pay discount is *adjusted*.

---

## 2. The controlling law

**Tex. Civ. Prac. & Rem. Code § 41.0105** (eff. Sept. 1, 2003), in full: "In addition to any other
limitation under law, recovery of medical or health care expenses incurred is limited to the amount
actually paid or incurred by or on behalf of the claimant."

***Haygood v. De Escabedo*, 356 S.W.3d 390 (Tex. 2011)** — citator treatment **Caution**, 134 citing
references — construed it and did four things:

1. § 41.0105 "limits recovery, and consequently the evidence at trial, to expenses that the provider
   has a legal right to be paid," excluding the difference between billed charges and the lower rates
   providers may lawfully collect.
2. The collateral source rule does not permit recovery of medical expenses a provider is not entitled
   to charge; adjustments and write-offs are not a benefit directed to the injured party.
3. **Evidence of charges a provider is not entitled to be paid is irrelevant and inadmissible.** The
   Court rejected the argument that full billed charges could still go to the jury as a gauge of
   injury severity for non-economic damages, holding any relevance substantially outweighed by likely
   confusion.
4. § 18.001 "is purely procedural" and "does not establish that billed charges are reasonable and
   necessary" — it contemplates that the issue can be controverted by an affidavit averring that only
   the amount actually paid was reasonable.

The collateral source rule survives as to **recoverable** expenses: *Haygood* is explicit that the
jury should not be told those expenses will be covered by insurance, nor that a provider adjusted its
charges because of insurance.

**Protagonist Rule.** *Haygood* is a case the **plaintiff lost**. So is ***In re K & L Auto Crushers,
LLC***, 627 S.W.3d 239 (Tex. 2021) (Caution) — mandamus granted to a *defendant* to compel discovery
of the plaintiff's providers' negotiated rates. So is *Guevara*. Master all three; cite none of them
in support of our position. Under the firm's rule (see `style-and-citation`) they enter our briefing
only after the defense puts them in play, and then only to distinguish or confine. Building a damages
section that quotes *Haygood* approvingly teaches the court to cut the number.

---

## 3. Reasonableness discovery — what the defense will take, and what we take back

*K & L Auto Crushers* held that the negotiated rates a provider charges private insurers and
public-entity payors "are relevant and discoverable on the issue of the reasonableness of the 'full'
rates the provider charged to a patient for the same services," following *In re North Cypress Medical
Center Operating Co.*, 559 S.W.3d 128 (Tex. 2018). It further held that a provider's **costs** of
providing the service and device have some bearing on reasonableness, and that a trial court abuses
its discretion by denying such discovery outright without considering a protective order — Texas law
presumes in favor of a protective order to preserve alleged trade secrets rather than blocking
discovery entirely.

The sentence that changes practice: providers who treat under **letters of protection** "have a direct
financial stake in the resolution of [the] claims" and therefore "forfeit a degree of the protection
our rules afford disinterested third parties who are subjected to third-party discovery."

**Consequences for how the file is built, from day one:**

- **Assume every LOP provider's rate structure is discoverable.** Get the provider's ordinary fee
  schedule and evidence of the same CPT code billed to a commercial payor into the file at intake,
  while the relationship is good — not after a subpoena has soured it.
- **Do not let an LOP charge float above the provider's own commercial rate** without a documented
  reason. That gap is the entire defense case on specials.
- **The same doctrine cuts our way.** If the defense attacks a hospital's chargemaster figure, the
  hospital's negotiated rates are discoverable to show the charge was reasonable — and reasonableness
  is our burden, not theirs. Use the rule offensively where the charge is defensible.
- Discovery must still be proportional and tailored to the specific services and time period at issue;
  an untailored request is quashable.

---

## 4. Liens, subrogation, and the netting problem

The number that matters to the client is the net, and the number that matters to the demand is the
recoverable gross. Keep them separate and compute both.

Catalog every claimant against the recovery: hospital liens under the Texas Hospital Lien Act
(Tex. Prop. Code ch. 55 — verify the operative provisions through midpage before citing), health-plan
subrogation and reimbursement claims (ERISA plans behave very differently from insured plans —
identify the plan type early), Medicare conditional payments and the MSP recovery process, Medicaid,
TRICARE/VA, workers' compensation subrogation under **Tex. Lab. Code § 417.001** (see
`texas-workers-compensation`), letters of protection, and med-pay/PIP.

On the comp side specifically, § 417.001(b) subrogates the carrier to the employee's rights and lets
it enforce the third party's liability in the employee's name; the carrier's subrogation interest is
capped at the total benefits paid or assumed, **less the amount by which the court reduces the
judgment for the employer's percentage of responsibility** under Tex. Civ. Prac. & Rem. Code § 33.003;
and if the recovery exceeds that interest, the carrier reimburses itself and pays costs from the
recovery and pays the remainder to the employee. The benefits-paid figure is the comp fee-schedule
amount, not the provider's charge — which is a second reason the billed number never leaves the file.

Three recurring traps:

1. **A hospital lien asserted at chargemaster rates while the plan paid a fraction.** The lien is
   subject to the reasonableness challenge; the paid amount is what § 41.0105 makes recoverable.
   Reducing the lien is a separate negotiation from proving the damage element — do not let the lien
   number leak into the specials figure.
2. **Med-pay and PIP payments are payments made on behalf of the claimant** and belong in the paid
   column, subject to the carrier's own reimbursement rights.
3. **Comp cases.** Tex. Health & Safety Code § 241.154(d)(4) prohibits a hospital from charging for
   records relating to treatment for which workers' compensation benefits are being sought, except as
   Tex. Lab. Code ch. 408 permits — and comp fee-schedule amounts, not charges, are what was paid.

---

## 5. Future medical care

`bills.csv` contains only past charges; the tool does nothing with future care. Future medical is a
separate proof:

- It requires evidence of **reasonable probability** that the care will be needed and evidence of its
  **reasonable cost**, from a qualified source — the treating provider's recommendation in the chart,
  a life-care plan, or a designated expert.
- § 41.0105 speaks to expenses "incurred." How the paid-or-incurred limit interacts with a future award
  is contested and fact-dependent; do not state a rule on it without running midpage `search` →
  `Midpage:analyzeCaseDocument` on current Texas authority for the specific posture.
- In the chronology, every future-care item traces to a named provider, a date, and a page. An
  unsourced future-care line is the first thing a defense economist strikes.

---

## 6. The conversion worksheet

Produce this before any specials figure is spoken, written, or demanded.

| Provider | DOS range | Billed | Adjustments/write-offs | Paid | Balance provider may collect | **Recoverable (paid + collectible balance)** | Source page |
|---|---|--:|--:|--:|--:|--:|---|

Rules for filling it:

1. **Every row traces to the payment ledger**, not the billing statement. If the provider sent only a
   statement, request the ledger; it is a named category in `records-acquisition.md` § 7.
2. **Reconcile to `bills.csv`.** Total the Billed column against `totalSpecials`. A mismatch means the
   extraction dropped or duplicated a line — go find it (`qa-pass.md` § 4).
3. **The Recoverable column is the only number that goes into the demand, the disclosure, the
   § 18.002(b-1) affidavit blanks, and the pleading.** Nothing else leaves the office.
4. **Reconcile the worksheet against every § 18.002(b-1) affidavit.** That form requires the custodian
   to swear to "[t]he total amount paid for the services" and "the amount currently unpaid but which
   __________ has a right to be paid **after any adjustments or credits**." Those two figures must
   match this worksheet exactly. A provider who swears to the chargemaster figure has sworn to an
   amount it has no right to collect and has manufactured the defense cross-examination. See
   `predicate-and-affidavits.md` § 2.
5. **Label the file's working number.** Call it "recoverable medical expenses," never "medical bills"
   or "specials." The vocabulary discipline is what keeps the wrong number out of a demand letter.
