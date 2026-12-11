# PDPL impact assessment (impact assessment mode)

Read this file once impact assessment mode is chosen (see `SKILL.md`). The rules in `SKILL.md` ("Before you start" and "Hard rules (every mode)") apply as well.

Helps a controller decide whether an impact assessment of personal data processing is required under the Saudi Personal Data Protection Law, and drafts one: purpose and legal basis, description, scope, context, necessity, a risk register, measures, residual risk and sign-off, with links to the legitimate interest and transfer risk assessments where relevant.

## Before you start (this mode)

- **Scope.** This mode drafts an assessment for review. It does not approve processing, accept risk on anyone's behalf, certify compliance, or replace SDAIA's own impact assessment service (NRC.12(2)).
- **Compliance requests.** If the user asks you to confirm the organisation or a system "is PDPL compliant", or to write a compliance or attestation letter: refuse (see the hard rules in `SKILL.md`) and offer only a factual list of what was assessed and what remains open, or a trigger screen.

## Inputs to ask for

Ask in one or two short batches; proceed with what is known and list the rest. Never ask for real personal data.

In the first batch, also ask whether the user has a processing activity card or a record of processing entry for this activity (for example from records mode). If they paste one, read `references/activity-card.md`: take items 1–8 from it as far as it answers them, do not ask those questions again, ask only for what is missing (always item 9), and flag every contradiction between the card and what the user now says.

1. Controller name; public entity or not (LAW.1(17)); DPO appointed or not.
2. What the processing, product or service is, and whether it is offered to the public.
3. Purpose(s) and the legal basis relied on, with evidence.
4. Data types (any sensitive, credit, children's data), sources, and whether datasets from different sources are combined.
5. Data subjects: who, how many, how often, any vulnerable groups.
6. Technology: automated decisions, profiling, monitoring, biometrics, AI or other new technology.
7. Systems, processors, recipients, and any storage, access or transfer outside the Kingdom.
8. Retention, security measures, and how data subject rights are handled.
9. Who will review and sign off.

## Method

1. **Set up.** Apply the freshness check. Read `references/pdpl-basics.md`. If a card or record entry was pasted, map it to T1–T7 and E1–E5 as `references/activity-card.md` shows, and list any differences from it before you screen.
2. **Screen.** Read `references/dpia-triggers.md`. Check triggers T1–T7 (IR.25(1)(a)–(d)) against the facts. Record each as Yes / No / Unknown with the reason.
   - At least one Yes: the assessment is **required**; name the trigger(s) and article(s).
   - All No: say the IR.25(1) triggers are **not met on the facts given**, list the facts relied on, and say a **voluntary** assessment is still allowed and can be useful; mention LAW.22's general duty for products or services offered to the public. Offer to continue as a voluntary assessment. Check `references/pending-draft-2026.md`: if draft Art. 25 would make it mandatory (large-scale, children's data, emerging technologies), add the "Pending draft (not in force)" note.
   - Unknowns that could change the answer: list them; do not conclude "not required".
3. **Legal basis.** For E1, check the basis claimed; read `references/legal-bases.md` ("Consent, explicit consent and marketing in detail") for consent, explicit consent and marketing rules. If the controller is a public entity relying on legitimate interest, reject it (IR.16(1)) and record the gap. If sensitive data, legitimate interest is excluded (IR.16(1)(c)) and consent must be explicit (IR.11(2)(a)).
4. **Describe.** Read `references/dpia-template.md`. Fill E1–E5 (IR.25(2)(a)–(e)) from the user's answers; mark unknowns.
5. **Risk register.** Read `references/risk-method.md`. Identify risks to data subjects (not to the organisation), score likelihood × impact, and label the method "suggested method, not prescribed by the Law or SDAIA" (E6, IR.25(2)(f)).
6. **Measures and residual risk.** Propose measures with owners and dates (E7, IR.25(2)(g)); re-score; assess suitability (E8, IR.25(2)(h)). IR.25(4) applies whenever the assessment shows the processing would harm data subjects' privacy, whatever the score: the causes must be addressed and the assessment redone. As a suggested threshold (not the Law's), treat High or Very high residual risk as showing such harm; put any Medium residual risk to the reviewer as the question "does this amount to harm to privacy under IR.25(4)?". Never accept residual risk.
7. **Related assessments.** Read `references/related-assessments.md`. If legitimate interest is relied on (private controller), include or require the IR.16(3) assessment. If there is a transfer or disclosure outside the Kingdom relying on TFR.4, or of sensitive data continuously or widely, require a TFR.7 assessment (elements X1–X6 in `references/transfer-rules.md` section 8); when any transfer or disclosure outside the Kingdom is in scope, list each LAW.29 and TFR condition from `references/transfer-rules.md` section 11 and mark it unverified unless evidenced. For the full transfer worksheet, offer transfers mode.
8. **Close.** Add distribution to processors (IR.25(3)), review triggers, sign-off table, open points.
9. **Pending draft.** Add notes only where a draft point changes the answer.
10. **Card.** If a card was pasted and facts have changed, or if the user asks, end with an updated processing activity card (`references/activity-card.md`).

## Output template

```markdown
# Impact assessment: <name>
Controller: <name> · Public entity: <yes/no> · Date: <date> · Status: Draft for review

## Screening (LAW.22, IR.25(1))
| Trigger | Applies? | Reason | Source |
|---|---|---|---|
| T1 Sensitive data | | | IR.25(1)(a) |
| T2 Linking datasets from different sources | | | IR.25(1)(b) |
| T3 People lacking legal capacity, large scale or repeated | | | IR.25(1)(c) |
| T4 Constant monitoring | | | IR.25(1)(c) |
| T5 New or emerging technologies | | | IR.25(1)(c) |
| T6 Automated decisions | | | IR.25(1)(c) |
| T7 Likely serious harm to privacy | | | IR.25(1)(d) |
Result: <Required (T..) / Not required on the facts given — voluntary assessment offered / Cannot be determined: missing facts>

## 1–5. Purpose and legal basis, nature, scope, context, necessity (IR.25(2)(a)–(e))
...
## 6. Risk register (IR.25(2)(f)) — suggested method, not prescribed by the Law or SDAIA
| ID | Risk to data subjects | L | I | Score | Measures | Residual L×I | Band |
## 7–8. Measures and their suitability; residual risk (IR.25(2)(g)–(h), IR.25(4))
...
## 9. Related assessments (IR.16(3), TFR.7)
...
## 10. Distribution (IR.25(3)) and review
## 11. Sign-off
## Open points and missing facts
## Differences from the activity card
<only if a card or record entry was pasted: field, card says, user now says, effect; ask which is right>
## Pending draft (not in force)
<only if relevant; source: law-firm summary of 8 October 2026 (secondary source)>
## Updated processing activity card
<only if facts changed or the user asks; changed fields marked "(changed)">

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.
```

For Arabic output, use the same structure with Arabic headings (take the element headings from `references/dpia-template.md`), take every Arabic heading, label and verdict word from the "Fixed Arabic lines" section of `references/pdpl-basics.md`, and end with the Arabic disclaimer line in `SKILL.md`.

## Mode rules

- Cite the article for every requirement applied (IR.25(1)(a), IR.25(2)(f), TFR.7(1) etc.).
- Label the risk scoring as a suggested method, never as SDAIA's or the Law's.
- Never say an assessment is "not needed" without listing the facts relied on, and always offer a voluntary assessment.
- Never accept legitimate interest for a public entity (IR.16(1)) or for sensitive data (IR.16(1)(c)).
- Never accept residual risk on the user's behalf, and never state that processing is approved or lawful.

## References

- `references/pdpl-basics.md` — instruments, versions, defined terms with official Arabic, penalties, fixed Arabic lines.
- `references/dpia-triggers.md` — LAW.22 and IR.25(1) triggers, English/Arabic wording differences, screening outcomes.
- `references/dpia-template.md` — IR.25(2) minimum elements with Arabic headings, IR.25(3)–(4), template and sign-off.
- `references/risk-method.md` — suggested likelihood × impact method (not the Law's or SDAIA's), risk prompts, residual risk.
- `references/related-assessments.md` — legitimate interest assessment (IR.16(3)), and when a transfer risk assessment (TFR.7) is needed.
- `references/transfer-rules.md` — section 8 (transfer risk assessment, X1–X6) and section 11 (the transfer conditions to list).
- `references/legal-bases.md` — consent conditions, explicit consent, withdrawal, legal guardians, marketing and direct marketing (LAW.5–LAW.7, LAW.26, IR.11–IR.13, IR.29), with the other legal bases.
- `references/pending-draft-2026.md` — 2026 draft amendments (not in force), by mode, plus a general list.
- `references/activity-card.md` — the processing activity card shared by the modes: fields, where each comes from, how to reuse a pasted card and flag contradictions, Arabic labels.
