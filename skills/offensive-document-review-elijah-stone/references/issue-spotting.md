# Issue Spotting — Finding the Case You Didn't Know You Had

## Contents

- [Why this needs a mechanism](#why-this-needs-a-mechanism)
- [Engine 1 — The Unmapped Interest bucket](#engine-1--the-unmapped-interest-bucket)
- [Engine 2 — New-name detection](#engine-2--new-name-detection)
- [Engine 3 — The trigger checklist](#engine-3--the-trigger-checklist)
- [Negative space](#negative-space)
- [Spoliation](#spoliation)
- [Impeachment sweep](#impeachment-sweep)
- [Deadlines (the part that bites)](#deadlines-the-part-that-bites)
- [The issue register](#the-issue-register)


Passes 5–6. The review's second job: the production was assembled to answer *your* requests, but it contains a picture of the defendant's world that nobody curated for that purpose. Read it for what it accidentally reveals.

**Contents**
- [Why this needs a mechanism](#why-this-needs-a-mechanism)
- [Engine 1 — The Unmapped Interest bucket](#engine-1--the-unmapped-interest-bucket)
- [Engine 2 — New-name detection](#engine-2--new-name-detection)
- [Engine 3 — The trigger checklist](#engine-3--the-trigger-checklist)
- [Negative space](#negative-space)
- [Spoliation](#spoliation)
- [Impeachment sweep](#impeachment-sweep)
- [Deadlines](#deadlines-the-part-that-bites)
- [The issue register](#the-issue-register)

---

## Why this needs a mechanism

"Stay alert for new issues" produces nothing. Attention is spent on the target list, and the target list is by definition the issues you already know about. Anything outside it reads as noise and gets discarded — that's what triage *is*.

So issue-spotting has to be a **scheduled, separate pass with its own artifacts**, run at the close of every volume, against material the first pass deliberately set aside. Three engines, run in order.

---

## Engine 1 — The Unmapped Interest bucket

**The rule:** any document that pinged a reviewer's interest but maps to no pled element goes in the bucket. Never the trash. Cost: one line. Payoff: asymmetric.

At volume close, cluster the bucket:
- **Three documents about the same unpled thing is a new count.** One is noise; three is a pattern the defendant's own files kept a record of.
- Sort by recurrence, by author seniority, and by whether the topic connects to a person or event already in the case.
- For each cluster, ask the four questions:
  1. Is there a **claim** here? (Element check against the elements references.)
  2. Is there a **party** here?
  3. Is there a **defense-killer** here?
  4. Is there a **damages** theory here — a category nobody has pled?

Most clusters die. The ones that don't are why plaintiffs amend.

---

## Engine 2 — New-name detection

`intake_production.py` emits an entity roster: every person and organization appearing in author/recipient/cc/bcc fields and in extracted text, with frequency, date range, and the documents they appear in. Diff it against the known-persons list from Step 0.

Every unknown recurring name is one of:

| Lead | Why it matters |
|---|---|
| **Unnamed/Doe defendant** | The person who actually did it. Identify before limitations runs and before the amend deadline. |
| **Agent whose conduct binds** | Their statements are opposing-party statements (Fed. R. Evid. 801(d)(2)(D) / Tex. R. Evid. 801(e)(2)(D)); their conduct is imputed. |
| **Vice-principal / decisionmaker** | Ratification → exemplary damages against the entity. |
| **Corporate parent / affiliate / alter ego** | Deeper pockets; separate duties; possible piercing. |
| **Staffing agency / contractor / subcontractor** | Borrowed servant, joint employer, right-of-control fight. |
| **Insurer / broker / TPA / adjuster** | Coverage, indemnity, additional insured, and sometimes independent claims. |
| **Indemnitor** | Someone else's balance sheet is on the hook. |
| **Vendor / manufacturer / installer / maintainer** | The real defendant in a products or premises case. |
| **Fact witness nobody disclosed** | Disclosure deficiency + a deposition nobody planned for. |
| **Personal email / phone / app account** | ESI outside the collection. A supplemental RFP and a 30(b)(6) topic. |

Score by **frequency × proximity to the incident window × seniority**. A name appearing twice in a footer is nothing. A name appearing 40 times in the incident week that nobody has mentioned is the case.

Practical hook for unnamed-defendant matters: the production's **distribution lists, shift schedules, dispatch logs, timecards, badge records, and org charts** identify the people whose conduct is at issue — often faster and less contested than a third-party subpoena fight over the same names.

---

## Engine 3 — The trigger checklist

Mechanical. Run it against the volume's findings at close. If the left column is present, evaluate the right column and record the decision — including "considered and rejected," so the file shows it was considered.

| If the production shows… | Evaluate |
|---|---|
| **Prior similar incidents** | Negligent hiring / retention / training / supervision · direct corporate negligence · gross negligence and exemplary damages (Tex. Civ. Prac. & Rem. Code § 41.003) · notice defeating "unforeseeable" |
| **A written policy, standard, or manual** | Duty defined by the defendant's own words · breach by departure · negligent implementation · admissibility as a party admission |
| **The *absence* of a required policy/record** | Direct corporate negligence · negligent undertaking · regulatory violation / negligence per se · adverse inference |
| **Knowledge + inaction** | Gross negligence (subjective awareness + conscious indifference) · punitive exposure · defeats sudden-emergency and unavoidable-accident |
| **Concealment or misrepresentation** | Fraud · fraudulent concealment · **tolling of limitations** · DTPA (if a consumer) · fraudulent inducement |
| **Document destruction / retention changes** | Spoliation (below) · Fed. R. Civ. P. 37(e) · obstruction-flavored consciousness of guilt |
| **A contract between defendant and a non-party** | Indemnity · additional-insured status · third-party beneficiary · joint enterprise · assumption of duty |
| **Insurance / reservation-of-rights / tender** | Coverage leverage · Stowers demand posture · new solvent parties · bad-faith exposure |
| **An employment decision after protected activity** | Retaliation · pretext (metadata is the proof) · constructive discharge |
| **Regulatory findings, citations, inspections (OSHA, DOT, FDA, TDI)** | Negligence per se · notice · admissibility fights worth having · a parallel record to subpoena |
| **Statements inconsistent with a discovery response or verified pleading** | Impeachment · motion practice · potentially sanctions |
| **A corporate rep's own file contradicting their testimony** | Impeachment at trial · 30(b)(6) inadequacy motion |
| **Product/part identifiers, recalls, ECOs, service bulletins** | Products claims · manufacturer as a defendant · notice |
| **Prior lawsuits or claims by others** | Notice · pattern evidence · a document roadmap (their prior productions exist) |
| **Financial pressure near the decision** | Motive · conscious indifference · net-worth discovery for exemplary damages |

---

## Negative space

**What isn't there is evidence.** This is the pass most reviews skip entirely, and it is nearly free once the inventory exists.

Method:
1. **Build the expectation list first, from the defendant's own world.** Given this industry, this size, these policies, these regulators — what documents *must* exist? Inspection logs. Training records. Incident reports. Maintenance history. Complaint files. Meeting minutes. Retention notices. Insurance certificates. Time records.
   - Best source for the expectation list is **the defendant's own manual**, produced in the same volume. It says what records they're required to create. Then ask for each one.
2. **Diff against the inventory.** For each expected category: produced / produced-partially / absent.
3. **Check coverage histograms** (the script emits them):
   - A custodian with **zero documents** in the incident week
   - A custodian with sent mail but no received mail
   - A date range with a **volume cliff** — 400 docs/month, then 3 in the incident month, then 400 again
   - A document type that appears every month and then doesn't
   - An RFP with a zero return
4. **For each hole, pick the tool:**
   - Deficiency letter (they have it, they didn't produce it)
   - 30(b)(6) topic (make them testify it doesn't exist)
   - RFA (lock in "no such record exists" — then it can never appear at trial)
   - Interrogatory on retention and collection
   - Motion to compel
   - Spoliation

**The strategic point:** a defendant who testifies that a required record doesn't exist has admitted a failure to create it — which in a negligence case is frequently *the breach itself*. Either they produce the damaging document or they concede the damaging fact. Both are wins; make them choose, on the record.

---

## Spoliation

Indicators to run every volume:

- Retention-policy or auto-delete communications during the relevant period
- "Delete this," "shred," "clean up your files," "purge," "let's not keep" (Tier B in the signal bank)
- Devices "lost," "recycled," "wiped," "reimaged," "returned to the pool"
- Mailbox or account "deactivated," "closed," "archived" after the incident
- A hold notice that postdates the reasonable-anticipation date — or no hold notice at all
- Metadata: `date_modified` after the hold date; missing files inside an otherwise complete sequence; gaps in an auto-numbered internal series (ticket 1001, 1002, **1004**)
- Backups "expired," "not retained," "overwritten"
- Text/chat/app data absent when the custodians plainly used it

When the pattern appears, the immediate questions are: **when did the duty attach; what was the scope of the hold; who got it; what was actually collected; what was lost; and can it be restored elsewhere?** Then it's Fed. R. Civ. P. 37(e) (or the Texas standard) and it becomes its own motion.

Flag any indicator to the lawyer **immediately, mid-pass**. Spoliation has follow-on preservation implications that don't wait for the memo.

---

## Impeachment sweep

Run once the pleadings, discovery responses, and any deposition transcripts are loaded. This is the cheapest high-value pass in the whole method and almost nobody runs it systematically.

Take every factual assertion the other side has made under oath or over a signature —
- verified pleadings and the answer
- interrogatory answers
- RFA denials
- corporate disclosures
- deposition testimony
- their expert's report

— and search the production for the contradiction. Their own documents. Their own words. Search each assertion's *distinctive nouns*, not the assertion itself.

An RFA denial contradicted by the denying party's own produced document is a fee-shifting motion under Fed. R. Civ. P. 37(c)(2) and a jury moment. Log every hit as a hot doc with **Use: impeachment** and the exact assertion it kills.

---

## Deadlines (the part that bites)

**Every new issue carries a clock. Surface it with the issue, in the same sentence — never later.**

- **Amend pleadings** — the scheduling order date. Before it: file. After it: good cause under Fed. R. Civ. P. 16(b)(4) or the Texas standard, plus a fight over prejudice and continuance. The same claim is free on Tuesday and expensive on Thursday.
- **Limitations** — new party, new claim, relation back (Fed. R. Civ. P. 15(c) / Tex. Civ. Prac. & Rem. Code § 16.068), the discovery rule, fraudulent-concealment tolling. A newly identified defendant is a limitations problem the day you find them, not the day you sue them.
- **Adding parties** — often a separate, earlier date than amending.
- **Discovery cutoff** — a new party or claim usually needs new written discovery *and* a deposition. Count backwards from the cutoff, including response time.
- **Expert designation** — a new theory may need an expert who isn't designated. This deadline kills more late-discovered claims than limitations does.
- **Supplementation** — the client's own duty runs both ways.

Whenever an issue is logged, the register entry states the controlling date and days remaining. If a date is unknown because the scheduling order isn't in the file, **say so and ask for it** — don't leave it blank.

---

## The issue register

`issues/issue-register.md` + the `issues` array in `master-index.json`. Every issue, whether pled or spotted:

```markdown
### ISS-004 · New party lead · OPEN · ⚠ deadline
**Spotted:** Vol. 2 intake, 2026-07-15
**Source:** DEF-0004412–15, DEF-0004811, DEF-0005002 (3 docs, Smithers custodian)
**Observation:** "Springfield Fleet Services" appears 27× in the incident window as the entity performing
trailer inspections. Not a party. Not on any disclosure. Not in the answer.
**Theory:** Independent negligence (negligent inspection) + assumed duty. Possible indemnitor of Kwik-E-Mart.
Right-of-control facts at DEF-0004811 suggest the inspection was performed to Kwik-E-Mart's spec.
**Elements to test:** Negligent undertaking — Tex. law (see texas-civil-litigation elements ref).
**Next steps:** (1) RFP the Sentinel contract + COI; (2) 30(b)(6) topic on vendor selection/oversight;
(3) Secretary of State registered-agent search; (4) run the entity roster against Sentinel personnel.
**Deadline:** Amend-pleadings date 2026-09-30 (77 days). Limitations on a 2024-03-17 incident:
2026-03-17 — **RUN. Relation-back analysis required before any amendment. Escalate to attorney now.**
**Status:** OPEN — attorney decision required
```

Statuses: `OPEN` · `RESEARCHING` · `PLED` · `REJECTED` (with a reason — the file should show it was considered) · `MOOT`.

Roll open issues, and every issue carrying a date, to the top of `MASTER-INDEX.md`. They are the first thing the next session should see.
