# Word styles — the firm's formatting system

## Contents

- [The look, in one paragraph](#the-look-in-one-paragraph)
- [The style set](#the-style-set)
- [Where each paragraph of a pleading goes](#where-each-paragraph-of-a-pleading-goes)
- [Numbering](#numbering)
- [The two spacing profiles](#the-two-spacing-profiles)
- [Hard rules](#hard-rules)
- [Working in Word](#working-in-word)
- [Producing a .docx with Claude](#producing-a-docx-with-claude)
- [Table of contents and table of authorities](#table-of-contents-and-table-of-authorities)
- [Delivery hygiene](#delivery-hygiene)


Formatting is controlled by **named styles**, never by selecting text and changing its appearance.
**Every paragraph carries a named style**, so a document can be edited, revised and re-flowed
without fighting the formatting: change the style once and every paragraph follows.

This file is the human-readable definition. Three files beside it carry the same definition in
executable form, and the four must change together:

| File | What it is |
|---|---|
| `assets/bearstone-pleading-template.dotx` | The Word template. Every style below is defined in it. New documents start from it; existing documents import its styles. |
| `assets/bearstone-pleading-template.docx` | The same file as an ordinary document, for the `docx` skill's edit path and for anyone who cannot use a `.dotx`. |
| `scripts/bearstone-docx-styles.js` | The docx-js module every generator in the plugin `require`s. It is what makes a Claude-generated document carry the same styles the attorney applies by hand. `scripts/build-pleading-template.js` rebuilds the two template files from it. |
| `scripts/style-audit.py` | Reads a `.docx` and reports every paragraph that has no house style, or has direct formatting layered on top. Run it before any document leaves the firm. |

The definitions were encoded on 2026-09-25 from the **exemplar original petition**, the pleading
the managing attorney designated as the exemplar of how a Bearstone filing looks. Where an older document or an
older version of this guide says otherwise (Times New Roman, 12 pt, underlined titles, SemiBold
headings, manual paragraph numbers), this file wins.

## The look, in one paragraph

**Montserrat, 13 point, everywhere — court filings included.** Headings are Montserrat Bold; the
document title and the cause-number or court line are Montserrat Black; the caption is Montserrat
SemiBold. Filings are double-spaced with no extra space between paragraphs; letters and memos are
1.5-spaced with 12 pt after each paragraph. Captions, signature blocks, certificates, block quotes
and headings are single-spaced. Numbered paragraphs are numbered by the style, continuously, and
never by hand. The typeface never changes for a court: every local rule the firm files under sets a
**12-point minimum**, which 13-point Montserrat satisfies. Only the spacing profile changes.

## The style set

**Paragraph styles.** "Next" is the style Word switches to when you press Enter at the end of the
paragraph. Sizes are points; indents and spacing are inches or points as written. Everything not
mentioned is inherited from `Normal`.

| Style | Use it for | Definition |
|---|---|---|
| `Normal` | Nothing directly — the base the others inherit from | Montserrat 13 · single-spaced · 0 pt after · left |
| `Court Heading` | The three federal court lines ("IN THE UNITED STATES DISTRICT COURT" / district / division) | Montserrat Black 13 · centered · single · 0 before, 12 pt after, with "don't add space between paragraphs of the same style" so the three lines sit tight · keep with next · next: Case Caption |
| `Cause No.` | "CAUSE NO. ________" above a Texas caption | Same as Court Heading (based on it) |
| `Case Caption` | Every line in the caption table: party names, "v.", the § column | Montserrat SemiBold 13 · single · 6 pt after · left · next: Case Caption |
| `Case Caption Court` | The court column of the caption ("IN THE DISTRICT COURT", "_____ JUDICIAL DISTRICT", "[COUNTY] COUNTY, TEXAS", "Civil Action No.") | Case Caption, right-aligned |
| `Doc Title` | The document title under the caption, typed in capitals | Montserrat Black 13 · centered · single · 18 pt before, 12 pt after · keep with next · next: Salutation |
| `Salutation` | "TO THE HONORABLE COURT:" | Body Text without the first-line indent · keep with next · next: Body Text |
| `Body Text` | Unnumbered prose: the opening paragraph, the introduction, the prayer's lead sentence, a source line under a quotation | Montserrat 13 · justified · first line indented 0.5" · **filing:** double-spaced, 0 pt after · **correspondence:** 1.5 lines, 12 pt after · next: Body Text |
| `Body Numbered` | Every numbered allegation. The number comes from the style. | Body Text + list level 1: "1." at the 0.5" indent, text at 1.0", wraps to the margin · continuous through the document · next: Body Numbered |
| `Body Lettered` | Lettered sub-items under a numbered paragraph — breaches, damages categories, prayer items | Body Text + list level 2: "(a)" at 0.5", text at 1.0", wraps at 1.0" · restarts under each numbered paragraph · next: Body Lettered |
| `Block Quote` | Quotations over fifty words | Montserrat 13 · justified · indented 1.0" both sides · single · 12 pt after · no quotation marks · next: Body Text |
| `Block Quote Bullet` | A bulleted line inside a block quotation | Block Quote + bullet at 1.25", text at 1.5" · 6 pt after |
| `Heading 1` | Section headings: "Introduction", "A. Preliminary Allegations", "B. Factual Background", "Certificate of Service" | Montserrat **Bold**, ALL CAPS (the style capitalizes; type it in title case) · centered · single · 12 pt before and after · keep with next · outline level 1 · next: Body Text |
| `Heading 2` | Narrative sub-headings that state what the section proves, and count headings ("Count I — …") | Montserrat **Bold Italic** 13 · justified · single · 6 pt before, 12 pt after · keep with next, keep lines together · outline level 2 · next: Body Text |
| `Heading 3` | A sub-point under a Heading 2, if one is ever needed | Montserrat Italic 13 · otherwise as Heading 2 · outline level 3 |
| `Closing` | "Dated: [date]<Tab>Respectfully submitted," — one paragraph, the tab lands at the signature indent | Montserrat 13 · single · 12 pt before and after · tab stop at 3.25" · keep with next · next: Signature Block |
| `Signature Block` | Each line of the signature block, one paragraph per line | Montserrat 13 · single · 0 pt after · left indent 3.25" · keep with next, keep lines together · next: Signature Block |
| `Signature Role` | The last line: "Counsel for Plaintiff [Name]" | Signature Block + bold italic · 12 pt before · next: Body Text |
| `Certificate` | The body of a certificate of service or conference | Montserrat 13 · justified · first line 0.5" · single · 12 pt after |
| `Footer` | The page footer | Montserrat 12 · small caps · document title at the left, "Page N" at a right tab stop at the margin |
| `Footnote Text` | Footnotes | Montserrat 10 · single |

**Character styles** — applied to words inside a paragraph. These are the *only* approved way to
bold or italicize inside body text.

| Style | Use it for | Definition |
|---|---|---|
| `Lead-In` | The run-in heading of a numbered paragraph: "**Discovery Level.** Plaintiff intends…" | Bold |
| `Case Name` | Case names in citations | Italic |
| `Emphasis` | The "Plaintiff," / "Defendants." role lines in the caption; a stressed word | Italic |
| `Authority Title` | Titles Bluebook sets in small caps: reports, books, periodicals | Small caps |
| `Firm Name` | "Bearstone Law, pllc" in the signature block, and nowhere else | Poor Richard 15 · small caps |

Every heading style has **keep-with-next** so a heading never strands at a page break; the signature
block has **keep-lines-together** so it never splits.

## Where each paragraph of a pleading goes

Every paragraph gets exactly one style from this map. If a paragraph does not fit a row, the map is
incomplete — add the row here (and the style to the template), do not improvise with direct formatting.

| Paragraph | Style |
|---|---|
| "CAUSE NO. ________" (Texas) | `Cause No.` |
| "IN THE UNITED STATES DISTRICT COURT" / "FOR THE … DISTRICT OF TEXAS" / "… DIVISION" (federal) | `Court Heading` ×3 |
| Caption, left column: party names in capitals, blank lines, "v." | `Case Caption` |
| Caption, left column: "Plaintiff," / "Defendants." | `Case Caption` + `Emphasis` on the word |
| Caption, middle column: one § per line | `Case Caption` |
| Caption, right column: court, district, county; or "Civil Action No. ___" and "JURY TRIAL DEMANDED" | `Case Caption Court` |
| Document title, typed in capitals | `Doc Title` |
| "TO THE HONORABLE COURT:" | `Salutation` |
| Opening paragraph; introduction paragraphs; any unnumbered prose | `Body Text` |
| Section headings ("Introduction", "A. Preliminary Allegations", … "H. Conclusion and Prayer") — the letter is typed | `Heading 1` |
| Narrative sub-headings and count headings ("Count I — …") — the numeral is typed | `Heading 2` |
| Numbered allegations, with or without a run-in lead | `Body Numbered` (+ `Lead-In`) |
| Lettered sub-items under an allegation | `Body Lettered` |
| Quotation over fifty words | `Block Quote`; bullets inside it `Block Quote Bullet` |
| Source line under a quotation | `Body Text` (+ `Authority Title` / `Case Name`) |
| Prayer's lead sentence ("For these reasons, Plaintiff asks…") | `Body Text` |
| Prayer items | `Body Lettered` |
| "Dated: … <Tab> Respectfully submitted," | `Closing` |
| "By: /s/ [ATTORNEY NAME]", name, bar number, title, firm, address, phone, email | `Signature Block` (firm name in `Firm Name`) |
| "Counsel for Plaintiff [Name]" | `Signature Role` |
| "CERTIFICATE OF SERVICE" heading | `Heading 1` |
| Certificate body | `Certificate` |
| Certificate signature | `Signature Block` |
| Footer | `Footer` |

The caption is a borderless three-column table, 3.19" | 0.25" | 3.06" (4590 / 360 / 4400 twips),
fixed layout. The gap between party blocks is an empty `Case Caption` line — the one place an
empty paragraph is correct, because it also sets the height of the § column.

## Numbering

- **`Body Numbered` and `Body Lettered` are two levels of one list** attached to the styles. Apply
  the style and the number appears; delete the paragraph and the rest renumber; insert one and
  nothing else has to be touched. Numbering runs continuously through the whole petition or
  complaint and never restarts at a section; the lettered level restarts under each numbered
  paragraph on its own.
- **Headings are not list-numbered.** The section letter ("A.", "B.") and count numeral
  ("Count I —") are typed as part of the heading text. A pleading has fewer than ten of them,
  "Introduction" carries no letter, and the exemplar does it this way.
- **Never type a paragraph number.** The audit script flags a body paragraph that starts with
  "1." or "(a)" as text.
- A cross-reference to a paragraph number is Word's **cross-reference field** (References →
  Cross-reference → Numbered item), never a typed number — typed numbers go stale on insertion.

## The two spacing profiles

| | Filing (pleadings, motions, briefs — anything filed with a court) | Correspondence (letters, memos, demand packages, served discovery, internal work product) |
|---|---|---|
| `Body Text`, `Body Numbered`, `Body Lettered` | Double-spaced, 0 pt after | 1.5 lines, 12 pt after |
| Everything else | Identical | Identical |

Written discovery (interrogatory answers, RFP and RFA responses) is served, not filed, so the
local rules' double-spacing requirement does not reach it; the `written-discovery` skill uses the
correspondence profile.

The template ships in the filing profile. For a letter, modify `Body Text` once (line spacing 1.5,
12 pt after) — the two numbered styles inherit it. In docx-js, `bs.styles({ profile: 'correspondence' })`.

## Hard rules

1. **Every paragraph carries a house style.** `Normal` on a body paragraph is a defect.
2. **Never apply direct formatting.** No manual bold, italic, font, size, spacing, alignment or
   indent on text or paragraphs. Bold and italic inside a sentence come from `Lead-In`,
   `Case Name`, `Emphasis` or `Authority Title`.
3. **Never use empty paragraphs for spacing** outside the caption table. Space comes from the
   style's space-before and space-after.
4. **Never use tabs or spaces for indentation.** Indentation is a style property.
5. **Never hand-number a body paragraph.** Numbering attaches to `Body Numbered` / `Body Lettered`.
6. **Never use a text box** for anything substantive — it breaks TOC, TOA and e-filing conversion.
7. **Page breaks** are explicit breaks (Ctrl+Enter) — never a run of returns, and never a
   page-break-before on a paragraph to shove a signature block onto a new page (keep-with-next on
   `Closing` and keep-lines on `Signature Block` already stop the block from splitting).
8. **Never change the typeface for a court.** Change `Body Text`'s spacing if a rule demands it.

## Working in Word

These are the steps for a person, not for a script. Word for Windows; the Mac menus match closely.

**Get the template onto the PC.** Download `bearstone-pleading-template.dotx` from the plugin
repository (folder `plugins/bearstone-firm/skills/style-and-citation/assets/`). Open File Explorer,
click the address bar, paste `%USERPROFILE%\Documents\Custom Office Templates` and press Enter, and
move the file there. From then on: Word → **File → New → Personal** (some versions say **Custom**)
→ **bearstone-pleading-template**.

**Put the styles into a document that already exists** (a draft someone typed, or a document
Claude generated before this template existed):

1. Open the document. On the **Home** tab, click the small arrow at the bottom-right corner of the
   **Styles** group (or press **Alt+Ctrl+Shift+S**). The Styles pane opens on the right.
2. At the bottom of that pane click the third button, **Manage Styles**. In the dialog click
   **Import/Export…** (bottom-left). The **Organizer** opens: the left list is your document, the
   right list is `Normal.dotm`.
3. Under the right list click **Close File**, then the same button (now **Open File…**). Set the
   file-type box to **All Word Templates** or **All Files**, pick `bearstone-pleading-template.dotx`,
   and click Open.
4. In the right list click the first style, hold **Shift**, click the last, and click **Copy**.
   When asked whether to overwrite, click **Yes to All**. Click **Close**.

Every house style now exists in the document, and any style of the same name (`Body Text`,
`Heading 1`) has been replaced with the house definition. Paragraphs that already carried those
names change on the spot; the rest still need a style applied.

**Keep a document in lockstep with the template** (optional, for a document you will keep
revising): **Developer** tab → **Document Template** → **Attach…** → pick the `.dotx` → tick
**Automatically update document styles** → OK. If there is no Developer tab: **File → Options →
Customize Ribbon**, tick **Developer** on the right, OK. The document re-reads the template's
style definitions every time it opens.

**Apply a style to a paragraph.** Click anywhere in the paragraph (no need to select it). Then
either click the style in the Home-tab gallery or in the Styles pane, or press **Ctrl+Shift+S**,
type the style name and press Enter. Shortcuts: **Ctrl+Alt+1** Heading 1, **Ctrl+Alt+2** Heading 2,
**Ctrl+Alt+3** Heading 3. For a character style, select the words first, then click `Lead-In`,
`Case Name`, `Emphasis`, `Authority Title` or `Firm Name` in the pane.

**Find and remove direct formatting.** In the Styles pane click the second bottom button, **Style
Inspector**. Click in any paragraph: the box shows the paragraph style and, beneath it, a line
beginning **Plus:** — that line *is* the direct formatting. Click the eraser beside it to clear it.
Keyboard: **Ctrl+Space** clears character-level direct formatting from the selection; **Ctrl+Q**
clears paragraph-level. To see every offender at once, ask Claude to run `scripts/style-audit.py`
on the file.

**Change the look firm-wide.** Right-click the style in the gallery → **Modify…** → make the change
→ at the bottom choose **New documents based on this template** → OK, and save the template. Then
tell Claude which style changed and how, so `scripts/bearstone-docx-styles.js` and this file change
in the same commit and generated documents keep matching. A change made in one place only is drift.

**Montserrat must be installed on the reader's machine**; Word substitutes silently otherwise.
Every firm seat has it. For anything a court or an opposing party reads, file or send the PDF
(File → Export → Create PDF/XPS), which embeds the font.

## Producing a .docx with Claude

**Generating a new document** — use the `docx` skill (docx-js) with the shared module. Find it
with Glob for `bearstone-docx-styles.js` under the plugin, then:

```js
const bs = require('<plugin root>/scripts/bearstone-docx-styles.js');
const { Document, Packer, Paragraph, TextRun } = require('docx');

const doc = new Document({
  styles: bs.styles({ profile: 'filing' }),          // 'correspondence' for a letter or memo
  numbering: bs.numbering(),
  sections: [{
    properties: bs.sectionProperties(),               // Letter, 1" margins
    footers: { default: bs.footer("Plaintiff's Original Petition") },
    children: [
      new Paragraph({ style: bs.S.CauseNo, children: [new TextRun('CAUSE NO. ____________________')] }),
      bs.captionTable([/* bs.captionLine(...) */], [/* bs.captionLine(..., { court: true }) */]),
      new Paragraph({ style: bs.S.DocTitle, children: [new TextRun("PLAINTIFF JANE DOE'S ORIGINAL PETITION")] }),
      new Paragraph({ style: bs.S.Heading1, children: [new TextRun('A. Preliminary Allegations')] }),
      new Paragraph({ style: bs.S.BodyNumbered, children: [
        new TextRun({ text: 'Discovery Level. ', style: bs.C.LeadIn }),
        new TextRun('Plaintiff intends to conduct discovery under Level 3 …'),
      ] }),
      ...bs.signatureBlock({ role: 'Counsel for Plaintiff Jane Doe', dated: 'September 25, 2026' }),
    ],
  }],
});

const bytes = await bs.finalize(await Packer.toBuffer(doc));   // required: patches numbering and heading "next"
require('fs').writeFileSync(out, bytes);
```

- `style:` on every `Paragraph`; a character style from `bs.C` on a `TextRun` when a word needs
  bold or italic. **No `font`, `size`, `bold`, `italics`, `spacing`, `indent` or `alignment`
  on a `TextRun` or `Paragraph`** — the audit script flags them.
- Headings must be the built-in `Heading1`–`Heading3` IDs (`bs.S.Heading1` …) so a table of
  contents can find them.
- `bs.finalize()` is not optional: docx-js cannot link a numbering level to its style or set a
  heading's "next" style, and it leaves a stray element in numbered styles; `finalize()` patches
  all three.
- `scripts/build-pleading-template.js` is a complete worked example.

**Editing an existing document** (`unzip` → edit → `zip`, per the `docx` skill) when it was not
built from the template:

1. Unzip the document and the template. Copy the template's `word/styles.xml` and
   `word/numbering.xml` over the document's. Any style the document used that the template
   lacks now falls back to `Normal` — map those paragraphs first.
2. In `word/document.xml`, give every `<w:p>` a `<w:pStyle>` from the map above, and delete the
   direct formatting: the paragraph's `<w:jc>`, `<w:ind>`, `<w:spacing>`, `<w:numPr>` and any
   `<w:rFonts>`, `<w:sz>`, `<w:b>`, `<w:i>` on runs. Replace a run's `<w:b/>` on a lead-in with
   `<w:rStyle w:val="LeadIn"/>`, italics on a case name with `<w:rStyle w:val="CaseName"/>`.
3. Zip, then run `python3 scripts/office/validate.py` (docx skill) and
   `python3 scripts/style-audit.py` (this skill). Deliver only when the audit is CLEAN.

**Verify** every generated or edited file the same way: render to PDF and look at it (the `docx`
skill's soffice → pdftoppm loop), and run the audit.

## Table of contents and table of authorities

**TOC** — generated from `Heading 1`–`Heading 3`, which is why headings must carry those styles.
Required in NDTX and EDTX briefs over the length threshold set by local rule; check
`court-formatting.md`. Regenerate (update entire table) as the last step before delivery.

**TOA** — Word builds it from marked citations (TA fields). Mark each authority once per unique
source after the cite check is final, insert the TOA with the standard categories (Cases; Statutes;
Rules; Other Authorities), update the field before delivery, and **proof the TOA against the
document** — an unmarked authority silently vanishes from it.

Both tables must be regenerated after any pagination-affecting edit. This is the single most common
production defect: an accurate brief with a stale TOC.

## Delivery hygiene

- Accept or reject all tracked changes and remove comments before a document is filed or served,
  unless redlines are the deliverable.
- Run **Document Inspector** (File → Info → Check for Issues) to strip metadata before anything goes
  to an opposing party.
- Update all fields (TOC, TOA, cross-references) immediately before export.
- Convert to PDF via Word's own export (preserves bookmarks from headings and embeds Montserrat),
  not a print-to-PDF driver.
- Confirm the final PDF page count against the court's limit *after* conversion — pagination can shift.
