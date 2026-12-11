---
name: "texas-workers-compensation"
description: "Answers Texas workers' compensation questions from the bundled Labor Code Title 5 and Division of Workers' Compensation rules: notice and claim deadlines, benefits, dispute resolution, subscriber and nonsubscriber employers, and the exclusive-remedy bar. Use for any Texas workers' comp or on-the-job injury question, even when the Act is not named. Texas only; does not cover federal programs such as FECA or the Longshore Act."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Texas Workers' Compensation — Statute & Rules

This skill gives you the authoritative current text of the two primary sources that govern Texas workers' compensation:

| Source | Citation form | Effective | Bundled file |
|---|---|---|---|
| Texas Workers' Compensation Act (Labor Code Title 5, Subtitle A) | *Tex. Lab. Code* § [chapter].[section] | Through 89th Leg., R.S. 2025 | `references/texts/twc-act.txt` |
| DWC Rules (Texas Administrative Code Title 28, Chs. 102–180) | *28 Tex. Admin. Code* § [chapter].[rule] (informal: "DWC Rule 130.102") | Updated Feb. 3, 2026 | `references/texts/twc-rules.txt` |

The Act is the statute — it sets substantive entitlement, structural procedures, and grants DWC rulemaking authority. The Rules are DWC's implementing regulations — they flesh out procedural mechanics, deadlines, forms, and detailed requirements. **On most practical questions, you need both.**

This skill does **not** contain:
- Case law interpreting the Act or Rules (no judicial gloss).
- Division memoranda, Appeals Panel Manual, or Appeals Panel decisions.
- The ODG treatment guidelines (adopted by reference for utilization review).
- Fee schedules or the closed formulary drug list.
- Texas Insurance Code Ch. 1305 (workers' comp health care networks) — referenced by the Act but administered by TDI, not DWC.
- Forms (DWC-1, DWC-45, PLN-11, etc.) — referenced by rule but not bundled.

For those, flag what you have and what you don't, and point the user elsewhere.

## Requirements

- No connector or runtime: the Act and the DWC rules are bundled.

## When to use this skill

Use it whenever the user asks a question that depends on the precise wording, scope, or structure of the Act or DWC Rules. Common triggers:

- A specific section is mentioned (*Tex. Lab. Code* § 408.081, § 409.021, § 410.168, § 417.002, § 451.001, Rule 130.102, Rule 127.10, Rule 152.1, "28 TAC 133.305").
- The user is drafting, responding to, or strategizing around a BRC request, CCH response, Appeals Panel brief, or judicial review petition.
- Questions about timelines: 30-day notice, 1-year filing, 15-day carrier response, 60-day waiver, 90-day IR dispute, 15-day AP deadline, 45-day suit deadline.
- Benefit calculation questions: AWW, TIBs rate, IIBs duration, SIBs entitlement criteria, LIBs qualifying injury, death benefit distribution.
- Designated doctor issues: appointment, scope, presumptive weight, RME request.
- Medical dispute questions: preauthorization, IRO, medical fee disputes, peer review.
- Attorney fee questions: 25% cap, § 408.221(c) carrier-paid fees, subrogation-share fees under § 417.003.
- Non-subscriber / exclusive-remedy questions.
- Third-party subrogation allocation under § 417.
- Retaliation claims under Ch. 451.
- Administrative violations and penalties (Ch. 415, Ch. 180).

Do **not** use this skill for:
- Federal FECA, Longshore, Jones Act, or other federal comp systems.
- Texas Workers' Comp case law research — this skill has only the Act and Rules.
- Non-Texas state workers' comp systems.
- Non-comp Texas employment law (unemployment, wage claims, discrimination other than § 451).

If the user asks about those, say so and stop — don't extrapolate from this skill's contents.

## Lookup workflow

**Do not read the full text files up front — they total ~45,000 lines.** Work by section lookup.

### Step 1 — Identify the question type

- If the user named a specific section/rule (e.g., "§ 408.0041", "Rule 130.12"), skip to Step 3.
- If the user described a topic without a section, start with Step 2.
- If the question spans both Act and Rules (most do), plan to look up both.

### Step 2 — Topic → section numbers

Read `references/topic-index.md` first. It maps practical topics (BRC procedure, DD presumptive weight, SIBs entitlement, § 417 subrogation, attorney fees, etc.) to the controlling Act sections and DWC rules in a single table. For most questions, this gets you to the right citations in one read.

If the topic isn't in `references/topic-index.md`, scan:
- `references/act-index.md` — every Act chapter → subchapter → section with line numbers.
- `references/rules-index.md` — every DWC rule chapter → rule with line numbers.

### Step 3 — Pull the text

Use `view` (or Read) with the line offset from the index. A typical Act section is 20–100 lines; a rule is 30–150 lines. If the content continues past your window, extend the range.

Example: *Tex. Lab. Code* § 408.081 (Income Benefits) — the index shows it starts at line 10128 of `references/texts/twc-act.txt`. Read from line 10128 for ~50 lines.

Example: *28 Tex. Admin. Code* § 130.102 (SIBs eligibility) — the index shows it starts at line 8285 of `references/texts/twc-rules.txt`.

**Never paraphrase operative statutory or rule language without reading it first.** Comp-law deadlines, thresholds, and burdens are language-sensitive — and the Act and Rules are amended frequently. Prior memory is likely outdated.

### Step 4 — Read both Act and Rule where applicable

The Act and Rules interlock. Examples:
- **SIBs**: § 408.142, § 408.1415 define entitlement → Rule 130.102 operationalizes the "direct result" and "active work search" tests.
- **DD exams**: § 408.0041 grants DWC authority → Rule 127.1 sets the DWC-32 process and presumptive weight; Rule 127.200 sets DD duties and RME procedure.
- **15-day CCH exchange**: § 410.160 imposes the duty → Rule 142.13 sets the mechanics.
- **Attorney fees**: § 408.221 sets the 25% cap and fee-approval scheme → Rules 152.1, 152.3, 152.4, 152.6 set hourly rates, hours, and approval procedures.

Answering from only the statute or only the rule misses half the picture most of the time. If the topic index lists both, read both.

### Step 5 — Answer with citation

Quote or closely paraphrase the controlling language. Cite using:

- **Act**: *Tex. Lab. Code* § 408.081(b). Informal contexts: "§ 408.081(b)" or "Labor Code § 408.081(b)".
- **Rules**: *28 Tex. Admin. Code* § 130.102(b)(2). Informal contexts: "DWC Rule 130.102(b)(2)" or "Rule 130.102(b)(2)".

If the provision you're relying on cross-references another section (very common in comp), pull the cross-referenced provision too rather than assuming.

## What the Act and Rules do and do not cover

### The Act (Labor Code Title 5, Subtitle A — Chs. 401–506)

- **Chs. 401–405**: Definitions, DWC structure, Office of Injured Employee Counsel (OIEC/ombudsman).
- **Chs. 406–407A**: Coverage — subscriber election, insurance, self-insurance (including group self-insurance).
- **Ch. 408**: Benefits — the substantive core. TIBs, IIBs, SIBs, LIBs, death/burial, medical, AWW, MMI/IR, DD, attorney fees (§ 408.221), etc.
- **Ch. 409**: Compensation procedures — notice, claim filing, carrier response, waiver of contest.
- **Ch. 410**: Adjudication of disputes — BRC, CCH, Appeals Panel, judicial review. If the user is litigating a comp dispute, Ch. 410 is probably in play.
- **Chs. 411–412**: Health/safety; State Office of Risk Management.
- **Ch. 413**: Medical review — fee guidelines, preauthorization, IROs, medical fee disputes.
- **Chs. 414–415, 418**: Enforcement, administrative violations, criminal penalties.
- **Ch. 416**: Actions against carrier — this chapter is **short but significant**: it largely abolished common-law bad faith claims against comp carriers (see § 416.002). Flag this to any user asking about "comp bad faith."
- **Ch. 417**: Third-party liability and carrier subrogation.
- **Ch. 419**: Misuse of DWC name.
- **Ch. 451**: Anti-retaliation (terminate/discriminate against employee for filing claim in good faith).
- **Chs. 501–506**: Government-employee coverage (state, A&M, UT, political subdivisions, TxDOT).

### The Rules (28 TAC Chs. 102–180)

Chapters roughly parallel the Act:

- **102, 104**: General practice, rulemaking, time computation, service.
- **109–112**: Coverage (state agencies, notices, employer election, scope).
- **114**: Self-insurance.
- **116**: Subsequent Injury Fund.
- **120–122**: Employer/claimant compensation procedures (forms, reporting).
- **124**: Carrier notices, payments, reporting — operationalizes § 409.021/.022.
- **126**: General provisions for all benefits.
- **127**: Designated doctor procedures and requirements — the full DD regime.
- **128**: AWW calculation.
- **129**: TIBs.
- **130**: IIBs and SIBs (including the core SIBs rules 130.100–.109).
- **131**: LIBs.
- **132**: Death and burial benefits.
- **133–134**: Medical benefits, fee guidelines, IROs, fee disputes, preauth, closed formulary.
- **136**: Vocational rehabilitation.
- **137**: Disability management / return-to-work.
- **140–144**: Dispute resolution (BRC, CCH, Appeals Panel).
- **147**: Agreements and settlements.
- **148**: SOAH hearings.
- **150, 152, 156**: Representation and attorney fees.
- **160**: Reports of injury / occupational disease.
- **165–166**: Accident prevention.
- **180**: Monitoring and enforcement.

## Citation style

Use these forms:

- **Labor Code (the Act)**: *Tex. Lab. Code* § 408.081(b). The "Tex." is italicized and the "§" is a section symbol (not "Sec."). In court filings and formal writing, use the italicized form. Informal: "Labor Code § 408.081(b)" or "§ 408.081(b)" when context is clear.
- **DWC Rules**: *28 Tex. Admin. Code* § 130.102. Practitioners often call these "DWC Rule 130.102" or "Rule 130.102" — both are acceptable informally.

When quoting, preserve the subdivision structure exactly — e.g., *Tex. Lab. Code* § 410.160 uses "(a)", "(b)", etc.; Rules use "(a)", "(1)", "(A)" nesting.

## Gotchas: common pitfalls — flag these when you see them
- **"I want to sue the carrier for bad faith."** Ch. 416 largely abolished common-law bad-faith actions. Remedy is administrative under Ch. 415, Ch. 180. Flag this fast.
- **Exclusive remedy / exception for gross negligence death claim.** § 408.001(b) preserves exemplary damages for gross-negligence death claims — a narrow but real carve-out from exclusive remedy.
- **Non-subscriber cases.** These are *not* comp cases — they're common-law negligence suits under § 406.033, with abolished employer defenses (contrib. negligence, assumption of risk, fellow-servant). Different track entirely; don't apply DWC procedure.
- **"104-week" / "statutory MMI".** Not literal — § 401.011(30)(B) defines statutory MMI as 104 weeks from the date income benefits begin to accrue, extended for spinal surgery (see § 408.104). Don't count from DOI.
- **IR dispute deadline.** § 408.123(e) and Rule 130.12 — 90 days from **written** receipt of the first certification from a doctor assigned presumptive weight, with specific exceptions. This is a hard finality trap.
- **15-day CCH exchange.** § 410.160 / Rule 142.13 — parties must exchange documentary evidence and witness lists at least 15 days before the CCH. Late exchange can mean exclusion.
- **Appeals Panel finality.** If no party requests review, the CCH decision is final under § 410.169(a). If AP review is requested but the panel doesn't issue a decision, § 410.204(c) treats the CCH decision as affirmed.
- **45-day judicial review deadline.** § 410.252 — suit must be filed within 45 days of the AP decision. This is jurisdictional in effect; miss it and the administrative decision is final.
- **25% attorney fee cap.** § 408.221(a), (i). The cap binds even settled cases. Fee must be approved — it's not automatic.
- **Carrier-paid attorney fees under § 408.221(c).** These are available only in the narrow context of a carrier seeking judicial review and the claimant prevailing. Not a general fee-shifting provision.
- **Subrogation — carrier's share of attorney fees.** § 417.003 — carrier must pay its pro-rata share of attorney fees and costs when recovering on its subrogation interest through the claimant's counsel. Percentages vary by who did the work.
- **Chapter 451 limitations.** Not in the Act — comes from case law (two years, see *Borden, Inc. v. Sharp* and progeny). This skill has the statute but not the limitations case law.
- **Renumbered/former sections.** § 408.0223 was repealed in 2005 (the Act text still references "former" § 408.0223 for the voluntary-network definition). If a user cites a section number from older material, confirm current status.

## When to hand off

This skill gives you the Act and the Rules. It does not have:

- **Case law.** Appeals Panel decisions, SOAH ALJ decisions, Texas appellate cases interpreting the Act/Rules. For those, the user needs Westlaw/Lexis or the TDI-DWC Appeals Panel Manual / decisions database.
- **Forms.** DWC-1, DWC-3, DWC-32, DWC-45, DWC-52, PLN-1, PLN-11, etc. — forms are published on the TDI-DWC website.
- **Fee schedules & guidelines.** Medical fee guidelines adopted by reference (Rule 134.203 and companions) — the guideline text itself is not in this skill.
- **Closed formulary / ODG.** Adopted by reference (Rule 134.500, 134.530).
- **TDI / insurance-side rules.** Ch. 1305 networks, carrier licensing, solvency — that's Texas Insurance Code / TDI rules, not DWC.
- **Cross-referenced Government Code / Gov't Code Ch. 2001 APA provisions.** The Act references these but they're not bundled.

If the user needs any of those, say what you do and don't have and point them to the right source (TDI-DWC site, Westlaw/Lexis, Texas statutes, case-law research).

## Reference files

- `references/topic-index.md` — **topic → section/rule cross-reference**. Read this first when the user hasn't named a specific provision.
- `references/act-index.md` — every Act chapter → subchapter → section with titles and line numbers.
- `references/rules-index.md` — every DWC rule chapter → rule with titles and line numbers.
- `references/act-index.json` — machine-readable Act index.
- `references/rules-index.json` — machine-readable Rules index.
- `references/texts/twc-act.txt` — full text of the Act (~22,000 lines).
- `references/texts/twc-rules.txt` — full text of the Rules (~22,800 lines).

## Quick-reference — the most-used provisions

If you need a mental starter pack for claimant-side litigation, these are the high-frequency citations:

**Benefit entitlement & calculation**
- § 401.011 (definitions — especially MMI, IR, compensable injury, AWW, employee, course/scope)
- § 408.041 / Rule 128.3 — AWW
- § 408.081, 408.101–.104 / Ch. 129 — TIBs
- § 408.121–.128 / Ch. 130 — IIBs and MMI/IR
- § 408.142, 408.1415 / Rule 130.102 — SIBs
- § 408.161–.162 / Ch. 131 — LIBs
- § 408.181–.186 / Ch. 132 — death benefits

**Procedure & litigation**
- § 409.021 / Rule 124.2 — carrier's 15-day duty + 60-day waiver
- § 410.021–.030 / Ch. 141 — BRC
- § 410.151–.169 / Ch. 142 — CCH (esp. § 410.160 / Rule 142.13 — 15-day exchange)
- § 410.202–.209 / Ch. 143 — Appeals Panel
- § 410.251–.258 — judicial review (45 days)

**DD & medical**
- § 408.0041 / Ch. 127 — designated doctor (esp. Rule 127.1(h) — presumptive weight; Rule 127.200 — RME)
- § 413.031 / Rules 133.305, 133.307, 133.308 — IROs and medical fee disputes

**Fees & third-party**
- § 408.221 / Ch. 152 — attorney fees (25% cap, § 408.221(c) carrier-paid)
- § 417.001–.004 / Rule 152.1 — third-party subrogation & fee sharing

**Retaliation & bad faith**
- § 451.001–.004 — retaliation (Chapter 451)
- Ch. 416 — abolition of common-law bad faith; administrative-only remedies

Always verify the current text — do not rely on this quick-reference list as authority. Pull the text from the bundled files and cite from what you read.

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
