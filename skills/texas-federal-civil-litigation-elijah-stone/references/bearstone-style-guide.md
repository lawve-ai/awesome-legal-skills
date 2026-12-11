# Bearstone Law, PLLC — House Style for federal drafting deliverables

Apply this style to **every** document generated with this skill — pleadings, motions, proposed
orders, discovery instruments, letters — across all cases, unless a court rule, judge-specific
requirement, or official form dictates otherwise (those always override).

**The style itself lives in one place: the `style-and-citation` skill.** This page is the federal
practice's pointer to it plus the few things that are federal-specific. Read
`skills/style-and-citation/references/word-styles.md` for the definitions; do not restate them
from memory, and do not let an older copy of this page (which said Times New Roman, 1.5 spacing,
SemiBold underlined headings and manual paragraph numbers) win over it.

## Typography — the short version

| Element | Setting |
|---|---|
| Typeface, everything, filings included | **Montserrat 13 pt.** NDTX LR 7.2(a) and EDTX CV-10(a)(5) set a 12-point *minimum* and name no face; Montserrat 13 complies. Never Times New Roman. |
| Section headings ("I. NATURE OF THE ACTION") | `Heading 1` — Montserrat Bold, capitals, centered; the Roman numeral is typed |
| Count headings ("Count One — Breach of Contract") | `Heading 2` — Montserrat Bold Italic, justified; the count word is typed |
| Court lines, document title | `Court Heading`, `Doc Title` — Montserrat Black, centered |
| Caption | `Case Caption` (Montserrat SemiBold); court column `Case Caption Court`, right-aligned |
| Body of a filing | `Body Text` / `Body Numbered` / `Body Lettered` — double-spaced, 0 pt after, first line 0.5", justified (the *filing* profile) |
| Body of a letter or memo | The same styles in the *correspondence* profile — 1.5 lines, 12 pt after |
| Numbered allegations | Numbered **by the `Body Numbered` style**, continuously; lettered sub-items by `Body Lettered`. No manual numbers. |
| Run-in lead of a numbered paragraph | `Lead-In` character style (bold; not underlined) |
| Signature block | `Signature Block` at 3.25"; firm name in `Firm Name` (Poor Richard small caps); role line `Signature Role` (bold italic) |
| Footer | `Footer` — document title left, "Page N" right, Montserrat 12 small caps |
| Drafting notes (templates only — strip before filing) | Bracketed, in the paragraph's own style |

**Font availability:** Montserrat is a free Google Font and is not bundled with Office. Every firm
seat has it; Word substitutes silently on a machine that does not. Where exact rendering for
others matters (a proposed order emailed to chambers), send the PDF, which embeds it.

## Page and spacing

- US Letter (12240 × 15840 DXA), 1-inch margins, header and footer at 0.49" (708 DXA).
- Single-spaced with 0 pt after inside captions, signature blocks, certificates, block quotes and
  headings — these are block structures, not prose.
- Nothing else is set by hand: every value above is a property of a named style.

## Caption conventions (NDTX/EDTX)

- Three court lines in `Court Heading`, centered, tight (the style suppresses the space between
  them and leaves 12 pt after the last): "IN THE UNITED STATES DISTRICT COURT" / "FOR THE
  [NORTHERN/EASTERN] DISTRICT OF TEXAS" / "[DIVISION] DIVISION".
- Then the caption table — parties | § | court — 4590 / 360 / 4400 DXA, fixed layout, no borders
  except a hairline along the bottom. Party names in `Case Caption`, typed exactly as the docket
  renders them (e.g., in *Simpson*: "HOMER J. SIMPSON" / "KWIK-E-MART and “EMPLOYEES 3,”"); "Plaintiff," and
  "Defendant." in `Emphasis`; one § per line in the middle column; "Civil Action No. ___________"
  and "JURY TRIAL DEMANDED" in `Case Caption Court`.
- Document title beneath the caption, typed in capitals, in `Doc Title`.

## Signature block (N.D. Tex. Loc. Civ. R. 10.1(b) / E.D. Tex. Loc. Civ. R. CV-11(b)(1))

Name, state bar number, email, firm, address, telephone, fax — each its own `Signature Block`
paragraph, the role line in `Signature Role`. `bs.signatureBlock({ role: 'Attorney for Plaintiff
[Name]', dated: 'September 25, 2026' })` in docx-js produces exactly this:

```
Dated: September 25, 2026        Respectfully submitted,

                                 By: /s/ [ATTORNEY NAME]
                                 [ATTORNEY NAME]
                                 Texas Bar No. [BAR NO.]
                                 Managing Attorney
                                 Bearstone Law, pllc              ← Firm Name character style
                                 [STREET ADDRESS]
                                 [CITY], Texas [ZIP]
                                 Phone/Fax: [PHONE]
                                 Email: [EMAIL]

                                 Attorney for Plaintiff [Name]     ← Signature Role
```

For a wet or agreed signature, replace "/s/ [ATTORNEY NAME]" with a blank "By: ____________" line.

## Producing the file

- **Generate** with the `docx` skill and `skills/style-and-citation/assets/bearstone-docx-styles.js`:
  `styles: bs.styles({ profile: 'filing' })`, `numbering: bs.numbering()`, a `style:` on every
  `Paragraph`, and `bs.finalize()` on the packed bytes. `scripts/complaint-generator.js` is the
  worked example for a federal complaint.
- **Edit** an existing file by importing the template's styles (the edit path in `word-styles.md`).
- **Check** with `skills/style-and-citation/scripts/style-audit.py` — deliver only a CLEAN result.

## Provenance

Montserrat 13 adopted July 6, 2026 (managing attorney) — first applied to the *Simpson v. Kwik-E-Mart*
protective order package, superseding the Times New Roman 12 pt / single-spaced default. Style set
(bold headings, Black titles, double-spaced filings, style-driven numbering, no underlining)
re-encoded September 25, 2026 from the exemplar original petition; see the `style-and-citation`
skill for the full definitions.
