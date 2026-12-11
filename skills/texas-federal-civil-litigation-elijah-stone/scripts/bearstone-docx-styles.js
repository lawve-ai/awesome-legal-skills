// bearstone-docx-styles.js
//
// THE firm's Word style set, as a docx-js configuration. One file, required by
// every generator in the plugin, so a document produced by Claude carries the
// same named styles the attorney applies by hand in Word. The human-readable
// definition of each style is in ../references/word-styles.md; if the two ever
// disagree, fix both in the same commit.
//
// Encoded from the exemplar original petition (2026-09-25), the exemplar the managing attorney
// designated for how a Bearstone pleading looks.
//
// Usage (docx-js 9.x):
//
//   const bs = require('<plugin>/skills/style-and-citation/assets/bearstone-docx-styles.js');
//   const doc = new Document({
//     styles: bs.styles({ profile: 'filing' }),   // or 'correspondence'
//     numbering: bs.numbering(),
//     sections: [{ properties: bs.sectionProperties(), footers: { default: bs.footer("Plaintiff's Original Petition") }, children }],
//   });
//   const buf = await bs.finalize(await Packer.toBuffer(doc));   // patches the XML docx-js cannot express
//
// Every paragraph in `children` should be `new Paragraph({ style: bs.S.<Name>, ... })`.
// Never set font, size, bold or spacing on a TextRun to fake a look — use a
// character style from `bs.C` instead.

'use strict';

const {
  AlignmentType, Footer, LevelFormat, PageNumber, Paragraph, Table, TableCell,
  TableLayoutType, TableRow, TabStopType, TextRun, Tab, WidthType, BorderStyle,
  UnderlineType,
} = require('docx');

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const FONT = 'Montserrat';                 // body face
const FONT_SEMIBOLD = 'Montserrat SemiBold'; // a separate family name in Word, not a bold toggle
const FONT_BLACK = 'Montserrat Black';     // heaviest weight — document titles and court headings
const FONT_FIRM = 'Poor Richard';          // the firm name in the signature block only
const SIZE = 26;                           // 13 pt, in half-points
const SIZE_FOOTER = 24;                    // 12 pt
const SIZE_FOOTNOTE = 20;                  // 10 pt
const SIZE_FIRM = 30;                      // 15 pt

const SIG_INDENT = 4680;                   // 3.25" — the signature block starts right of centre
const PAGE = { width: 12240, height: 15840 }; // US Letter
const MARGIN = { top: 1440, right: 1440, bottom: 1440, left: 1440, header: 708, footer: 708 };
const TEXT_WIDTH = PAGE.width - MARGIN.left - MARGIN.right; // 9360
const CAPTION_COLS = [4590, 360, 4400];    // parties | § | court

// Style IDs (what goes in `style:` on a Paragraph) and Word's display names.
const S = {
  Normal: 'Normal',
  CourtHeading: 'CourtHeading',
  CauseNo: 'CauseNo',
  CaseCaption: 'CaseCaption',
  CaseCaptionCourt: 'CaseCaptionCourt',
  DocTitle: 'DocTitle',
  Salutation: 'Salutation',
  BodyText: 'BodyText',
  BodyNumbered: 'BodyNumbered',
  BodyLettered: 'BodyLettered',
  BlockQuote: 'BlockQuote',
  BlockQuoteBullet: 'BlockQuoteBullet',
  Heading1: 'Heading1',
  Heading2: 'Heading2',
  Heading3: 'Heading3',
  Closing: 'Closing',
  SignatureBlock: 'SignatureBlock',
  SignatureRole: 'SignatureRole',
  Certificate: 'Certificate',
  Footer: 'Footer',
  FootnoteText: 'FootnoteText',
};

// Character style IDs (what goes in `style:` on a TextRun).
const C = {
  LeadIn: 'LeadIn',
  CaseName: 'CaseName',
  Emphasis: 'Emphasis',
  AuthorityTitle: 'AuthorityTitle',
  FirmName: 'FirmName',
  FootnoteReference: 'FootnoteReference',
};

const NUM_BODY = 'bearstone-body';     // 1., 2., 3. … with (a), (b) beneath
const NUM_BULLET = 'bearstone-bullet'; // bullets inside a block quotation

// ---------------------------------------------------------------------------
// Numbering — attached to styles, never typed
// ---------------------------------------------------------------------------

function numbering() {
  return {
    config: [
      {
        reference: NUM_BODY,
        levels: [
          {
            // 1.  — number sits at the 0.5" first-line indent, text follows at the
            // next default tab (1.0") and wraps to the margin. Continuous through
            // the whole document; never restarts at a section.
            level: 0,
            format: LevelFormat.DECIMAL,
            text: '%1.',
            alignment: AlignmentType.LEFT,
            style: {
              paragraph: { indent: { left: 0, firstLine: 720 } },
              run: { font: FONT, size: SIZE, bold: false },
            },
          },
          {
            // (a) — letter at 0.5", text at 1.0", wraps at 1.0". Restarts under
            // each new numbered paragraph.
            level: 1,
            format: LevelFormat.LOWER_LETTER,
            text: '(%2)',
            alignment: AlignmentType.LEFT,
            style: {
              paragraph: { indent: { left: 1440, hanging: 720 } },
              run: { font: FONT, size: SIZE, bold: false },
            },
          },
        ],
      },
      {
        reference: NUM_BULLET,
        levels: [
          {
            // Word's standard round bullet (Symbol font), as the exemplar uses.
            level: 0,
            format: LevelFormat.BULLET,
            text: '',
            alignment: AlignmentType.LEFT,
            style: {
              paragraph: { indent: { left: 2160, hanging: 360 } },
              run: { font: 'Symbol', size: SIZE },
            },
          },
        ],
      },
    ],
  };
}

// ---------------------------------------------------------------------------
// Styles
// ---------------------------------------------------------------------------

/**
 * @param {{profile?: 'filing'|'correspondence'}} opts
 *   filing        — pleadings, motions, briefs: double-spaced, no space after (the exemplar look).
 *   correspondence — letters, memos, demand packages: 1.5 lines, 12 pt after (July 2026 default).
 *   Only Body Text and the two numbered styles differ between the profiles.
 */
function styles(opts = {}) {
  const profile = opts.profile || 'filing';
  const bodySpacing = profile === 'correspondence'
    ? { line: 360, after: 240 }
    : { line: 480, after: 0 };

  const montserrat = { font: FONT, size: SIZE };

  return {
    default: {
      document: { run: montserrat, paragraph: { spacing: { line: 240, after: 0 } } },
      heading1: {
        run: { ...montserrat, bold: true, allCaps: true },
        paragraph: {
          alignment: AlignmentType.CENTER,
          spacing: { before: 240, after: 240, line: 240 },
          keepNext: true,
          outlineLevel: 0,
        },
      },
      heading2: {
        run: { ...montserrat, bold: true, italics: true },
        paragraph: {
          alignment: AlignmentType.JUSTIFIED,
          spacing: { before: 120, after: 240, line: 240 },
          keepNext: true,
          keepLines: true,
          outlineLevel: 1,
        },
      },
      heading3: {
        run: { ...montserrat, italics: true },
        paragraph: {
          alignment: AlignmentType.JUSTIFIED,
          spacing: { before: 120, after: 240, line: 240 },
          keepNext: true,
          keepLines: true,
          outlineLevel: 2,
        },
      },
    },

    paragraphStyles: [
      {
        id: S.Normal, name: 'Normal', quickFormat: true,
        run: montserrat,
        paragraph: { spacing: { line: 240, after: 0 } },
      },
      {
        id: S.CourtHeading, name: 'Court Heading', basedOn: S.Normal, next: S.CaseCaption, quickFormat: true,
        run: { font: FONT_BLACK, size: SIZE, bold: true },
        paragraph: {
          alignment: AlignmentType.CENTER,
          spacing: { before: 0, after: 240, line: 240 },
          contextualSpacing: true,   // the three federal court lines sit tight; 12 pt after the last
          keepNext: true,
        },
      },
      {
        id: S.CauseNo, name: 'Cause No.', basedOn: S.CourtHeading, next: S.CaseCaption, quickFormat: true,
      },
      {
        id: S.CaseCaption, name: 'Case Caption', basedOn: S.Normal, next: S.CaseCaption, quickFormat: true,
        run: { font: FONT_SEMIBOLD, size: SIZE },
        paragraph: { spacing: { after: 120, line: 240 } },
      },
      {
        id: S.CaseCaptionCourt, name: 'Case Caption Court', basedOn: S.CaseCaption, next: S.CaseCaptionCourt, quickFormat: true,
        paragraph: { alignment: AlignmentType.RIGHT },
      },
      {
        id: S.DocTitle, name: 'Doc Title', basedOn: S.Normal, next: S.Salutation, quickFormat: true,
        run: { font: FONT_BLACK, size: SIZE, bold: true },
        paragraph: {
          alignment: AlignmentType.CENTER,
          spacing: { before: 360, after: 240, line: 240 },
          keepNext: true,
        },
      },
      {
        id: S.BodyText, name: 'Body Text', basedOn: S.Normal, next: S.BodyText, quickFormat: true,
        run: montserrat,
        paragraph: {
          alignment: AlignmentType.JUSTIFIED,
          indent: { firstLine: 720 },
          spacing: bodySpacing,
        },
      },
      {
        id: S.Salutation, name: 'Salutation', basedOn: S.BodyText, next: S.BodyText, quickFormat: true,
        paragraph: { indent: { firstLine: 0 }, keepNext: true },
      },
      {
        id: S.BodyNumbered, name: 'Body Numbered', basedOn: S.BodyText, next: S.BodyNumbered, quickFormat: true,
        paragraph: { numbering: { reference: NUM_BODY, level: 0 } },
      },
      {
        id: S.BodyLettered, name: 'Body Lettered', basedOn: S.BodyText, next: S.BodyLettered, quickFormat: true,
        paragraph: {
          numbering: { reference: NUM_BODY, level: 1 },
          indent: { left: 1440, hanging: 720 },
        },
      },
      {
        id: S.BlockQuote, name: 'Block Quote', basedOn: S.Normal, next: S.BodyText, quickFormat: true,
        run: montserrat,
        paragraph: {
          alignment: AlignmentType.JUSTIFIED,
          indent: { left: 1440, right: 1440 },
          spacing: { line: 240, before: 120, after: 240 },
        },
      },
      {
        id: S.BlockQuoteBullet, name: 'Block Quote Bullet', basedOn: S.BlockQuote, next: S.BlockQuoteBullet, quickFormat: true,
        paragraph: {
          numbering: { reference: NUM_BULLET, level: 0 },
          indent: { left: 2160, right: 1440, hanging: 360 },
          spacing: { line: 240, before: 0, after: 120 },
        },
      },
      {
        id: S.Closing, name: 'Closing', basedOn: S.Normal, next: S.SignatureBlock, quickFormat: true,
        paragraph: {
          tabStops: [{ type: TabStopType.LEFT, position: SIG_INDENT }],
          spacing: { before: 240, after: 240, line: 240 },
          keepNext: true,
        },
      },
      {
        id: S.SignatureBlock, name: 'Signature Block', basedOn: S.Normal, next: S.SignatureBlock, quickFormat: true,
        paragraph: {
          indent: { left: SIG_INDENT },
          spacing: { line: 240, after: 0 },
          keepNext: true,
          keepLines: true,
        },
      },
      {
        id: S.SignatureRole, name: 'Signature Role', basedOn: S.SignatureBlock, next: S.BodyText, quickFormat: true,
        run: { bold: true, italics: true },
        paragraph: { spacing: { before: 240, line: 240 }, keepNext: false },
      },
      {
        id: S.Certificate, name: 'Certificate', basedOn: S.Normal, next: S.Certificate, quickFormat: true,
        paragraph: {
          alignment: AlignmentType.JUSTIFIED,
          indent: { firstLine: 720 },
          spacing: { line: 240, after: 240 },
        },
      },
      {
        id: S.Footer, name: 'footer', basedOn: S.Normal,
        run: { font: FONT, size: SIZE_FOOTER, smallCaps: true },
        paragraph: {
          tabStops: [{ type: TabStopType.RIGHT, position: TEXT_WIDTH }],
          spacing: { line: 240, after: 0 },
        },
      },
      // Footnote Text (10 pt, single) and Footnote Reference (superscript) are
      // emitted by docx-js itself whenever a footnote exists; they inherit
      // Montserrat from the document defaults, so they are not redefined here
      // (a second definition would duplicate the style ID).
    ],

    characterStyles: [
      { id: C.LeadIn, name: 'Lead-In', quickFormat: true, run: { bold: true } },
      { id: C.CaseName, name: 'Case Name', quickFormat: true, run: { italics: true } },
      { id: C.Emphasis, name: 'Emphasis', quickFormat: true, run: { italics: true } },
      { id: C.AuthorityTitle, name: 'Authority Title', quickFormat: true, run: { smallCaps: true } },
      { id: C.FirmName, name: 'Firm Name', quickFormat: true, run: { font: FONT_FIRM, size: SIZE_FIRM, smallCaps: true } },
    ],
  };
}

// ---------------------------------------------------------------------------
// Page, footer, caption, signature block
// ---------------------------------------------------------------------------

function sectionProperties() {
  return { page: { size: PAGE, margin: MARGIN } };
}

/** Footer: document title at the left, "Page N" at the right margin. */
function footer(documentTitle) {
  return new Footer({
    children: [
      new Paragraph({
        style: S.Footer,
        children: [
          new TextRun(documentTitle),
          new TextRun({ children: [new Tab(), 'Page ', PageNumber.CURRENT] }),
        ],
      }),
    ],
  });
}

/**
 * A caption line. `text` is the line; `emphasis: true` italicises it through
 * the Emphasis character style (the "Plaintiff," / "Defendants." role lines);
 * `court: true` right-aligns it (the court column). The gap between party
 * blocks is an empty caption line, exactly as Word users type it — never a
 * spacing override.
 */
function captionLine(text, opts = {}) {
  const runOpts = opts.emphasis ? { text, style: C.Emphasis } : { text };
  return new Paragraph({
    style: opts.court ? S.CaseCaptionCourt : S.CaseCaption,
    children: [new TextRun(runOpts)],
  });
}

/**
 * The three-column caption table: parties | § | court. No borders except a
 * hairline along the bottom, which rules the caption off from the title.
 * `left` and `right` are arrays of captionLine(); the § column is built to
 * match the taller side.
 */
function captionTable(left, right) {
  const none = { style: BorderStyle.NONE, size: 0, color: 'auto' };
  const rule = { style: BorderStyle.SINGLE, size: 4, color: 'auto' };
  const borders = { top: none, bottom: rule, left: none, right: none, insideHorizontal: none, insideVertical: none };
  const rows = Math.max(left.length, right.length);
  const section = [];
  for (let i = 0; i < rows; i++) section.push(captionLine('§'));
  const cell = (children, width) => new TableCell({
    width: { size: width, type: WidthType.DXA },
    children,
  });
  return new Table({
    width: { size: CAPTION_COLS.reduce((a, b) => a + b, 0), type: WidthType.DXA },
    columnWidths: CAPTION_COLS,
    layout: TableLayoutType.FIXED,
    borders,
    rows: [new TableRow({ children: [
      cell(left, CAPTION_COLS[0]),
      cell(section, CAPTION_COLS[1]),
      cell(right, CAPTION_COLS[2]),
    ] })],
  });
}

/** The firm's signature block. Pass the attorney and the role line; nothing else varies. */
function signatureBlock({
  attorney = '[ATTORNEY NAME]',
  barNo = '[BAR NO.]',
  title = 'Managing Attorney',
  role = 'Counsel for Plaintiff [CLIENT NAME]',
  dated = null,           // e.g. 'September 24, 2026' or null for no date line
} = {}) {
  const line = (text) => new Paragraph({ style: S.SignatureBlock, children: [new TextRun(text)] });
  return [
    new Paragraph({
      style: S.Closing,
      children: [new TextRun(dated ? `Dated: ${dated}` : ''), new TextRun({ children: [new Tab(), 'Respectfully submitted,'] })],
    }),
    line(`By: /s/ ${attorney}`),
    line(attorney),
    line(`Texas Bar No. ${barNo}`),
    line(title),
    new Paragraph({ style: S.SignatureBlock, children: [new TextRun({ text: '[FIRM NAME]', style: C.FirmName })] }),
    line('[STREET ADDRESS]'),
    line('[CITY], Texas [ZIP]'),
    line('Phone/Fax: [PHONE]'),
    line('Email: [EMAIL]'),
    new Paragraph({ style: S.SignatureRole, children: [new TextRun(role)] }),
  ];
}

// ---------------------------------------------------------------------------
// finalize() — patch what docx-js cannot express
// ---------------------------------------------------------------------------

/**
 * docx-js writes a stray <w:pStyle w:val="ListParagraph"/> inside any paragraph
 * STYLE that carries numbering (invalid in a style definition), and it cannot
 * link a numbering level back to its style (Word's "Link level to style").
 * Both are fixed here on the packed bytes. Also converts to a .dotx when asked.
 *
 * @param {Buffer} buffer  the output of Packer.toBuffer(doc)
 * @param {{template?: boolean}} opts  template: true → Word template (.dotx) content type
 * @returns {Promise<Buffer>}
 */
async function finalize(buffer, opts = {}) {
  const JSZip = require('jszip');
  const zip = await JSZip.loadAsync(buffer);

  let stylesXml = await zip.file('word/styles.xml').async('string');
  stylesXml = stylesXml.replace(/<w:pStyle w:val="ListParagraph"\/>/g, '');
  // Pressing Enter after a heading should start a Body Text paragraph, not Normal.
  for (const heading of ['Heading1', 'Heading2', 'Heading3']) {
    stylesXml = stylesXml.replace(
      new RegExp(`(<w:style [^>]*w:styleId="${heading}"[^>]*>(?:(?!</w:style>).)*?)<w:next w:val="Normal"/>`, 's'),
      `$1<w:next w:val="${S.BodyText}"/>`,
    );
  }
  zip.file('word/styles.xml', stylesXml);

  const numFile = zip.file('word/numbering.xml');
  if (numFile) {
    let numXml = await numFile.async('string');
    numXml = linkLevelToStyle(numXml, '%1.', 0, S.BodyNumbered);
    numXml = linkLevelToStyle(numXml, '(%2)', 1, S.BodyLettered);
    numXml = linkLevelToStyle(numXml, '•', 0, S.BlockQuoteBullet, 2160);
    zip.file('word/numbering.xml', numXml);
  }

  if (opts.template) {
    let ct = await zip.file('[Content_Types].xml').async('string');
    ct = ct.replace(
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml',
      'application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml',
    );
    zip.file('[Content_Types].xml', ct);
  }

  return zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
}

// Insert <w:pStyle> into the first <w:lvl> whose lvlText matches, at the
// schema-mandated position (after numFmt). `leftIndent` disambiguates bullets.
function linkLevelToStyle(xml, lvlText, ilvl, styleId, leftIndent) {
  const esc = lvlText.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const re = new RegExp(`<w:lvl w:ilvl="${ilvl}"[^>]*>(?:(?!</w:lvl>).)*?<w:lvlText w:val="${esc}"/>(?:(?!</w:lvl>).)*?</w:lvl>`, 'gs');
  return xml.replace(re, (block) => {
    if (leftIndent !== undefined && !block.includes(`w:left="${leftIndent}"`)) return block;
    if (block.includes('<w:pStyle ')) return block;
    return block.replace(/(<w:numFmt w:val="[^"]+"\/>)/, `$1<w:pStyle w:val="${styleId}"/>`);
  });
}

module.exports = {
  FONT, FONT_SEMIBOLD, FONT_BLACK, FONT_FIRM, SIZE, SIG_INDENT, PAGE, MARGIN, TEXT_WIDTH, CAPTION_COLS,
  S, C, NUM_BODY, NUM_BULLET,
  numbering, styles, sectionProperties, footer, captionLine, captionTable, signatureBlock, finalize,
};
