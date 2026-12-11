// complaint-generator.js
//
// Reference script for producing a federal complaint as a .docx in Bearstone
// Law's house style. Adapt the `config` block and the allegations for the case.
//
// Usage:
//   node complaint-generator.js [output.docx]
//
// Requires: docx (npm) — preinstalled where the docx skill runs; otherwise
// `npm install docx`.
//
// Every paragraph carries a named house style from the shared module
// skills/style-and-citation/assets/bearstone-docx-styles.js. Nothing here sets
// a font, size, weight, spacing or indent directly — the style does, so the
// document the attorney opens in Word behaves like one built from the firm template:
// press Enter after a heading and you are in Body Text; apply Body Numbered and
// the number appears; change a style once and every paragraph follows.
//
// What the module gives you:
//   bs.S.*            paragraph style IDs (CourtHeading, CaseCaption, DocTitle, Salutation,
//                     BodyText, BodyNumbered, BodyLettered, BlockQuote, Heading1/2/3,
//                     Closing, SignatureBlock, SignatureRole, Certificate, Footer)
//   bs.C.*            character style IDs (LeadIn, CaseName, Emphasis, AuthorityTitle, FirmName)
//   bs.captionTable   the parties | § | court table
//   bs.signatureBlock the firm's signature block
//   bs.footer         "title … Page N"
//   bs.finalize       REQUIRED last step — links numbering to styles, sets heading "next"

'use strict';

const fs = require('fs');
const path = require('path');
const { Document, Packer, Paragraph, TextRun } = require('docx');

// Resolve the shared style module from this file's place in the plugin tree.
const bs = require(path.join(__dirname, 'bearstone-docx-styles.js'));
const { S, C } = bs;

// ===== Case-specific configuration =====
// Adapt for the actual case.

const config = {
  district: 'EASTERN',         // 'NORTHERN' or 'EASTERN'
  division: 'SHERMAN',         // SHERMAN | MARSHALL | TYLER | TEXARKANA | LUFKIN | BEAUMONT | DALLAS | FORT WORTH | etc.
  documentTitle: "PLAINTIFF'S ORIGINAL COMPLAINT",
  footerTitle: "Plaintiff's Original Complaint",   // the footer sets it in small caps
  jury: true,
  plaintiff: { caption: '[PLAINTIFF NAME]', narrative: '[Plaintiff Name]' },
  defendant: { caption: '[DEFENDANT NAME]', narrative: '[Defendant Name]' },
  dated: '[Month] [day], [year]',
  outputPath: process.argv[2] || '/mnt/user-data/outputs/Plaintiff_Original_Complaint.docx',
};

// ===== Helpers — one paragraph, one style =====

const p = (style, text) => new Paragraph({ style, children: [new TextRun(text)] });
const body = (text) => p(S.BodyText, text);
const numbered = (text) => p(S.BodyNumbered, text);
const lettered = (text) => p(S.BodyLettered, text);
const heading = (text) => p(S.Heading1, text);        // "I. Nature of the Action" — numeral typed, style capitalizes
const count = (text) => p(S.Heading2, text);          // "Count One — [Claim Name]"
const leadIn = (lead, text) => new Paragraph({
  style: S.BodyNumbered,
  children: [new TextRun({ text: lead, style: C.LeadIn }), new TextRun(text)],
});

// ===== Court heading and caption =====

const courtHeading = [
  p(S.CourtHeading, 'IN THE UNITED STATES DISTRICT COURT'),
  p(S.CourtHeading, `FOR THE ${config.district} DISTRICT OF TEXAS`),
  p(S.CourtHeading, `${config.division} DIVISION`),
];

const caption = bs.captionTable(
  [
    bs.captionLine(`${config.plaintiff.caption},`),
    bs.captionLine('Plaintiff,', { emphasis: true }),
    bs.captionLine(''),
    bs.captionLine('v.'),
    bs.captionLine(''),
    bs.captionLine(`${config.defendant.caption},`),
    bs.captionLine('Defendant.', { emphasis: true }),
  ],
  [
    bs.captionLine('', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine('Civil Action No. ____________', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine(config.jury ? 'JURY TRIAL DEMANDED' : '', { court: true }),
  ],
);

// ===== Build document body =====

const children = [
  ...courtHeading,
  caption,
  p(S.DocTitle, config.documentTitle),
  p(S.Salutation, 'TO THE HONORABLE UNITED STATES DISTRICT JUDGE:'),
  body(`Plaintiff ${config.plaintiff.narrative} ("Plaintiff") files this Original Complaint against Defendant ${config.defendant.narrative} ("Defendant") and respectfully alleges as follows:`),

  // === Allegations ===
  // Replace this block with the case-specific narrative + counts. The
  // structure below illustrates the section pattern. Paragraph numbers come
  // from the Body Numbered style — never type them.

  heading('I. Nature of the Action'),
  numbered('[Short summary of the case.]'),

  heading('II. Parties'),
  numbered('[Plaintiff identity and citizenship.]'),
  numbered('[Defendant identity, citizenship, and service-of-process information.]'),

  heading('III. Jurisdiction and Venue'),
  leadIn('Subject-matter jurisdiction. ', '[28 U.S.C. § 1331 or § 1332 allegation.]'),
  leadIn('Personal jurisdiction. ', '[Personal jurisdiction allegation.]'),
  leadIn('Venue. ', '[28 U.S.C. § 1391; for the EDTX/NDTX division, cite 28 U.S.C. § 124.]'),

  heading('IV. Conditions Precedent'),
  numbered("All conditions precedent to Plaintiff's recovery have occurred or have been performed. See Fed. R. Civ. P. 9(c)."),

  heading('V. Factual Background'),
  numbered('[Chronological factual narrative — one paragraph per fact or fact-cluster.]'),

  heading('VI. Causes of Action'),
  count('Count One — [Claim Name]'),
  numbered('Plaintiff incorporates the foregoing paragraphs as if fully set forth herein.'),
  numbered('[Element 1 with supporting facts.]'),
  numbered('[Element 2 with supporting facts.]'),
  numbered('[Damages allegation tied to this count.]'),
  // Add additional counts as count(...) + numbered(...) allegations.

  heading('VII. Damages'),
  numbered("As a direct and proximate result of Defendant's conduct, Plaintiff has sustained the following damages:"),
  lettered('[Category of damages];'),
  lettered('[Category of damages];'),
  lettered('[Statutory penalties or multipliers, if applicable];'),
  lettered("[Reasonable and necessary attorney's fees under [statute]]; and"),
  lettered('[Pre-judgment and post-judgment interest at the maximum lawful rate].'),

  heading('VIII. Jury Demand'),
  numbered('Under Federal Rule of Civil Procedure 38(b) and the Seventh Amendment to the United States Constitution, Plaintiff demands a trial by jury on all issues so triable.'),

  heading('IX. Prayer for Relief'),
  body('For these reasons, Plaintiff respectfully requests that this Court enter judgment in favor of Plaintiff and against Defendant for:'),
  lettered('[Item];'),
  lettered('[Item]; and'),
  lettered('such other and further relief, at law or in equity, to which Plaintiff may show itself justly entitled.'),

  ...bs.signatureBlock({
    role: `Attorney for Plaintiff ${config.plaintiff.narrative}`,
    dated: config.dated,
  }),
];

// ===== Build & save =====

const doc = new Document({
  creator: 'Bearstone Law, PLLC',
  title: config.documentTitle,
  styles: bs.styles({ profile: 'filing' }),
  numbering: bs.numbering(),
  sections: [{
    properties: bs.sectionProperties(),
    footers: { default: bs.footer(config.footerTitle) },
    children,
  }],
});

(async () => {
  const bytes = await bs.finalize(await Packer.toBuffer(doc));
  fs.mkdirSync(path.dirname(config.outputPath), { recursive: true });
  fs.writeFileSync(config.outputPath, bytes);
  console.log('Wrote', config.outputPath, '(' + bytes.length + ' bytes)');
})().catch((err) => { console.error(err); process.exit(1); });
