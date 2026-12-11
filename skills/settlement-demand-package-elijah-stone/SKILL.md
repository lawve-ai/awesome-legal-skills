---
name: "settlement-demand-package"
description: "Drafts Texas pre-suit demands and the evidence package behind them: Stowers policy-limits demands on third-party injury and death claims, and Insurance Code Chapter 542A notices that double as first-party demands, with deadlines, releases, lien disclosure and proof of delivery. Use when a demand, pre-suit notice or settlement package is drafted, priced, sent, or attacked as defective. Does not plead the lawsuit; use texas-civil-litigation for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Settlement Demand Package

The single most valuable document the firm writes, and the one where a drafting-level mistake has a
five- or six-figure consequence. A demand that misses one *Stowers* element creates **no** excess
exposure, so the carrier can refuse it for free. A Chapter 542A notice with an inflated number sets
the denominator that can zero out the fee award for the rest of the case.

Two tracks, one spine. Pick the track first; never blend them.

## Requirements

- No connector or runtime: the references and letter templates are bundled.
- A research connector or the cite-verify skill to verify authorities before sending.

## Sourcing the law (mandatory)

midpage is the preferred source of law. This skill bundles no rule text; everything codified
(Tex. Ins. Code, Tex. Civ. Prac. & Rem. Code, Tex. Fin. Code, Tex. Bus. & Com. Code) and **all case
law** come from midpage: `Midpage:searchLaws` → `Midpage:analyzeLaw` for statutes, `search` → `Midpage:analyzeCaseDocument` for cases. `Midpage:analyzeLaw` is required before citing any statute; `Midpage:analyzeCaseDocument` is
required before citing any case; citator `treatment` is read before relying on either. Procedural
and evidentiary rules (TRCP, TRE, FRCP, FRE) are **not** statutes — take those from
`texas-civil-litigation` and `texas-federal-civil-litigation`, never from `Midpage:searchLaws`.

Read `references/legal-research-protocol.md` before the first citation in a session.
`references/authorities.md` holds this skill's already-verified authorities with midpage deeplinks,
verified propositions, and citator treatment — read it first and re-verify only what is stale or is
about to be quoted in something served.

## Step 0 — pick the track

| Who is our client, and whose policy pays? | Track |
|---|---|
| Client is the **injured third party**; the money comes from the **tortfeasor's liability policy** | **A — Stowers** |
| Client is the **insured**, claiming under their **own first-party property policy** | **B — 542A / 541 / DTPA** |
| Client is the **insured**, claiming **UM/UIM benefits** under their own auto policy | **Neither** — see `references/stowers-demand.md` § 7 |
| Client is the **insured**, and the claim is a **workers' compensation** claim | Neither — `texas-workers-compensation` |

Track A instruments create tort exposure on the carrier. Track B instruments are statutory
prerequisites to suit whose contents control a fee award. A letter drafted for one track and sent on
the other accomplishes nothing and can affirmatively cost money.

## Track A — the Stowers policy-limits demand

The duty is not activated unless three prerequisites are met: **(1)** the claim against the insured
is within the scope of coverage; **(2)** the demand is within the policy limits; and **(3)** the
terms of the demand are such that an ordinarily prudent insurer would accept it, considering the
likelihood and degree of the insured's potential exposure to an excess judgment. *American
Physicians Ins. Exch. v. Garcia*, 876 S.W.2d 842, 849 (Tex. 1994).

**"Liability reasonably clear" is not a Texas *Stowers* element.** That phrase is the Insurance Code
standard and belongs on Track B. On Track A it is *evidence* bearing on element (3), not a fourth
box. Drafting to the wrong formulation is the most common way an otherwise good demand goes out
missing what actually matters.

Four more requirements sit on top of the three elements, each of which independently kills the
demand if omitted:

1. **Unconditional full release of the insured.** The demand must propose to release the insured
   fully in exchange for a stated sum, and it may substitute "the policy limits" for a sum certain.
   *Garcia*, 876 S.W.2d at 848–49. The offer must be **unconditional**. *State Farm Lloyds Ins. Co.
   v. Maldonado*, 963 S.W.2d 38, 41 (Tex. 1998). No lien carve-out, no reservation, no
   indemnity-back demand, no confidentiality condition, no requirement that the carrier produce
   documents or an affidavit as a condition of settlement.
2. **A demand at or under limits.** A demand above limits, however reasonable, triggers nothing.
   *Garcia*, 876 S.W.2d at 849.
3. **A reasonable acceptance window.** No statute sets one. The window must give the carrier a
   genuine opportunity to prevent the excess judgment.
4. **Every insured the carrier insures on that policy is released** — and no one else.

Run `references/stowers-demand.md` for the full construction, the release-language menu, the
acceptance-window analysis, the proof-of-limits problem (Texas gives a third-party claimant **no**
statutory pre-suit right to policy-limits disclosure), the multi-claimant/inadequate-limits rules
under *Texas Farmers Ins. Co. v. Soriano*, 881 S.W.2d 312 (Tex. 1994), and the excess-judgment
requirement and assignment doctrine that determine whether the exposure ever becomes collectible.
Draft from `references/templates/stowers-demand-letter.md`.

## Track B — the Chapter 542A pre-suit notice as the demand

Confirm Chapter 542A applies before drafting. The applicability test lives in the
`texas-insurance-coverage-and-bad-faith` skill (its Chapter 542A reference); do not guess it. If
542A does not apply, the notice is a § 541.154 notice, a Tex. Bus. & Com. Code § 17.505 DTPA
notice, or both.

The notice is due **not later than the 61st day before** the action is filed and is a prerequisite
to filing. It must state (1) the acts or omissions giving rise to the claim, (2) the **specific
amount alleged to be owed** by the insurer for damage to or loss of covered property, and (3) the
attorney's fees incurred as of the date of the notice, computed from hours actually worked as
reflected in **contemporaneously kept time records** times a customary rate. An attorney who sends
it must give the client a copy and say so in the notice. Tex. Ins. Code § 542A.003.

**The number in (2) is the denominator of the fee award, not a negotiating position.** Under
§ 542A.007 the fee award is capped by the judgment-to-notice ratio: at 0.8 or above the court shall
award full fees; below 0.2 the court may not award fees at all. Model the ratio at three outcomes
before sending. Build the number from the segregated covered scope, priced, less prior payments and
the deductible — and keep the worksheet.

`references/chapter-542a-notice.md` carries the drafting mechanics, the § 542A.007(d) no-notice
sanction, the combined 542A/541/DTPA notice, the § 542A.003(e) counter-punch when the carrier races
to the courthouse, and what the carrier's § 542A.006 election does to the adjuster, the forum, and —
through § 542A.006(d) — to the entire fee-limiting apparatus. Draft from
`references/templates/chapter-542a-presuit-notice.md`.

## The shared spine

Both tracks are built the same way below the legal theory.

**Liability.** Short, factual, and sourced to an exhibit on every assertion. State the duty, the
breach, and the causal chain in the carrier's own vocabulary. Anticipate comparative
responsibility and answer it here rather than leaving it for the adjuster's file note.

**Damages proof.** Specials come from the medical chronology, not from a stack of bills. Past
medical recovery is limited to amounts **actually paid or incurred**. Tex. Civ. Prac. & Rem. Code
§ 41.0105; *Haygood v. De Escabedo*, 356 S.W.3d 390 (Tex. 2011). Demanding gross billed charges
tells a defense adjuster the file was not worked. Wrongful-death and survival damages are two
different claims with two different claimants — Tex. Civ. Prac. & Rem. Code §§ 71.004, 71.021.
`references/damages-architecture.md`.

**The exhibit set.** Bates-numbered, indexed, and self-proving. `references/exhibit-package.md`
covers the numbering convention, the § 18.001 / Tex. R. Evid. 902(10) proof-up path, wage
verification, photographs, and HIPAA-authorization hygiene. Build the index from
`references/templates/exhibit-index-and-bates-log.md`.

**Lien disclosure.** Disclose the lien landscape as information; never as a condition. A carve-out
converts a *Stowers* demand into a conditional offer and destroys it. Liens are satisfied out of the
plaintiff's side of the ledger through a trust holdback.

**Transmission and proof of delivery.** The demand is worthless in litigation if the firm cannot
prove what was sent, to whom, when, and what was enclosed.
`references/transmission-and-proof.md`; log every demand in
`references/templates/time-limited-demand-tracker.md` and calendar it in `backdocket` the same day.

## Gotchas: blocking checks — nothing leaves without these
1. **Track confirmed**, and the instrument matches the track.
2. **Track A only:** all three *Garcia* elements satisfied on the face of the letter; the release is
   full and unconditional; every insured on the policy is released and no non-insured is; the
   acceptance window is reasonable and stated as a date, not a number of days.
3. **Track B only:** all three § 542A.003(b) contents present; the client-copy statement present;
   the ratio modeled at three outcomes; the send date computed backward from limitations with 61
   days plus a possible abatement built in.
4. **Every number traced** to an exhibit and to the paid-or-incurred rule.
5. **No condition anywhere** in a Track A demand — including in an enclosed draft release.
6. **Cite check** — every authority verified this session; the demand carries clean Bluebook and no
   URLs, with the Authority Verification Table delivered separately. `style-and-citation`.
7. **Protagonist Rule** applied to any case cited. `style-and-citation`.
8. **Delivery method and proof** selected and executed; tracker and calendar updated.

## Hand-offs

Coverage doctrine, policy reading, prompt-pay, appraisal, and Menchaca →
`texas-insurance-coverage-and-bad-faith`. Petition, venue, and Texas state procedure →
`texas-civil-litigation`. Removal, remand, and NDTX/EDTX filing →
`texas-federal-civil-litigation`. A comp carrier's § 417 subrogation interest in the third-party
recovery → `texas-workers-compensation`. Claims, deadlines, documents, and the demand-sent record →
`backdocket`. Citation form, formatting, the Protagonist Rule, and `.docx` output →
`style-and-citation`. Argument architecture and prose → `persuasive-legal-writing`. Records
ordering, chronology building, and billing proof-up → `medical-records-and-chronology`, which
produces the chronology and billing summary this package consumes.

## Reference files

- `references/legal-research-protocol.md` — midpage-first sourcing and the two citation surfaces.
- `references/authorities.md` — verified authority table: citation, proposition, treatment, deeplink.
- `references/stowers-demand.md` — Track A depth: elements, release, window, limits proof,
  multi-claimant, excess judgment, assignment, UM/UIM.
- `references/chapter-542a-notice.md` — Track B depth: contents, clocks, fee ratio, election,
  combined notices.
- `references/damages-architecture.md` — specials, paid-or-incurred, framing, future care,
  wrongful-death vs. survival, prejudgment interest.
- `references/exhibit-package.md` — Bates convention, proof-up instruments, records, liens, HIPAA.
- `references/transmission-and-proof.md` — delivery, proof of delivery, tracking, and the response
  playbook.

## Assets

- `references/templates/stowers-demand-letter.md` — the Track A demand with mandatory and forbidden language.
- `references/templates/chapter-542a-presuit-notice.md` — the Track B notice, drafted to the strictest standard.
- `references/templates/um-uim-demand-letter.md` — first-party UM/UIM demand with the *Brainard* problem flagged.
- `references/templates/proof-of-limits-request.md` — the limits-disclosure request and its escalation ladder.
- `references/templates/time-limited-demand-tracker.md` — one row per demand; the calendar of record.
- `references/templates/exhibit-index-and-bates-log.md` — the enclosure index and Bates log.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `midpage`: Midpage Deep-Read Engine Manual
- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)
- `medical-records-and-chronology`: Medical Records & Causation Chronology (Texas)
- `texas-insurance-coverage-and-bad-faith`: Texas Insurance Coverage & Bad Faith
- `texas-workers-compensation`: Texas Workers' Compensation Act & DWC Rules

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
