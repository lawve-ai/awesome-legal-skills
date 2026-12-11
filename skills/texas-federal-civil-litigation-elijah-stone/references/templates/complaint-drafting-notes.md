# Complaint — Section-by-Section Drafting Notes

## Contents

- [Pre-draft confirmation](#pre-draft-confirmation)
- [Caption notes](#caption-notes)
- [Parties — citizenship deep dive](#parties--citizenship-deep-dive)
- [Jurisdiction paragraph](#jurisdiction-paragraph)
- [Factual background](#factual-background)
- [Causes-of-action sections — claim-specific notes](#causes-of-action-sections--claim-specific-notes)
- [Damages section](#damages-section)
- [Jury demand](#jury-demand)
- [Prayer](#prayer)
- [Signature block](#signature-block)
- [Word formatting conventions for the .docx draft](#word-formatting-conventions-for-the-docx-draft)
- [Final pre-filing checklist](#final-pre-filing-checklist)


Companion to `references/templates/complaint.md`. Use both together.

## Pre-draft confirmation

Before drafting any complaint, confirm with the user (or extract from the case file):

| Item | Why it matters |
|---|---|
| District and division | Caption format; assigned judge often follows the division; courthouse for any in-person filings |
| Plaintiff identity | Name, principal address, citizenship for diversity; for an entity, state of organization and PPB |
| Defendant identity | Name as commonly used + legal name; principal address; citizenship; registered agent for service |
| Basis of jurisdiction | Federal question (28 U.S.C. § 1331) or diversity (§ 1332); for diversity, amount-in-controversy facts |
| Operative contract / event | Dates, identifiers, attached as exhibit if available |
| Causes of action | Each by name; flag federal vs. state-law for Erie purposes |
| Relief sought | Money damages, declaratory, injunctive, statutory penalties, attorney's fees, jury demand y/n |
| Statutory pre-suit notice | DTPA § 17.505; some other statutes; if not yet given, identify and address |
| Limitations | Compute the deadline for each claim; flag anything close |

If any item is unknown, ask before drafting. Drafting around the wrong assumptions (e.g., pleading diversity for non-diverse parties) is worse than asking.

## Caption notes

- Captions in EDTX use "§" between party names by long Texas practice; ")" is also accepted. EDTX CV-4(c) requires accurate capitalization and spacing of party names.
- "Civil Action No. ___" is left blank for the clerk to assign.
- "JURY TRIAL DEMANDED" goes flush right with the case-number block when demanded. EDTX CV-38(a).
- Document title goes centered beneath the caption: "PLAINTIFF'S ORIGINAL COMPLAINT" — never "Petition" (state-court term).

## Parties — citizenship deep dive

For diversity (28 U.S.C. § 1332):

- **Individual:** citizen of the state of domicile (where the person resides with intent to remain). Plead the state.
- **Corporation:** citizen of (1) the state(s) of incorporation and (2) the state of its principal place of business — the "nerve center" under *Hertz Corp. v. Friend*, 559 U.S. 77 (2010). Plead both.
- **LLC, LP, partnership:** citizen of every state of which any member or partner is a citizen. *Harvey v. Grey Wolf Drilling Co.*, 542 F.3d 1077, 1080 (5th Cir. 2008). For tiered structures, trace every layer.
- **Trust:** depends on the type — a traditional trust takes the citizenship of its trustee; a "business trust" may be treated like an unincorporated entity. *Americold Realty Tr. v. ConAgra Foods, Inc.*, 577 U.S. 378 (2016).
- **Insurance carrier in a "direct action":** 28 U.S.C. § 1332(c)(1) gives the carrier the citizenship of its insured if the action is a direct action against the carrier on a third-party liability policy and the carrier's insured is not joined. This rarely applies in Texas first-party suits but is a trap.

Service of process — Fed. R. Civ. P. 4. For a Texas corporation, service on its registered agent is most common; identify the agent and the agent's address. For a foreign corporation served via the Texas long-arm statute, plead service through the Secretary of State and the foreign defendant's last known address.

## Jurisdiction paragraph

For diversity:
> "This Court has subject-matter jurisdiction over this action under 28 U.S.C. § 1332(a)(1) because there is complete diversity of citizenship between Plaintiff and Defendant and the amount in controversy exceeds $75,000, exclusive of interest and costs."

For federal question with supplemental state-law claims:
> "This Court has subject-matter jurisdiction under 28 U.S.C. § 1331 because Plaintiff's claims arise under [federal statute]. The Court has supplemental jurisdiction under 28 U.S.C. § 1367(a) over the related state-law claims."

Personal jurisdiction is sometimes pleaded explicitly (especially against out-of-state defendants), sometimes not. Best practice: include a short paragraph confirming personal jurisdiction.

Venue — 28 U.S.C. § 1391(b). For NDTX/EDTX, the divisional structure is in 28 U.S.C. § 124. Cite the divisional subsection if the venue paragraph identifies the division.

## Factual background

- Chronological. Each paragraph one fact or one tight cluster of facts.
- Plead enough that, taken as true, every element of every claim is plausible (*Twombly*/*Iqbal*).
- Avoid argument and legal conclusions in this section — those go in the cause-of-action sections.
- Numbered consecutively from the top of the complaint.
- Quote operative contract provisions or attach as exhibits and incorporate by reference.

## Causes-of-action sections — claim-specific notes

### Breach of contract
- Plead each of the four elements (existence, performance, breach, damages — see `references/elements-texas-claims.md`).
- Quote the contract provisions that were breached.
- For an insurance breach-of-contract claim, attach the policy as an exhibit if available; if not, plead the relevant provisions verbatim.
- Plead damages categorically (the unpaid policy benefit, consequential damages, attorney's fees under Tex. Civ. Prac. & Rem. Code § 38.001).

### Common-law bad faith (first-party insurance)
- Plead the *Aranda* / *Giles* elements: insurer-insured relationship; denial or delay; no reasonable basis; insurer's knowledge.
- The "no reasonable basis" element is fact-intensive. Plead what was wrong with the insurer's reasoning: ignored its own adjuster, retained a results-oriented engineer, applied a non-existent exclusion, refused to investigate, etc.
- *Menchaca* clarified that bad-faith damages can be policy benefits when the bad-faith conduct caused loss of the benefit; plead both the benefit-loss and any "independent injury" if any (e.g., emotional distress, consequential business loss).

### Texas Insurance Code Chapter 541
- Identify which subdivisions of § 541.060(a) were violated (laundry list — pick the ones that fit the facts).
- Plead "knowing" violations to support trebled damages under § 541.152(b).
- The Chapter 541 claim may be paired with a DTPA claim via § 541.151 — same conduct, two statutory bases, overlapping remedies.

### Texas Insurance Code Chapter 542 (Prompt Payment)
- Plead the timeline: claim submitted, deadlines under §§ 542.055–542.058, days late.
- Plead the 18% interest claim explicitly.
- This claim is typically pleaded alongside Chapter 541.

### DTPA
- Plead consumer status with specificity (insurance is "services" — *Aetna Cas. & Sur. Co. v. Marshall*, 724 S.W.2d 770 (Tex. 1987)).
- Plead the specific § 17.46(b) subdivision(s) violated, with facts.
- For an insurance matter, also plead the § 541.151 tie-in.
- Plead pre-suit notice under § 17.505 (date sent, contents).
- Plead "knowing" / "intentional" conduct if pursuing multiplier damages.

### Negligence
- Plead duty, breach, proximate cause, damages.
- For premises liability, gross negligence, professional negligence, and other variants, the elements are different — consult Texas PJC chapter 4 for the specific charge.

### Title VII / federal-question employment claims
- Allege EEOC charge filing, right-to-sue, and timely suit.
- Plead the prima facie case under McDonnell Douglas (or direct evidence if available).

## Damages section

Itemize in subparagraphs (a), (b), (c), etc. The categories should mirror what the jury will be asked to award — by working backward from the jury charge, the damages section becomes a roadmap to verdict.

Common categories for an insurance bad-faith / DTPA case:
- Unpaid policy benefits.
- Consequential damages (business interruption, alternate housing, etc.).
- Statutory 18% interest on the claim under Tex. Ins. Code § 542.060.
- Mental anguish damages on the bad-faith and DTPA claims.
- Exemplary damages on knowing or intentional bad-faith conduct.
- Up to treble damages under Tex. Ins. Code § 541.152(b) and Tex. Bus. & Com. Code § 17.50(b)(1) on knowing conduct.
- Attorney's fees under Tex. Civ. Prac. & Rem. Code § 38.001 (contract), Tex. Ins. Code § 541.152(a)(1), Tex. Bus. & Com. Code § 17.50(d).
- Court costs and pre-/post-judgment interest.

## Jury demand

Federal Rule 38(b)(1): demand within 14 days after the last pleading directed to the issue. To avoid waiver, demand in the complaint. EDTX CV-38(a) encourages a separate-document jury demand or a "JURY" notation at the top of the caption page.

## Prayer

Mirror the damages section in itemized form, plus the catch-all "such other and further relief … to which Plaintiff may show itself justly entitled."

## Signature block

Required elements (NDTX LR 11.1; EDTX CV-11(b)(1)(A)–(E)):
- Attorney's name
- State bar number
- Office address (no PO boxes for the firm)
- Telephone
- Facsimile
- Email

Use "/s/ Name" for electronic signature. The Filing User's CM/ECF login serves as the actual signature.

For the bundled signature block uses [ATTORNEY NAME] / [FIRM NAME] placeholders — fill them in for the signing attorney.

## Word formatting conventions for the .docx draft

When the deliverable is a `.docx`, build it from the firm's named styles — never from direct
formatting — using the `docx` skill with `skills/style-and-citation/assets/bearstone-docx-styles.js`
(`styles: bs.styles({ profile: 'filing' })`, `numbering: bs.numbering()`, a `style:` on every
`Paragraph`, `bs.finalize()` on the packed bytes). The definitions, the Word steps for a person,
and the edit path for an existing file are in
`skills/style-and-citation/references/word-styles.md`. The result satisfies EDTX CV-10(a)(4)–(5)
and NDTX LR 10.1 / 7.2(a): double-spaced body, 8.5" × 11" white paper, and a typeface — Montserrat
13 pt — above the 12-point minimum. **Do not switch a filing to Times New Roman 12;** the rules set
a floor, not a face.

**Page setup** — US Letter (12240 × 15840 DXA), 1-inch margins (`bs.sectionProperties()`).

**Which style each paragraph of the complaint carries**

| Paragraph | Style |
|---|---|
| "IN THE UNITED STATES DISTRICT COURT" / "FOR THE … DISTRICT OF TEXAS" / "… DIVISION" | `Court Heading` (three paragraphs; the style keeps them tight) |
| Caption: party names, blank lines, "v." | `Case Caption` |
| Caption: "Plaintiff," / "Defendant." | `Case Caption` + `Emphasis` on the word |
| Caption: § column, one per line | `Case Caption` |
| Caption: "Civil Action No. ___________", "JURY TRIAL DEMANDED" | `Case Caption Court` (right-aligned) |
| "PLAINTIFF'S ORIGINAL COMPLAINT" | `Doc Title` |
| "TO THE HONORABLE UNITED STATES DISTRICT JUDGE:" | `Salutation` |
| Opening paragraph and any unnumbered prose (the WHEREFORE sentence) | `Body Text` |
| Section headings — "I. Nature of the Action" … "IX. Prayer for Relief" (numeral typed; style capitalizes and centers) | `Heading 1` |
| Count headings — "Count One — Breach of Contract" (typed; bold italic) | `Heading 2` |
| Numbered allegations | `Body Numbered` — the number comes from the style, continuously through the complaint |
| Lettered subparagraphs (damages categories, prayer items) | `Body Lettered` — letter from the style, restarts under each numbered paragraph |
| Quotation over fifty words | `Block Quote` |
| "Dated: … <Tab> Respectfully submitted," | `Closing` |
| Signature block lines | `Signature Block` (firm name in `Firm Name`); role line `Signature Role` |
| Footer | `Footer` — document title left, "Page N" right |

**Caption table** — `bs.captionTable(left, right)`: parties (4590 DXA) | § (360) | case number
(4400), fixed layout, no borders except a hairline along the bottom, single-spaced inside cells.
The gap between party blocks is an empty `Case Caption` line.

**Common pitfalls**
- Never set `font`, `size`, `bold`, `italics`, `spacing`, `indent` or `alignment` on a `TextRun`
  or `Paragraph` — the style carries it, and `style-audit.py` flags anything set directly.
- Never type "1." or "a." at the start of an allegation; apply `Body Numbered` / `Body Lettered`.
- Never use `\n` inside a docx-js TextRun — every line is its own Paragraph.
- Always call `bs.finalize()`; without it the numbering levels are not linked to their styles and
  headings are followed by `Normal` instead of `Body Text`.
- Always set the page size explicitly — docx-js defaults to A4, not US Letter (`bs.sectionProperties()` does).
- For the section-symbol column, use the literal "§" character; `bs.captionTable()` does.

The reference script implementing these conventions is `scripts/complaint-generator.js`. Adapt
it with case-specific facts; run `python3 skills/style-and-citation/scripts/style-audit.py` on the
output before delivering.

## Final pre-filing checklist

- [ ] Caption matches EDTX CV-4 / NDTX LR 10.1 form requirements
- [ ] Jurisdiction, venue, conditions-precedent paragraphs all present
- [ ] Every claim has its elements pleaded with factual specificity (Twombly/Iqbal)
- [ ] Pre-suit notice pleaded if required by the claim type (DTPA § 17.505, etc.)
- [ ] Statute of limitations satisfied for every claim
- [ ] Damages section itemizes every category sought
- [ ] Jury demand under Fed. R. Civ. P. 38(b) if jury is wanted
- [ ] Prayer mirrors damages categorically
- [ ] Signature block is complete (NDTX LR 11.1 / EDTX CV-11(b)(1))
- [ ] All bracketed drafting notes stripped from the document
- [ ] Correctly numbered paragraphs throughout (numbered by `Body Numbered`, not typed)
- [ ] `style-audit.py` reports CLEAN — a house style on every paragraph, no direct formatting
- [ ] JS 44 civil cover sheet prepared (see civil-cover-sheet-notes.md)
- [ ] AO 440 summons prepared for each defendant (see summons-notes.md)
