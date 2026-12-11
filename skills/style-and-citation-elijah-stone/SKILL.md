---
name: "style-and-citation"
description: "Applies a litigation house style to court filings and correspondence: a named Word style on every paragraph (with a pleading template, a .docx generator module and an audit script), Bluebook citation form with Texas Greenbook conventions, and format and length rules for Texas state courts and the Northern and Eastern Districts of Texas. Use when formatting, style-checking or cite-checking a document, generating a .docx, or answering citation-form or page-limit questions. Checks form, not whether a case is good law; use cite-verify for that."
license: "cc-by-4.0"
metadata:
  author: "Bearstone Law, PLLC"
  license: "cc-by-4.0"
  version: "2026-11-06"
---

# Bearstone Law — Style & Citation

The single source of truth for how the firm's written work looks and how it cites. Every document
that leaves the office follows this guide. Where a court rule conflicts with house style, **the
court rule wins** — always, and without exception (see *Precedence*, below).

## Requirements

- Python 3.9 or later for `scripts/style-audit.py` (standard library only).
- Node.js 18 or later with the docx and jszip packages (`npm install docx jszip`) for `scripts/bearstone-docx-styles.js` and `scripts/build-pleading-template.js`.
- Microsoft Word or a compatible editor to open the template.

## Gotchas: the three non-negotiables
1. **The Protagonist Rule.** Never cite a case whose outcome runs against the position being argued.
   Full test and its one exception in `references/protagonist-rule.md`. This is the firm's signature
   discipline and the most common way a brief quietly undermines itself.
2. **Word styles, never direct formatting.** Every paragraph carries one of the firm's named styles
   (`Heading 1`, `Body Numbered`, `Signature Block` …) and the look lives in the style, never on the
   text. The template, the docx-js module and the audit script are in `assets/` and `scripts/`;
   the definitions are in `references/word-styles.md`.
3. **Verify before citing.** Every authority is confirmed through midpage before it appears in a
   document — statutes and rules with `Midpage:analyzeLaw`, cases and their verbatim quotations with `Midpage:analyzeCaseDocument`. Unverifiable authority does not go in the document.

## Precedence — resolve every conflict in this order

1. **The court's own rules and the judge's standing order.** Local rules and judge-specific
   requirements override everything below.
2. **Applicable procedural rules** (TRCP / TRAP for Texas state; FRCP with NDTX or EDTX local rules).
3. **This guide** (house style).
4. **Personal preference of the drafter.**

State the conflict rather than silently resolving it: if house style says one thing and the local
rule another, follow the rule and note the deviation in the delivery message. Read the rule
literally before deciding there is a conflict: a "12-point minimum" is satisfied by 13-point
Montserrat, so there is no conflict and the typeface does not change.

## The Protagonist Rule (summary)

A case is favorable — and therefore citable in support — only if, **substituting our client for the
protagonist of the court's analysis, our client wins.** Not "the case contains helpful language."
Not "the standard is stated correctly." The *outcome* must run our way.

- Opposing a motion to dismiss? Cite cases **denying** dismissal. A case granting dismissal on
  distinguishable facts is still a case where the movant won — it teaches the court to grant.
- Moving for summary judgment? Cite cases **granting** it on comparable facts.
- Seeking remand? Cite cases **remanding**, not cases finding jurisdiction proper on other grounds.

**The one exception:** authority the opposing party cited first. Once they have put a case in play,
we may engage it — to distinguish it, to show it actually helps us, or to confine it to its facts.
We never introduce adverse authority for them.

**This is not license to hide binding adverse authority.** Tex. Disciplinary R. Prof'l Conduct 3.03
and Fed. R. Civ. P. 11 impose real candor duties, and controlling adverse authority in the
jurisdiction that opposing counsel has not disclosed must be dealt with. The rule governs which
cases we cite *in support*; the candor analysis is separate and is in the reference file.

## House style — the look

| Element | Definition |
|---|---|
| Typeface, every document, filings included | **Montserrat 13 pt** |
| Section headings (`Heading 1`) | Montserrat Bold, capitals, centered |
| Sub-headings and count headings (`Heading 2`) | Montserrat Bold Italic, justified, sentence-style |
| Document title, cause number, federal court lines | Montserrat Black, centered |
| Caption lines | Montserrat SemiBold; court column right-aligned |
| Run-in lead of a numbered paragraph | Bold (`Lead-In` character style) — not underlined |
| Filing body spacing (pleadings, motions, briefs) | Double-spaced, 0 pt after, first line 0.5", justified |
| Correspondence body spacing (letters, memos, demand packages) | 1.5 lines, 12 pt after, first line 0.5", justified |
| Captions, headings, signature blocks, certificates, block quotes | Single-spaced |
| Numbered paragraphs | Numbered by the `Body Numbered` style, continuously; lettered sub-items by `Body Lettered` |
| Signature block | Right of center (3.25"); firm name in Poor Richard small caps; "Phone/Fax: [PHONE]" |
| Footer | Document title left, "Page N" right, Montserrat 12 small caps |
| Firm name in text | **Bearstone Law, PLLC** in full at first use; "the Firm" thereafter |
| Party naming (Texas state and federal) | **Plaintiff / Defendant** — never "Claimant" |

Montserrat 13 was adopted July 6, 2026 (managing attorney); the style set above was fixed from the
exemplar petition on September 25, 2026. **A court filing keeps the typeface and changes only the
spacing profile.** Do not reformat a filing into Times New Roman 12 — every local rule the firm
files under sets a minimum size, not a face, and 13-point Montserrat clears it. The per-court
matrix is in `references/court-formatting.md`; the style definitions, the paragraph-by-paragraph
map, and the Word how-to are in `references/word-styles.md`.

## Formatting: Word styles first

Documents are built from a named-style system, not from direct formatting. The practical
consequences:

- Changing the look of every heading is one style edit, not a document-wide hunt.
- Tables of contents and tables of authorities generate correctly, because heading levels are real.
- A court-mandated change (a judge who wants 1.5 spacing) is one edit to `Body Text`.
- Documents survive round-trips through opposing counsel's Word without decaying.
- Editing and revising does not mean fighting the formatting: press Enter after a heading and the
  next paragraph is already `Body Text`; apply `Body Numbered` and the number appears.

When generating a `.docx`, use the **`docx` skill** with `scripts/bearstone-docx-styles.js` and put
a style on every paragraph; when editing one, import the template's styles. Both paths, and the
Word steps for a person, are in `references/word-styles.md`. Before delivery run
`python3 scripts/style-audit.py <file.docx>` and deliver only a CLEAN result.

## Citation form

**Bluebook** is the base system for all work product. **Texas specifics follow the Texas Greenbook**
where the two diverge — most visibly in Texas court-of-appeals cites, which carry the deciding city
and the subsequent-history parenthetical:

> *Doe v. Roe*, 123 S.W.3d 456, 460 (Tex. App.—Dallas 2015, pet. denied).

Texas Supreme Court: *(Tex. 2012)*. Fifth Circuit: *(5th Cir. 2023)*. Northern District:
*(N.D. Tex. 2024)*. Omitting the Texas pet./writ history is the single most common local citation
error and it signals to a Texas judge that the brief was not written by a Texas practitioner.

Signals, short forms, pincite discipline, parentheticals, quotation handling, and record citations
are in `references/bluebook-quickref.md`. Rule citations for the three rulebooks the firm uses most:

- *Tex. R. Civ. P.* 166a(c) · *Tex. R. Evid.* 803(6)
- *Fed. R. Civ. P.* 12(b)(6) · *Fed. R. Evid.* 702
- *N.D. Tex. Loc. Civ. R.* 7.2(c) · *E.D. Tex. Loc. Civ. R.* CV-7(a)

For authoritative rule *text*, use the sibling skills — `texas-civil-litigation` (TRCP/TRE) and
`texas-federal-civil-litigation` (FRCP/FRE, NDTX and EDTX local rules) — which carry the current
bundled text. Do not quote a rule from memory.

## Prose standards

Garner's core principles govern: concrete subjects performing real verbs, short average sentence
length with deliberate variation, no legalese where a plain word exists, and no throat-clearing.
Specific banned constructions, the preferred alternatives, and the firm's position on contractions,
citation placement, and footnotes are in `references/garner-principles.md`. For *persuasive*
architecture — how to frame an opening, order arguments, and handle bad facts — use the
`persuasive-legal-writing` skill; this guide governs mechanics, that one governs rhetoric.

## Before any document leaves the firm

Run this list. It is short because each item is load-bearing.

1. **Protagonist check** — every supporting case satisfies the rule; every adverse case present is
   either opposing counsel's or affirmatively handled under the candor analysis.
2. **Cite check** — every authority verified via midpage; every quotation confirmed verbatim with
   `Midpage:analyzeCaseDocument`; every pincite real; citator run for negative treatment.
3. **Format check** — against `references/court-formatting.md` for the specific court and document
   type: spacing profile, margins, page or word limit, certificate of compliance if required. The
   typeface is Montserrat 13 unless a rule names a face or a larger size (TRAP 9.4 does: 14 pt).
4. **NDTX generative-AI disclosure** — if this skill or any AI assisted in preparing a brief filed in
   the Northern District, the first-page disclosure required by *N.D. Tex. Loc. Civ. R.* 7.2(f)(1)
   must be present. Filing without it certifies that no AI was used. This is a blocking item.
5. **Signature block** — complete per the governing local rule (in NDTX, the content requirements
   live in LR 10.1(b), not LR 11.1, whose relevant subsections (a)–(b) were repealed 9-1-19).
6. **Styles intact** — `scripts/style-audit.py` reports CLEAN: a house style on every paragraph, no
   direct formatting, no hand-typed numbers; TOC and TOA regenerated if present.

## Reference files

- **`references/protagonist-rule.md`** — the full test, application by motion posture, the
  opposing-counsel exception, the candor-duty boundary, and how to use adverse authority safely.
- **`references/word-styles.md`** — the style set with every setting, the paragraph-to-style map for
  a pleading, numbering, the two spacing profiles, the Word steps for a person, and the docx-js
  generation and editing paths.
- **`references/bluebook-quickref.md`** — case, statute, rule, and record citation forms; signals;
  short forms; quotations; Texas Greenbook specifics.
- **`references/court-formatting.md`** — the per-court, per-document format and length matrix for
  Texas state courts, NDTX, and EDTX, plus the certificate-of-compliance requirements.
- **`references/garner-principles.md`** — prose standards, banned constructions, and the firm's
  positions on the recurring style questions.
- **`assets/bearstone-pleading-template.dotx`** (and `.docx`) — the Word template with every style
  defined; **`scripts/bearstone-docx-styles.js`** — the same styles for docx-js, required by every
  generator; **`scripts/build-pleading-template.js`** — rebuilds the template from the module.
- **`scripts/style-audit.py`** — the style checker: lists every paragraph's style and every piece
  of direct formatting; exit code 1 on any finding.

## Related skills

`docx` (generation and editing — apply these styles through the module), `persuasive-legal-writing`
(argument architecture, plus the Texas demand-letter and §542A / §541 pre-suit-notice playbooks —
those letters follow this guide's correspondence profile), `texas-civil-litigation` and
`texas-federal-civil-litigation` (authoritative rule text and the pleading templates, which cite
this guide for their look).

## Companion skills

This skill mentions other skills from the same author (Bearstone Law, published separately on Lawve). Each is optional: if one is not installed, skip the step that names it or use what you have.

- `midpage`: Midpage Deep-Read Engine Manual
- `texas-civil-litigation`: Texas Civil Procedure & Evidence (TRCP/TRE)
- `texas-federal-civil-litigation`: Texas Federal Court Practice (NDTX/EDTX)

## Other supporting files

- Starting files and data: copy, do not edit in place: `assets/bearstone-pleading-template.docx`.
- License, attribution and disclaimer: load only when asked about reuse: `references/notice.md`.

## Old patterns and dated facts

Figures and states of the world below were true when this skill was written. Re-check them before relying on them.

- Current as of 2026-09-25 (style set re-encoded from the exemplar original petition).
