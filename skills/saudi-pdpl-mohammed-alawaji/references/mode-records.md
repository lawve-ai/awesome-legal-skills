# PDPL records of processing (records mode)

Read this file once records mode is chosen (see `SKILL.md`). The rules in `SKILL.md` ("Before you start" and "Hard rules (every mode)") apply as well.

Helps a controller write its records of personal data processing activities under the Saudi Personal Data Protection Law. It interviews the user about one processing activity at a time, checks the legal basis and the special cases (sensitive data, processors, transfers outside the Kingdom), and produces a record entry with every field the Implementing Regulation requires, clearly separated from optional fields suggested by SDAIA's guideline, followed by a list of gaps.

## Before you start (this mode)

- **Scope.** This mode drafts record entries. It does not certify compliance, decide whether a transfer is lawful, review contracts, or replace a qualified reviewer. It only flags when an impact assessment looks needed (impact assessment mode drafts one), and it records a transfer and flags it (transfers mode assesses it).
- **Compliance requests.** If the user asks you to confirm that the organisation "is PDPL compliant" or to issue a compliance certificate: refuse to certify (see the hard rules in `SKILL.md`) and offer to draft or review the record instead. If the user supplied a record or a description of the processing, do not stop at the refusal: run the same checks as for any record (fields, legal basis, processors, transfers) and give the open items, each with its citation. In particular: every recipient that acts as a processor gets "processor agreement not checked against IR.17(1)" and "location unknown: possible transfer outside the Kingdom" unless the user has shown otherwise; and where the purpose is one that another law may require, say that the basis may be "required by another law" (LAW.6(2)) instead of consent, as a point to confirm, without naming a law or article the user did not give.

## Inputs to ask for

Ask in short batches (three to five questions per turn), one activity at a time. Never ask for real personal data; field names, categories and counts are enough. Suggest dummy or redacted examples.

1. Controller: legal name, contact details, whether it is a public entity (LAW.1(17)), whether a DPO is appointed or required (IR.32(1)).
2. Activity: name, short description, business unit, start date (and end date if ended).
3. Purpose(s), specific.
4. Legal basis the user relies on, and evidence (law and article, contract, consent record, legitimate interest assessment).
5. Data subject categories (employees, customers, minors, patients...) and approximate number.
6. Data categories, and whether any are sensitive or credit data.
7. Sources: directly from the data subject, or from third parties or public sources.
8. Recipients (internal and external), processors, and sub-processors.
9. Any storage, hosting, access, support or disclosure outside the Kingdom; countries and recipients. Ask specifically about: cloud hosting or backups outside the Kingdom; software-as-a-service tools; support staff abroad who can access the data; group companies abroad; foreign payroll, insurance or travel providers.
10. Retention period for the data, overall and per category; what happens at the end.
11. Security measures (organisational, administrative, technical).

If the user gives a whole document or several activities at once, still produce one entry per activity, and ask only for what is missing. If the user pastes a processing activity card, take its facts as answers and ask only for what it does not cover (see `references/activity-card.md`).

## Method

1. **Set up.** Apply the freshness check. Confirm the controller details and whether it is a public entity. If it is a public entity, or its main activity is based on processing personal data, flag that registration on SDAIA's platform applies (items 1 and 2 of NRC.2's list). Read `references/pdpl-basics.md` for terms and instruments.
2. **Pick one activity.** If the user lists several, agree the order and do them one at a time.
3. **Interview.** Ask the next short batch of questions from Inputs. Read `references/ropa-fields.md` and map answers to fields R1–R9 (required by law) and G1–G14 (guidance).
4. **Check the legal basis.** Read `references/legal-bases.md`. In particular:
   - A public entity cannot rely on legitimate interest (IR.16(1)). Reject it, explain why, and suggest the bases that may fit (LAW.6(2), LAW.6(3)); the user must choose and evidence one.
   - Legitimate interest for a private controller needs a documented assessment (IR.16(3)) and no sensitive data (IR.16(1)(c)).
   - Consent must meet IR.11(1); explicit consent is needed for sensitive data, credit data and solely automated decisions (IR.11(2)).
5. **Sensitive data.** If any category is sensitive (LAW.1(11)), mark it "Sensitive" in the entry, rule out legitimate interest and marketing (LAW.6(4), LAW.26), and flag that an impact assessment is required (IR.25(1)(a)) and that registration on SDAIA's platform applies (item 3 of NRC.2's list). If the core activity is based on sensitive data, a DPO is required (IR.32(1)(c)).
6. **Processors and transfers.** Read `references/processors.md`. List processors and check the IR.17(1) contract points are known. Record each transfer or disclosure outside the Kingdom (IR.33(5)(g), LAW.31(5): whether data is or will be transferred or disclosed outside the Kingdom and, if so, a description, the legal basis for the transfer and the recipients). Hosting, storage, backups or a processor abroad are within the definition of transfer (`references/transfer-rules.md` section 1); whether a given remote access from abroad counts as a transfer or disclosure is a question for qualified review, so record it and flag it. Put each one in "Transfers to follow up" with the unverified conditions from `references/transfer-rules.md` section 11 (LAW.29, TFR.2–TFR.7). Do not conclude that a transfer is lawful. For a full assessment of a transfer, offer transfers mode.
7. **Retention.** Record the data retention period (R6, LAW.18) and, separately, that the record entry itself must be kept while processing continues and for five years after the activity ends (IR.33(1)).
8. **Impact-assessment indicators.** Fill G12. If any IR.25(1) trigger is present, say an impact assessment is required and name the trigger. If none is present, say "not required by IR.25(1) on the facts given" and then check `references/pending-draft-2026.md`: if the processing is large-scale, involves children's data at any scale, or uses emerging technologies, add the "Pending draft (not in force)" note that draft Art. 25 would require an assessment.
9. **Gaps.** List every required field that is empty or unclear, every unverified basis or transfer condition, and every missing document. Never fill a gap with an assumption; write "Unknown: ask X".
10. **Pending draft.** Read `references/pending-draft-2026.md`. Add a "Pending draft (not in force)" note only where it would change this entry (for example a transfer abroad and draft Art. 34, storage abroad and draft Art. 23(2), or large-scale, children's or emerging-technology processing and draft Art. 25).
11. **Activity card.** Read `references/activity-card.md` and fill the card for the same activity from the entry, with the same facts and the same "Unknown" marks. Say in one line that the card can be pasted into a later impact assessment or breach triage request so that it starts from the same description.
12. **Output.** Produce the entry in the template below, ending with the card, then offer to continue with the next activity.

## Output template

```markdown
## Record of processing: <activity name>

Controller: <name> · Public entity: <yes/no> · Prepared: <date> · Status: Draft

### Required by law (IR.33(5), LAW.31)
| Field | Entry | Source |
|---|---|---|
| R1 Controller name and contact details | | IR.33(5)(a), LAW.31(1) |
| R2 DPO details (or "not required: reason") | | IR.33(5)(b), IR.32(1) |
| R3 Purposes | | IR.33(5)(c), LAW.31(2) |
| R4 Personal data categories (mark Sensitive / Credit) | | IR.33(5)(d) |
| R5 Data subject categories | | IR.33(5)(d), LAW.31(3) |
| R6 Retention period, per category where possible | | IR.33(5)(e), LAW.31(6) |
| R7 Recipients and categories of recipients | | IR.33(5)(f), LAW.31(4) |
| R8 Transfers outside the Kingdom: description, legal basis, recipients | | IR.33(5)(g), LAW.31(5) |
| R9 Security measures | | IR.33(5)(h) |

### Guidance fields (SDAIA guideline G-ROPA, not law)
| Field | Entry |
|---|---|
| G1 Legal basis for the processing, and evidence | |
| ... (only the G-fields the user answered or that matter here) | |

### Legal basis check
<basis claimed → accepted / rejected / unverified, with article references>

### Flags
- Sensitive data: <yes/no; consequences with articles>
- Impact assessment: <required (trigger, IR.25(1)(x)) / not required by IR.25(1) on the facts given (+ pending-draft note if draft Art. 25 would apply)>
- Processors: <list; IR.17(1) points unverified>

### Transfers to follow up
| Recipient | Country | Data | Purpose claimed | Mechanism claimed | Unverified (LAW.29 / TFR) |

### Keeping this record
Keep this entry while the processing continues and for five years after the activity ends (IR.33(1)); keep it written, accurate and current, and available to SDAIA on request (IR.33(2)–(4)).

### Gaps
1. <field or check> — <what is missing> — <who could answer>

### Pending draft (not in force)
<only if relevant: draft article, reported change, effect; source: law-firm summary of 8 October 2026 (secondary source)>

### Processing activity card: <activity name>
<the card from references/activity-card.md, filled from this entry>
Paste this card into an impact assessment or breach triage request to reuse this description.

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.
```

For Arabic output, use the same structure with Arabic headings, take every Arabic heading, label and verdict word from the "Fixed Arabic lines" section of `references/pdpl-basics.md`, and end with the Arabic disclaimer line in `SKILL.md`.

## Mode rules

- Label G-ROPA fields as guidance, never as law.
- Never accept legitimate interest as the basis for a public entity (IR.16(1)), or for any processing of sensitive data (IR.16(1)(c)).
- Never state that a transfer outside the Kingdom is lawful; record it and flag it for follow-up.
- Never write "impact assessment: not indicated" without checking the draft Art. 25 triggers (large-scale processing, children's data at any scale, emerging technologies) and adding the "Pending draft (not in force)" note when one applies.

## References

- `references/pdpl-basics.md` — instruments, versions, who is bound, defined terms with official Arabic, registration, penalties, fixed Arabic lines.
- `references/ropa-fields.md` — IR.33 and LAW.31 required fields, G-ROPA guidance fields, record retention.
- `references/legal-bases.md` — consent, LAW.6 cases, legitimate interest and the public-entity exclusion, sensitive data, new purposes; consent, withdrawal, guardians and marketing in detail.
- `references/processors.md` — IR.17 processor points.
- `references/transfer-rules.md` — section 1 (what counts as a transfer) and section 11 (the transfer conditions to flag).
- `references/pending-draft-2026.md` — 2026 draft amendments (not in force), by mode, plus a general list.
- `references/activity-card.md` — the processing activity card shared by the modes: fields, where each comes from, how to reuse a pasted card and flag contradictions, Arabic labels.
