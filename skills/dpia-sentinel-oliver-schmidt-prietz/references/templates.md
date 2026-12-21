# DPIA Document Templates

Word documents are an **export** of the Markdown result (`result-format.md`).
Take every fact, recommendation, stop and open point from the Markdown result;
do not invent a second version in the document. Recommendation words in all
templates: **proceed / proceed with conditions / consult the authority before
starting / redesign or abandon**. Never "approved" or "rejected". The decision
is the controller's and is written as a decision record (who, when, reason for
a deviation).

## Contents
1. Full DPIA Report (own 12-section format)
2. Threshold Justification Memo
3. Executive Summary
4. Art. 36 Consultation Package
5. EDPB 2026 DPIA Report

For .docx generation. Always load the docx skill first (`/mnt/skills/public/docx/SKILL.md` in Claude.ai Projects, or the `docx-processing-anthropic` skill in Claude Code). If no docx skill is available, generate well-formatted Markdown as fallback.

**Generation approach:** Templates 1 (Full DPIA Report) and 5 (EDPB 2026) use template population — unpack a base `.docx`, fill tables/placeholders via OOXML editing, repack. This ensures consistent styling across runs. Templates 2–4 (shorter documents) are generated from scratch using `docx-js`.

**Styling:** A4 (11906 × 16838 DXA). Font: Arial. Risk tables use color-coded cell shading (ShadingType.CLEAR): Low=#E8F5E9, Medium=#FFF8E1, High=#FFF3E0, Very High=#FFEBEE.

---

## 1. Full DPIA Report

**Uses template population.** Base file: `dpia-custom-template-v1.docx`. Population guide: `dpia-custom-population.md`. The template contains all 12 sections with pre-built tables, color-coded risk heat maps, and consistent professional styling. See the population guide for table-by-table fill instructions.

### Structure

**Cover Page**
- "Data Protection Impact Assessment"
- Processing activity name, controller, version, date, classification, reference (DPIA-YYYY-NNN)

**Document Control** — Version table: Version | Date | Author | Changes | Reviewed / decided by (fill it with who reviewed or decided the version; the skill approves nothing)

**Table of Contents** — Auto-generated from headings (requires outlineLevel on heading styles)

**Disclaimer** — "Prepared with AI-assisted guidance (DPIA Sentinel). Not legal advice. Final decisions by individuals identified herein."

**Section 1: Executive Summary**
- 1.1 Processing overview (2-3 paragraphs, plain language)
- 1.2 Key findings (top risks, overall position)
- 1.3 Recommendation: proceed / proceed with conditions / consult the authority before starting / redesign or abandon, with the stops on top (not the controller's decision; see Section 12)
- 1.4 DPO advice summary (date; in favour / with conditions / against, whole or part; none designated)

**Section 2: Threshold Assessment**
- 2.1 Art. 35(3) mandatory triggers — analysis table
- 2.2 Nine-criteria analysis — table: Criterion | Met / not met / unknown | Basis and source (all 9 rows)
- 2.3 National lists (for multi-Member-State processing):
  - Table: State | Why concerned (establishment / data subjects) | List and version checked | Entry reference | Match? | Role: "list of the competent (lead) authority, Art. 55 and 56" or "precaution only"
  - Per-state analysis with specific entry citations
  - States without a file: "not reproduced here", authority named
  - Exemption lists (Art. 35(5)) are not reproduced; where the user relies on one, say "exemption list not checked here" and name the authority's official list
- 2.4 Consolidated threshold conclusion: why an assessment was carried out, which case or entry applies; Art. 35(10) considered

**Section 3: Systematic Description (Art. 35(7)(a))**
- 3.1 Controller information (name, DPO or "no officer designated", EU rep); joint controllers and their agreed responsibilities (Art. 26); approved codes of conduct taken into account (Art. 35(8))
- 3.2 Purposes
- 3.3 Legal basis (Art. 6 + Art. 9 if applicable)
- 3.4 Data categories
- 3.5 Data subjects (including vulnerable groups, approximate numbers)
- 3.6 Data sources
- 3.7 Data flow (collection → storage → processing → sharing → deletion)
- 3.8 Technology and systems
- 3.9 Recipients, processors, sub-processors; what each processor delivers for the assessment (Art. 28(3)(f))
- 3.10 International transfers (mechanisms, supplementary measures)
- 3.11 Retention periods with justification
- 3.12 Data subject rights implementation

**Section 4: Necessity and Proportionality (Art. 35(7)(b))**
- 4.1 Necessity (each data element justified?)
- 4.2 Proportionality (benefit vs. intrusion, less invasive alternatives?)
- 4.3 Legal basis adequacy (LIA balancing test if applicable)
- 4.4 Data minimization
- 4.5 Conclusion

**Section 5: Risk Assessment (Art. 35(7)(c))**
- 5.1 Methodology statement (5×5 matrix, data subject perspective, EDPB-aligned, two risk tracks)
- 5.2 Inherent risk register — table: Risk ID | Track (A/B) | Description | Rights Category | L | S | Score | Modulating Factors | Adjusted Level
- 5.3 Risk heat map (5×5 table with risk IDs in cells, color-coded)

**Section 6: Mitigation Measures (Art. 35(7)(d))**
- 6.1 Measures by risk — table: Risk ID | Risk | Inherent Score | Measures | Type (Tech/Org/Legal) | Implementation Status (Planned/Partial/Implemented) | Residual L | Residual S | Residual Score | Residual Level
- 6.2 Technical measures (detailed descriptions)
- 6.3 Organizational measures
- 6.4 Legal/contractual measures

**Section 7: Residual Risk**
- 7.1 Summary table: Level | Count | Risk IDs
- 7.2 Residual heat map (color-coded)
- 7.3 Residual risk assessment in words: does a high risk remain once the measures are taken into account; the measures it rests on and what each changes; measures not yet in place as conditions before the start
- 7.4 Overall position: the recommendation (four values) and its justification

**Section 8: Art. 36 Prior Consultation** (if applicable)
- Whether consultation is recommended and the basis; residual risks requiring consultation; Art. 36(3) contents (see Template 4)

**Section 9: DPO Advice (Art. 35(2))**
- Officer designated? (if not: "no officer designated")
- Advice and its date: in favour / with conditions / against, whole or part (which part)
- What the controller decided on the advice; if the controller goes ahead against it: written reason and who decided (no veto, no automatism)
- Optional decision: "abandon on the officer's advice" (EDPB explainer para. 49, a consultation text)

**Section 10: Views of Data Subjects (Art. 35(9))**
- Whether views were sought, from whom (data subjects or their representatives); if not, the reason; the findings; where the decision differs from the views, the reasons

**Section 11: Review and Monitoring**
- Legal occasions for a review (duties, Art. 35(11)): a change of the risk, material change of the processing, new technology, incident, change of law
- Proposed review date: twelve months, marked **internal standard, not a legal deadline**; review owner

**Section 12: Decision and Sign-Off**
- Decision record: decision of the controller (open / proceed / proceed with conditions / consult the authority / redesign or abandon), who decided, when, reason for any deviation from the recommendation or the officer's advice
- Table: Role | Name | Signature | Date — rows for DPIA Author, DPO, Processing Owner, IT Security, Senior Management (signing is not an approval by the skill)

**Annexes**
- A: Data flow diagram placeholder
- B: ROPA extract (Art. 30)
- C: Legal basis documentation (LIA, consent records, etc.)
- D: Reference documents (Art. 35 GDPR, WP 248, national lists, relevant EDPB opinions/guidelines)

**Footer (every page):** "[Organization] — DPIA-[Ref] — [Classification] — Page X of Y | Generated with DPIA Sentinel. Not legal advice."

---

## 2. Threshold Justification Memo

Short document (2-3 pages) documenting why a DPIA is NOT required. Essential for Art. 5(2) accountability.

**Structure:**
1. Processing activity description (brief)
2. Controller and jurisdiction(s) — list all relevant: main establishment, other establishments, data subject locations
3. Art. 35(3) mandatory trigger analysis (all three: not met because...)
4. Nine-criteria table (Criterion | Met / not met / unknown | Basis and source)
5. National list check — the list of the competent (lead) authority and, apart and marked as a precaution, a stricter list of another state concerned: SA | List and version | Entry | Match?
6. Art. 35(10) considered: yes / no, and why. Exemption lists (Art. 35(5)) are not reproduced; if the user relies on one, name the authority's official list and say "not checked here"
7. Conclusion: assessment not required, with the written reason (needed when two or more criteria are met); documented per Art. 5(2)
8. The officer's views (WP 248 p. 12) or "no officer designated"; sign-off: prepared by + officer review
9. Review: when the risk changes (Art. 35(11))

---

## 3. Executive Summary (One-Pager)

For board/leadership. 1-2 pages maximum.

**Structure:**
- Processing activity name and reference
- What is being assessed (2-3 sentences, plain language)
- Why DPIA was required
- Key findings: risk counts by level, top 2-3 risks described simply
- Mitigation: top 3 measures in plain language
- Residual risk position
- Recommendation (2-3 sentences)
- DPO opinion (1-2 sentences)
- Required actions: Action | Owner | Deadline (3-5 items)
- Next review date

---

## 4. Art. 36 Consultation Package

Needed when the recommendation is to consult the authority (a high risk remains) or national law requires it (Art. 36(5)). Law, periods and powers: `consultation-art36.md`.

**Structure (Art. 36(3)):**
1. (a) Responsibilities — controller, joint controllers and processors involved, in particular within a group of undertakings (where applicable); name, address, EU representative
2. Reason for the consultation — the residual risks that make it necessary and why they cannot be reduced further
3. (b) Purposes **and means** of the intended processing
4. (c) Measures and safeguards provided to protect the rights and freedoms of data subjects
5. (d) Contact details of the data protection officer (where applicable)
6. (e) The data protection impact assessment itself (the full document, not a summary)
7. Residual risks requiring consultation — table: Risk ID | Description | Residual score (aid only) | Why it cannot be mitigated further
8. (f) Any other information requested by the authority (transfer assessment, processor arrangements, and so on)
9. Attachments list — full assessment, data flow diagram, ROPA extract, contracts

**Note:** the authority gives written advice within up to eight weeks of receipt, extendable by six weeks with notice and reasons within one month; the periods can be suspended while it waits for requested information; it may use any of its Art. 58 powers. Silence is no approval (recital 94).

---

## 5. EDPB 2026 DPIA Report

DPIA report in the EDPB harmonised template format (Sections 0–6). Unlike templates 1–4 which are generated from scratch, this format **populates the EDPB template .docx file** to produce output in the format recognized by all EU supervisory authorities. Note: the template was adopted for public consultation — check for final version updates before treating it as definitive.

### Generation Workflow

1. Read `references/edpb-2026-population.md` for the complete table-by-table population guide
2. Read the docx skill's OOXML editing reference (`ooxml.md`)
3. Unpack `references/edpb-2026-template-v1.docx` using the OOXML unpack script
4. Create Python scripts using the Document library to populate tables and placeholders with assessment data
5. Repack using the OOXML pack script

The population guide maps all 35 tables and 13 placeholder patterns to assessment phases and provides OOXML code patterns for each operation type (Fill Cells, Add Rows, Fill Narrative, Mark Decision).

### Structure

See `references/edpb-2026-template.md` for the complete field-by-field specification:

- **Section 0** — Overview: controllers, processors, processing name, planning, DPIA technical sheet
- **Section 1** — Systematic Description: personal data, purposes, lifecycle, assets, codes of conduct
- **Section 2** — Analysis: legal basis, minimisation, five compliance measure buckets with implementation status
- **Section 3** — Necessity and Proportionality: inherent-by-design impacts, necessity test, proportionality balancing
- **Section 4** — Risk Assessment and Management: operational threats, method declaration, inherent risk table, additional measures, residual risk, implementation plan
- **Section 5** — Interested Parties: DPO advice, data subjects' views
- **Section 6** — Conclusion: the template's own four outcomes. These are the EDPB's words in a consultation text. Mark an outcome only when the controller has decided; map the recommendation as in `edpb-2026-population.md` (table 33). Do not use the template's outcome words in the Markdown result or in your own sentences.

### Formatting

The EDPB 2026 template's formatting (headers, footers, EDPB branding, table styles) — adopted for public consultation; check for final version updates — is preserved by the population approach. Risk-level cell shading follows the same color scheme: Low=#E8F5E9, Medium=#FFF8E1, High=#FFF3E0, Very High=#FFEBEE. Implementation status badges: Planned=grey, Partially=yellow, Implemented=green.

### Relationship to Full DPIA Report (Template 1)

The EDPB 2026 format and the custom 12-section format contain the same assessment data, structured differently. The EDPB format follows the harmonised structure recognizable by all EU SAs, per the EDPB 2026 template (adopted for public consultation — check for final version). The custom format includes additional features (threshold assessment section, national list analysis, risk heat maps) not part of the EDPB template but useful for comprehensive documentation. Users choose the format at document generation time.
