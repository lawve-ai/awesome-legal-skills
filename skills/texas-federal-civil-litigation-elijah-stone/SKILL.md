---
name: "texas-federal-civil-litigation"
description: "Answers civil procedure questions for the Northern and Eastern Districts of Texas from the bundled federal rules, local rules and Fifth Circuit pattern jury instructions, and drafts federal complaints, subpoenas and protective orders, including a .docx complaint generator. Use for FRCP or FRE questions, NDTX or EDTX local rules, removal, scheduling, or federal pleading in Texas. Federal court only; for Texas state court use texas-civil-litigation, and for discovery requests use written-discovery."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Texas Federal Civil Litigation (NDTX & EDTX)

This skill is the drafting workbench and rule reference for civil cases pending in the U.S. District Courts for the Northern District of Texas and the Eastern District of Texas. It bundles current rule text, structured summaries, drafting templates, and element checklists keyed to the jury charge that will ultimately be submitted to the jury.

**Strict scope.** Federal civil practice in NDTX and EDTX. Not state court. Not the Western or Southern Districts of Texas. Not appellate practice in the Fifth Circuit. Not bankruptcy. Not criminal. If asked about any of those, decline and point the user elsewhere — do not extrapolate.

**Companion skill.** For matters pending in Texas state court — district court, county court, justice court, or the Texas Business Court — use the `texas-civil-litigation` skill instead. The two skills do not overlap.

## Requirements

- The federal rules, local rules and pattern jury instructions are bundled.
- Node.js 18 or later with the docx and jszip packages (`npm install docx jszip`) for `scripts/complaint-generator.js`.

## What's bundled

Load `references/whats-bundled.md` when you need to know which rule texts, indexes and templates this skill carries.

## When to use this skill

Trigger this skill whenever the user:
- Asks to draft any pleading, motion, brief, discovery instrument, or other paper for filing in NDTX or EDTX.
- Names a specific FRCP rule, FRE rule, NDTX local rule, or EDTX local rule.
- References a Fifth Circuit pattern jury instruction or PJI section number (e.g., "PJI 11.1", "5th Cir. PJI § 10.5").
- Asks about federal pleading standards, federal discovery, federal motion practice, federal trial practice, federal evidentiary issues, or federal post-trial practice in either district.
- Asks for procedural or evidentiary strategy in a case pending in either district.
- Mentions one of the EDTX divisions (Sherman, Marshall, Tyler, Texarkana, Beaumont, Lufkin) or NDTX divisions (Dallas, Fort Worth, Amarillo, Lubbock, Abilene, San Angelo, Wichita Falls).
- Asks how to fill out the JS 44 civil cover sheet, AO 440 summons, AO 88A subpoena to testify at a deposition, or AO 88B subpoena to produce documents.
- Asks about EDTX case-opening or e-filing mechanics (Pay.gov, divisional clerk emails, IFP, the 24-hour rule under CV-4).

If a request straddles state and federal practice (e.g., removal, *Erie* questions, certified questions to the Texas Supreme Court), use this skill for the federal-side rules and consult `texas-civil-litigation` for the state-side rules.

## Workflow for rule-lookup questions

Do not read the full bundled rule texts up front — they total ~26,000 lines. Look up only what's needed.

### Step 1 — Identify which rulebook applies

- **FRCP**: user said "Rule 8," "Rule 12," "Rule 26," "Rule 56," etc. without a local-rule prefix. Use `references/frcp-index.md` → `references/texts/frcp.txt`.
- **FRE**: user said "Fed. R. Evid.," "Rule 401," "Rule 702," "hearsay," "Daubert," etc. Use `references/fre-index.md` → `references/texts/fre.txt`.
- **NDTX local rules**: user said "LR," "LR 7.1," "Local Rule 7.2," "NDTX Rule," etc. Use `references/ndtx-index.md` → `references/texts/ndtx-local.txt`.
- **EDTX local rules**: user said "CV-7," "CV-26," "Local Rule CV-X," "EDTX Local Rule," "P.R. [n-n]," etc. Use `references/edtx-index.md` → `references/texts/edtx-local.txt`. (For a high-level narrative summary, `references/edtx-civil-summary.md` is also available.)
- **Fifth Circuit Pattern Jury Instructions**: user said "PJI," "pattern jury instruction," "5th Cir. PJI § 11.1," or named a federal cause of action where you need element-by-element guidance. Use `references/fifth-cir-pji-index.md` → `references/texts/fifth-cir-pji.txt`.
- **EDTX case-opening / e-filing**: user asked about how to open a case in CM/ECF, the 24-hour rule, IFP procedure, divisional clerk emails. Use `references/attorney-guide-opening-case-edtx.md`.

If the user named the topic without a rule number, start with `references/topic-index.md`.

### Step 2 — Pull the rule text

Each index gives a line offset into the corresponding text file. Read with the `view` tool using `view_range`. Typical lengths: FRCP rule 30–150 lines; FRE rule 5–80 lines; NDTX/EDTX local rule 10–100 lines; PJI section 50–500 lines (instructions tend to run long because they include committee notes and supporting authorities).

Form-feed characters (`\f`) appear at page boundaries in the extracted text — ignore them when quoting.

### Step 3 — Answer with citation

Quote the controlling language. Cite using the conventions in `references/citation-style.md`. If a rule cross-references another rule, pull the cross-referenced rule too — do not assume your memory of it is current.

### Step 4 — Note effective dates and amendment history

| Rule set | Version bundled |
|---|---|
| FRCP | Dec. 1, 2024 |
| FRE | Dec. 1, 2024 |
| NDTX Local Civil Rules | Sept. 2, 2025 |
| EDTX Local Civil Rules | Feb. 9, 2026 (General Order 26-02) |
| 5th Cir. Pattern Jury Instructions (Civil) | 2020 (revisions through June 2020) |
| EDTX Attorney Guide | Dec. 1, 2025 |

If the case at issue was filed before any of these effective dates, flag that the prior version may control for some procedural points. The 5th Cir. PJI in particular is from 2020 — cite-check supporting authority in any instruction against current law before relying on it at trial, especially in qualified-immunity, Title VII supervisor-harassment, and mixed-motive contexts.

## Workflow for drafting

When the user asks to draft a complaint, motion, brief, discovery instrument, or other paper:

### Step 1 — Confirm the operative facts

Before drafting, confirm:
1. **District and division** (e.g., NDTX-Fort Worth, EDTX-Sherman). The division determines the divisional clerk's office, often the assigned judge, and certain captioning conventions.
2. **Parties** — citizenship for diversity, principal place of business for entities. (Diversity citizenship is determined under 28 U.S.C. § 1332(a) and (c)(1); for an LLC, citizenship of every member must be alleged — *Harvey v. Grey Wolf Drilling Co.*, 542 F.3d 1077, 1080 (5th Cir. 2008).)
3. **Basis of jurisdiction** — federal question (28 U.S.C. § 1331) or diversity (28 U.S.C. § 1332)? If diversity, plead amount in controversy exceeding $75,000.
4. **Venue** — usually 28 U.S.C. § 1391(b). For NDTX/EDTX, identify the division under 28 U.S.C. § 124.
5. **Causes of action** — list every claim. For each, identify whether it is federal or state-law, and identify the elements (see below).
6. **Relief sought** — actual damages, exemplary, statutory penalties, attorney's fees, declaratory, injunctive, etc.

### Step 2 — Drive the drafting from the jury charge

A trial lawyer's pleading should be built backward from the jury charge — every cause-of-action paragraph should plead facts that satisfy each element the jury will be asked to find.

For each claim:
1. Identify the source of elements:
   - **Federal claims** (Title VII, ADA, ADEA, FELA, Jones Act, FLSA, civil rights / § 1983, securities (Rule 10b-5), tax refund, etc.) → 5th Cir. Pattern Jury Instructions (Civil), now bundled. Use `references/fifth-cir-pji-index.md` to find the section, then `view` `references/texts/fifth-cir-pji.txt` at the line offset. Note: Chapter 6 (Antitrust), Chapter 8 (RICO), and Chapter 9 (Patent Infringement) are placeholders or deleted in the 5th Cir. PJI — for those claims, use the ABA Antitrust model instructions, the Third or Eleventh Circuit RICO instructions, or the Federal Circuit Bar Association model patent instructions, respectively.
   - **Texas state-law claims** (breach of contract, common-law bad faith, DTPA, Insurance Code Ch. 541/542, negligence, fraud, etc.) → Texas Pattern Jury Charges (PJC) by analogy. The 5th Cir. PJI does NOT contain charges for ordinary Texas state-law tort/contract/DTPA claims. The PJC is copyrighted and not bundled — use `references/elements-texas-claims.md` for curated element checklists keyed to the most common Texas claim types and supporting Texas Supreme Court authority.
2. Map each element to a paragraph of factual allegations in the complaint.
3. In the cause-of-action header, cite the controlling element source (Texas PJC chapter, 5th Cir. PJI section with line offset, or controlling case).

### Step 3 — Use the appropriate template

| User asks for | Template |
|---|---|
| Complaint (represented party) | `references/templates/complaint.md` and `references/templates/complaint-drafting-notes.md` |
| Complaint (pro se / self-represented) | Pick from `templates/pro-se-models/` based on claim type — Form 1 generic, Form 2 injunction, Form 3 breach of contract, Form 4 negligence; start with the README |
| Sanity-checking minimum complaint content | `references/templates/pro-se-models/form-1-civil-complaint.md` plus the README's comparison table |
| Civil cover sheet | `references/templates/civil-cover-sheet-notes.md`; verbatim form + AOUSC instructions at `assets/templates/form-texts/js-44-civil-cover-sheet.txt` |
| Summons | `references/templates/summons-notes.md`; verbatim form at `assets/templates/form-texts/ao-440-summons.txt` |
| Subpoena to testify at deposition | `references/templates/subpoena-deposition-notes.md`; verbatim form (including Rule 45(c)–(g) excerpts) at `assets/templates/form-texts/ao-88a-deposition-subpoena.txt` |
| Subpoena to produce documents | `references/templates/subpoena-documents-notes.md`; verbatim form (including Rule 45(c)–(g) excerpts) at `assets/templates/form-texts/ao-88b-documents-subpoena.txt` |
| Subpoena combining both | Use both subpoena notes; AO 88A and AO 88B can be served in tandem |
| Protective order (and agreed motion for entry) | `references/templates/protective-order.md`; ready-to-edit Word file at `assets/templates/model-protective-order.docx` |
| Quoting Rule 45 protections (e.g., motion to quash) | `assets/templates/form-texts/ao-88a-deposition-subpoena.txt` or `assets/templates/form-texts/ao-88b-documents-subpoena.txt` page 3 — verbatim Rule 45(c)–(g) text as it appeared on the served subpoena |

For protective orders and the agreed motion for entry, use `references/templates/protective-order.md`. For other motions, briefs, answers, and discovery requests, no specific template is bundled yet. Draft from FRCP (Rules 7, 8, 9, 11) and the relevant local rules (NDTX LR 7, EDTX CV-7), and obey the page limits (NDTX LR 7.2(c) and EDTX CV-7(a)).

### Step 4 — Output format

Default to producing a Word `.docx` file using the `docx` skill, if your environment has it. Read that skill before generating.

**House style (mandatory).** Before generating any deliverable, read `references/bearstone-style-guide.md` and apply it: Montserrat 13 pt in every document, court filings included (the local rules' 12-point minimum is a floor, not a face — never Times New Roman); a named Word style on every paragraph (`Heading 1`, `Heading 2`, `Body Numbered`, `Signature Block` …) with no direct formatting; paragraph numbers from the `Body Numbered` style, never typed; double-spaced body in a filing, 1.5 in a letter. Generate with the style-and-citation skill's bearstone docx styles file (`scripts/complaint-generator.js` shows how) and check with the style-and-citation skill's style audit file. Court rules, judge-specific requirements, and official forms override the house style where they conflict. Montserrat adopted July 6, 2026 (managing attorney); style set fixed from the exemplar petition September 25, 2026; applies across all cases.

Captioning convention for the federal complaint:
- Court line: "UNITED STATES DISTRICT COURT" / "FOR THE [Northern/Eastern] DISTRICT OF TEXAS" / "[Division] DIVISION"
- Style: parties on the left, "§" or ")" column in the middle (most attorneys use "§" by Texas convention; the EDTX clerk's office accepts either), case number on the right ("Civil Action No. ___ ")
- Document title beneath the caption (e.g., "PLAINTIFF'S ORIGINAL COMPLAINT")
- "JURY DEMAND" or "JURY TRIAL DEMANDED" prominent at the top right of the caption page when a jury is demanded (encouraged by EDTX CV-38(a)).

### Step 5 — Pre-filing checklist

Before delivering a draft:
- Caption matches required form (FRCP 10(a); EDTX CV-10 and CV-38(a); NDTX LR 10.1).
- Signature block has every element required by NDTX LR 11.1 / EDTX CV-11(b)(1): name, state bar number, address, telephone, fax, email.
- Every factual allegation supports an element of a claim.
- Every claim has its elements pleaded.
- Jury demand pleaded under FRCP 38(b) if jury trial is wanted.
- Prayer for relief covers every category of damages sought (actual, exemplary, statutory penalties, attorney's fees, costs, pre- and post-judgment interest, declaratory, injunctive).
- Civil cover sheet (JS 44) prepared.
- Summons (AO 440) prepared if service is not waived.

## Drafting a federal complaint — quick reference

The complaint shell at `references/templates/complaint.md` follows this structure:

1. Caption (court, division, parties, case number, document title, jury demand)
2. Introduction (1-paragraph nature of the action)
3. Parties (identification, citizenship for diversity)
4. Jurisdiction (28 U.S.C. § 1331 or § 1332; if diversity, amount-in-controversy allegation)
5. Venue (28 U.S.C. § 1391(b))
6. Conditions Precedent (FRCP 9(c) — "all conditions precedent have occurred or have been performed")
7. Factual Background
8. Causes of Action (one numbered count per claim, each with elements satisfied)
9. Damages
10. Conditions Precedent / Statutory Notice (if claim type requires, e.g., DTPA § 17.505)
11. Jury Demand (FRCP 38(b))
12. Prayer for Relief
13. Signature block (NDTX LR 11.1 / EDTX CV-11(b)(1))

See `references/templates/complaint-drafting-notes.md` for section-by-section guidance, alternates for entity vs. individual parties, and worked examples for common claim types (breach of contract, common-law bad faith, Texas Insurance Code Chapter 541 / 542, DTPA, negligence, fraud, Title VII, FLSA, § 1983).

## Citation style

Use the forms set out in `references/citation-style.md`. Quick reference:
- FRCP: *Fed. R. Civ. P.* 12(b)(6).
- FRE: *Fed. R. Evid.* 803(6).
- NDTX local rules: *N.D. Tex. Loc. Civ. R.* 7.2(c). (Some practitioners abbreviate to "N.D. Tex. L.R. 7.2(c)" — both are accepted.)
- EDTX local rules: *E.D. Tex. Loc. Civ. R.* CV-7(a). (Some practitioners write "E.D. Tex. L.R. CV-7(a)" or simply "Local Rule CV-7(a)" — all accepted.)
- 28 U.S.C. § 1332(a)(1).
- *Bell Atl. Corp. v. Twombly*, 550 U.S. 544, 570 (2007).

## Gotchas: common pitfalls
- **State vs. federal pleading**: Texas state-court "fair notice" pleading (TRCP 47) is more lenient than federal "plausibility" pleading under *Twombly*/*Iqbal*. A petition that survives in state court may be vulnerable to a 12(b)(6) motion in federal court. Always re-plead with element-level factual specificity when drafting for federal court.
- **LLC citizenship in diversity**: An LLC is a citizen of every state of which any of its members is a citizen. Trace through any tiered LLC structure. *Harvey v. Grey Wolf Drilling Co.*, 542 F.3d 1077, 1080 (5th Cir. 2008).
- **Amount in controversy**: For diversity, plead "more than $75,000, exclusive of interest and costs" — not "$75,000 or more."
- **Insurance carrier citizenship**: 28 U.S.C. § 1332(c)(1) gives an insurer in a "direct action" the citizenship of its insured. This rarely matters in Texas first-party insurance suits but is a trap in third-party direct-action contexts.
- **Conditions precedent**: FRCP 9(c) lets you plead generally that all conditions precedent have occurred or been performed. Use this language.
- **Jury demand timing**: FRCP 38(b)(1) — within 14 days after the last pleading directed to the issue. To avoid waiver, demand a jury in the complaint and re-demand if a defendant's answer raises new issues.
- **Page limits**: EDTX CV-7(a)(1) caps dispositive motions at 30 pages, non-dispositive at 15 pages. NDTX LR 7.2(c) caps briefs at 25 pages (motion + brief combined; longer briefs require leave). Replies on dispositive motions: 10 pages 

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `style-and-citation`: Litigation House Style & Word Styles System
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)

## Other supporting files

- Starting files and data: copy, do not edit in place: `assets/templates/pro-se-models/form-1-civil-complaint-RAW.txt`, `assets/templates/pro-se-models/form-2-injunction-complaint-RAW.txt`, `assets/templates/pro-se-models/form-3-breach-contract-RAW.txt`, `assets/templates/pro-se-models/form-4-negligence-RAW.txt`.
- Topic references: load the one whose topic the task needs: `references/ndtx-index.json`.
- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.
- Document templates: load the one you are drafting from: `references/templates/form-texts/README.md`, `references/templates/pro-se-models/README.md`, `references/templates/pro-se-models/form-2-injunction.md`, `references/templates/pro-se-models/form-3-breach-of-contract.md`, `references/templates/pro-se-models/form-4-negligence.md`.
- Full rule or statute text: search for the exact provision, never load whole: `references/texts/edtx-attorney-guide.txt`.
- Read only, never run: the style module the generator scripts load: `scripts/bearstone-docx-styles.js`.
