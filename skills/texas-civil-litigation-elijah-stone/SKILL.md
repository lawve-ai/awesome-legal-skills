---
name: "texas-civil-litigation"
description: "Answers Texas state-court civil procedure and evidence questions from the bundled Texas Rules of Civil Procedure and Rules of Evidence, and drafts Plaintiff's Original Petitions and health-care-liability petitions with a pre-suit checklist. Use for any TRCP or Texas evidence question, or pleading, discovery, trial or motion practice in a Texas state court, including medical-malpractice suits under CPRC chapter 74, even when the rulebook is not named. Texas state court only; for federal court in Texas, use texas-federal-civil-litigation."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Texas Civil Litigation Rules

This skill gives you the current text of the two rulebooks that govern civil litigation in Texas state court:

| Rulebook | Citation form | Effective | Bundled file |
|---|---|---|---|
| Texas Rules of Civil Procedure | *Tex. R. Civ. P.* [rule] | March 1, 2026 | `references/texts/trcp.txt` |
| Texas Rules of Evidence | *Tex. R. Evid.* [rule] | September 1, 2025 | `references/texts/tre.txt` |

The bundled text is the official text of the rules as published by the Texas Supreme Court. Treat it as authoritative for rule language. It does **not** include case law interpreting the rules — search other sources for that.

## Requirements

- No connector or runtime: the Texas rule texts are bundled.
- Network access only to confirm the rules are still current.

## Strict scope

This skill is for Texas STATE COURT practice — district court, county court at law, justice court, and the Texas Business Court. It is NOT for federal court. For federal civil practice in the Northern or Eastern Districts of Texas, use the `texas-federal-civil-litigation` skill instead. The two skills do not overlap.

If a question straddles both systems (e.g., removal, *Erie* questions, certified questions to the Texas Supreme Court), use this skill for the state-side rules and consult `texas-federal-civil-litigation` for the federal-side rules.

## When to use this skill

Use it whenever the user asks a question that depends on the precise wording, scope, or structure of the TRCP or TRE. Common triggers:

- A specific TRCP or TRE rule number is mentioned (e.g., "Rule 166a", "91a motion", "TRE 803(6)").
- The user is drafting or analyzing a Texas state-court pleading, motion, discovery request, or trial filing.
- The user asks whether evidence would be admissible in a Texas state-court proceeding (relevance, hearsay, authentication, privilege, character, experts).
- The user asks about Texas state-court civil deadlines, service of process, venue, pleading requirements, joinder, default, sanctions, discovery scope, summary judgment, trial procedure, post-judgment relief.
- The user mentions a Texas county court, district court, justice court, or business court.
- The user mentions a Texas state-court appellate matter only insofar as the question implicates TRCP (e.g., post-judgment motions, appellate timing under TRCP 329b).

Do **not** use this for:
- Federal Rules of Civil Procedure or Federal Rules of Evidence.
- Local rules of any federal district court, including NDTX, EDTX, WDTX, or SDTX. (For NDTX/EDTX, use `texas-federal-civil-litigation`.)
- Texas Rules of Appellate Procedure or Texas Rules of Criminal Procedure.

## Lookup workflow

Do this in order. Do not read the full rule texts up front — they total ~20,000 lines.

### Step 1 — Identify the question type

- If the user named a specific rule (e.g., "TRCP 166a"), skip to step 3 with that rule in hand.
- If the user described a topic without naming a rule, start with step 2.
- If the user asked something that spans both rulebooks (e.g., a hearsay objection turning on TRCP 199 deposition rules and TRE 803), use the topic index to find rules in each book, then pull text for each.

### Step 2 — Topic → rule number

Read `references/topic-index.md` to map the user's topic to specific rule numbers. That index covers common Texas state-court litigation topics (pleadings, parties, service, venue, motions, discovery, summary judgment, trial, evidence admissibility, privileges, hearsay, authentication).

If the topic isn't in the index, scan the appropriate per-book index:
- `references/trcp-index.md` — every TRCP rule with title and grouped by Part.
- `references/tre-index.md` — every TRE rule with title and grouped by Article.

Each index entry has a line number pointing into the corresponding text file.

### Step 3 — Pull the rule text

Use `view` with the line offset from the index, with `view_range`. A typical rule is 10–80 lines. If the rule continues past your initial window, read more.

Example: To read TRCP 166a (summary judgment), the index shows it begins at line 4764 of `references/texts/trcp.txt`. Read with `view_range: [4764, 4914]` to get the full rule.

Never paraphrase a rule's operative language without first reading the text. Rule language matters — and these rulebooks are updated frequently, so prior memory of them may be out of date.

### Step 4 — Answer with citation

Quote the controlling language. Cite with:
- TRCP: *Tex. R. Civ. P.* 166a(c).
- TRE: *Tex. R. Evid.* 803(6).

If the question involves a rule that cross-references another rule, pull the cross-referenced rule too rather than assuming you remember it correctly.

## What these rules do and do not cover

**TRCP** governs civil procedure in Texas justice, county, district, and business courts. It has 8 Parts. Part II (Rules 15–216c) covers district and county court practice — this is the bulk of what most civil litigators use. Part III (355–359) is the relatively new business court. Part V (500–510 and 523–535) is justice-court practice, which is significantly streamlined. Parts VI and VII cover ancillary and special proceedings (sequestration, garnishment, receivership, trial of right of property, etc.).

**TRE** applies in Texas state courts, civil and criminal. It mirrors the Federal Rules of Evidence in many respects but has distinct Texas features: Rule 107 (rule of optional completeness, broader than FRE 106); Rule 503(b) (attorney–client offensive-use doctrine issues); Rule 509 (physician–patient privilege, which the FRE has no analogue for); Rule 601(b) (Dead Man's Rule — abolished federally but alive in Texas); and specific sequestration treatment in Rule 614. Flag these differences if the user assumes federal-equivalent treatment.

## Citation style

Use these forms. They follow Bluebook and Texas Greenbook conventions for in-line citation.

- **TRCP**: *Tex. R. Civ. P.* 47(c). Texas practitioners often write "TRCP 47(c)" in informal contexts; use the italicized *Tex. R. Civ. P.* form for anything intended for court or formal writing.
- **TRE**: *Tex. R. Evid.* 803(6).

When quoting, reproduce subdivision structure exactly, including the letters and numbers used by the rule itself (e.g., "(a)(1)(B)" is *Tex. R. Civ. P.* 194(a)(1)(B), not "section a, subsection 1, paragraph B").

## Drafting a Plaintiff's Original Petition

When the user asks to draft a Texas state-court Original Petition (or a section of one), use the bundled template — do not draft from memory. The template encodes section structure, mandatory contents (Rule 47(c) statement, Rule 79 party identification, § 30.014 ID-number disclosures, etc.), and the standard alternates for entity parties, nonresident defendants, and Level 1 cases.

**Workflow:**

1. **Read both files:**
   - `references/templates/original-petition.md` — the clean structural shell with placeholders. This is what the final draft is based on.
   - `references/templates/original-petition-drafting-notes.md` — section-by-section guidance, including alternate paragraphs, mandatory contents, and citations to controlling authority.
2. **Confirm key facts before drafting:** parties (individual vs. entity, resident vs. nonresident), county and judicial district of filing, amount/type of relief sought (which determines Rule 47(c) bracket and Level 1 vs. Level 2 discovery), causes of action, and basis for personal jurisdiction and venue.
3. **Select alternates** as needed (entity plaintiff/defendant, Level 1 discovery, ≤$250,000 relief statement, unknown defendant address, verification declaration).
4. **Draft from the shell**, swapping placeholders for case-specific facts. Strip all bracketed drafting notes — they are reference only and never appear in a filed petition.
5. **Pull rule text** for any rule cited in the draft (e.g., *Tex. R. Civ. P.* 47, 169, 190.2, 190.3, 79) using the lookup workflow above, and confirm the language is current before relying on it.

The bundled signature block is set up for [ATTORNEY NAME] / [FIRM NAME]. If the petition is being drafted for a different attorney, replace it.

## Drafting a Medical-Malpractice (Health Care Liability) Petition

When the user asks to draft a med-mal petition — especially against Springfield General, Shelbyville General, another Springfield Health System facility, or any hospital/physician with a governmental or quasi-governmental structure — use the dedicated HCL template set, not the general petition shell. Health care liability claims layer two statutes on top of ordinary pleading practice: CPRC ch. 74 (Texas Medical Liability Act — pre-suit notice, medical authorization, expert reports, damages caps, no-dollar-amounts pleading) and, where a defendant is a governmental unit or its employee, CPRC ch. 101 (Tort Claims Act — six-month notice, limited immunity waiver, caps, and the § 101.106 irrevocable election of remedies).

**Workflow:**

1. **Read all three files first:**
   - `references/templates/hcl-petition.md` — the HCL petition shell.
   - `references/templates/hcl-petition-drafting-notes.md` — section-by-section guidance. Its "Step Zero" defendant-structure analysis is mandatory before any drafting: at Springfield Health System the hospitals are private Burns Health Partners joint-venture LLCs (e.g., Springfield Regional Hospital, LLC d/b/a Springfield General) while many physicians are Springfield State University faculty — state employees protected by § 101.106. Misclassifying a defendant can irrevocably bar the claim.
   - `references/templates/hcl-presuit-checklist.md` — the deadline sequence (TTCA 6-month notice, ch. 74 60-day notice + authorization, 120-day expert report). Confirm where the matter stands on this sequence before drafting; several deadlines expire long before filing.
2. **Confirm key facts:** incident and treatment dates (limitations/repose), every provider in the chain of care and their actual employer, facility and county, whether care was emergency (§ 74.153 willful-and-wanton standard), and whether any governmental unit has a viable tangible-property waiver theory under § 101.021(2).
3. **Draft from the shell,** selecting the private-defendant, governmental-unit, and physician paragraphs per the Step Zero bucket map. Never plead a dollar amount (§ 74.053).
4. **Pull rule and statute text** for anything cited, and run the `cite-verify` skill on the finished draft. The statutory figures in the templates were verified August 2026 — re-verify at drafting time.
5. **Flag for the attorney** any § 101.106 election decision and any missed or imminent pre-suit deadline. These are attorney calls, not drafting defaults.

## Output format and house style (every petition, motion or other paper)

The look of a Texas filing is set by the `style-and-citation` skill, not by this one, and it is
**Montserrat 13 pt with a named Word style on every paragraph** — court filings included. No TRCP
rule sets a typeface or size for a trial-court pleading, so there is nothing to override; do not
"conform" a petition to Times New Roman 12. Read
the style-and-citation skill's word styles file before producing a `.docx`; it has the
paragraph-to-style map for a petition, encoded from the exemplar original petition:

| Paragraph | Style |
|---|---|
| CAUSE NO. line | `Cause No.` |
| Caption (parties, §, court column) | `Case Caption` / `Case Caption Court` |
| Title, typed in capitals | `Doc Title` |
| "TO THE HONORABLE COURT:" | `Salutation` |
| Opening paragraph, introduction, prayer lead sentence | `Body Text` |
| "Introduction", "A. Preliminary Allegations" … "H. Conclusion and Prayer for Relief" (letter typed) | `Heading 1` |
| Narrative sub-headings; "Count I — …" | `Heading 2` |
| Every numbered allegation (number from the style; run-in lead in `Lead-In`) | `Body Numbered` |
| Lettered breaches, damages categories, prayer items | `Body Lettered` |
| Quotation over fifty words | `Block Quote` |
| "Dated: … Respectfully submitted," / signature lines / "Counsel for Plaintiff …" | `Closing` / `Signature Block` / `Signature Role` |

**Generating:** use the `docx` skill with the style-and-citation skill's bearstone docx styles file
(`styles: bs.styles({ profile: 'filing' })`, `numbering: bs.numbering()`, `style:` on every
`Paragraph`, `bs.finalize()` last); the style-and-citation skill's build pleading template file
is a worked Texas petition. **Editing** an existing file: import the template's styles (the edit
path in `word-styles.md`). **Before delivering:** `python3 skills/style-and-citation/scripts/style-audit.py <file>`
must report CLEAN. Signature block: [ATTORNEY NAME] · Texas Bar No. [BAR NO.] · [TITLE] ·
[FIRM NAME] · [STREET ADDRESS], [CITY], Texas [ZIP] · Phone/Fax: [PHONE]
· [EMAIL].

## Reference files

- `references/topic-index.md` — topic → rule cross-reference across both books. **Read this first** when the user hasn't named a specific rule.
- `references/trcp-index.md` — complete TRCP rule list with titles, Parts, and line numbers.
- `references/tre-index.md` — complete TRE rule list with titles, Articles, and line numbers.
- `references/texts/trcp.txt` — full text of TRCP (~17,400 lines).
- `references/texts/tre.txt` — full text of TRE (~2,900 lines).
- `references/trcp-index.json`, `references/tre-index.json` — machine-readable versions of the per-book indices (useful if you need to script a lookup, e.g., "every rule mentioning 'sanctions'").
- `references/templates/original-petition.md` — clean structural shell of a Plaintiff's Original Petition (TX state district court).
- `references/templates/original-petition-drafting-notes.md` — section-by-section drafting guidance and alternate paragraphs for the Original Petition.
- `references/templates/hcl-petition.md` — structural shell of an Original Petition for a health care liability claim (med-mal), with private-hospital, governmental-unit, and physician defendant variants.
- `references/templates/hcl-petition-drafting-notes.md` — HCL drafting guidance: the Springfield Health System defendant-structure map, § 101.106 election analysis, § 101.021(2) waiver, ch. 74 notice/expert-report/caps requirements.
- `references/templates/hcl-presuit-checklist.md` — pre-suit and post-filing deadline checklist for HCLCs (TTCA notice, ch. 74 notice + authorization, expert report, discovery stay).

## Gotchas: common pitfalls
- **State vs. federal**: The TRCP and TRE apply only in Texas state court. Do not apply them to a federal court matter. Conversely, the FRCP and FRE do not apply in Texas state court. For federal court practice in NDTX or EDTX, use the `texas-federal-civil-litigation` skill.
- **Numbering overlaps**: A "Rule 500" might be TRCP justice-court small claims or a different book. Always confirm which rulebook the user means. If ambiguous, ask.
- **Repealed / renumbered rules**: The TRCP has undergone major restructuring (discovery rewrite in 1999, expedited-actions adoption in 2013, business-court additions in 2024). If a user cites an old rule number, check the current index — the number may have moved.
- **Comments vs. rule text**: "Notes and Comments" after a rule are not the rule. Quote only rule text when answering; if you cite a Comment, say so.
- **Effective dates**: The bundled TRCP is the March 1, 2026 version; bundled TRE is the September 1, 2025 version. If the user is asking about a case filed earlier, the prior version may control for some procedural points — flag the date.

## When to hand off

This skill has the rules themselves. It does not have:

- Case law interpreting the rules.
- Federal court rules of any kind. (For NDTX or EDTX practice, use `texas-federal-civil-litigation`.)
- Texas Rules of Appellate Procedure.
- Texas Rules of Criminal Procedure.
- The Texas Disciplinary Rules of Professional Conduct.
- Texas Business Court special rules beyond what the TRCP includes.

If the user asks for those, say what you have and don't, and suggest where to look.

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `cite-verify`: Cite-Verify: Pre-Filing Citation Gate
- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)

## Other supporting files

- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
