// build-pleading-template.js
//
// Regenerates bearstone-pleading-template.docx and .dotx from
// bearstone-docx-styles.js. Run it after ANY change to the style module so the
// template the attorney opens in Word and the styles Claude generates stay identical.
//
//   cd <plugin>/skills/style-and-citation/assets
//   node build-pleading-template.js
//
// Requires the `docx` npm package (preinstalled where the docx skill runs;
// otherwise `npm install docx`).
//
// The body is a style sampler for a Texas original petition: every paragraph
// carries one of the named styles and nothing is directly formatted, so the
// file doubles as the reference for "what does each style look like".

'use strict';

const fs = require('fs');
const path = require('path');
const { Document, Packer, Paragraph, TextRun, FootnoteReferenceRun } = require('docx');
const bs = require('./bearstone-docx-styles.js');

const { S, C } = bs;
const p = (style, text) => new Paragraph({ style, children: [new TextRun(text)] });
const runs = (style, children) => new Paragraph({ style, children });
const lead = (leadIn, rest) => runs(S.BodyNumbered, [new TextRun({ text: leadIn, style: C.LeadIn }), new TextRun(rest)]);

const DOC_TITLE = "PLAINTIFF [NAME]'S ORIGINAL PETITION";

const caption = bs.captionTable(
  [
    bs.captionLine('[PLAINTIFF NAME],'),
    bs.captionLine('Plaintiff,', { emphasis: true }),
    bs.captionLine(''),
    bs.captionLine('v.'),
    bs.captionLine(''),
    bs.captionLine('[DEFENDANT NAME]; and'),
    bs.captionLine('[DEFENDANT NAME],'),
    bs.captionLine('Defendants.', { emphasis: true }),
  ],
  [
    bs.captionLine('IN THE DISTRICT COURT', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine('_____ JUDICIAL DISTRICT', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine('', { court: true }),
    bs.captionLine('[COUNTY] COUNTY, TEXAS', { court: true }),
  ],
);

const children = [
  p(S.CauseNo, 'CAUSE NO. ____________________'),
  caption,
  p(S.DocTitle, DOC_TITLE),
  p(S.Salutation, 'TO THE HONORABLE COURT:'),
  p(S.BodyText, 'Plaintiff [Name] ("Plaintiff") files this Original Petition against Defendants [Names] and respectfully shows the Court as follows. [Body Text: the opening paragraph and any unnumbered prose.]'),

  p(S.Heading1, 'Introduction'),
  p(S.BodyText, '[Body Text. Double-spaced, justified, first line indented one-half inch. Heading 1 above is typed in title case; the style sets it in capitals, centred, bold. The section letter — "A.", "B." — is typed as part of the heading text.]'),

  p(S.Heading1, 'A. Preliminary Allegations'),
  lead('Discovery Level. ', 'Plaintiff intends to conduct discovery under Level 3 of Tex. R. Civ. P. 190.4. [Body Numbered: the number comes from the style. The bold lead-in is the Lead-In character style.]'),
  lead('Statement of Relief Sought. ', 'Under Tex. R. Civ. P. 47(c), Plaintiff seeks monetary relief over $1,000,000. [Numbering runs continuously through the whole petition and never restarts at a section.]'),
  p(S.BodyNumbered, 'Plaintiff [Name] is an individual residing in [County] County, Texas. [Body Numbered without a lead-in.]'),

  p(S.Heading1, 'B. Factual Background'),
  p(S.Heading2, 'Heading 2 is a narrative sentence that states what the section proves, in bold italic.'),
  p(S.BodyNumbered, 'On [date], [what happened]. [Body Numbered.]'),
  p(S.BodyNumbered, 'The document said, in relevant part:'),
  p(S.BlockQuote, '[Block Quote: indented one inch on both sides, single-spaced, no quotation marks, for quotations over fifty words.]'),
  p(S.BlockQuoteBullet, '[Block Quote Bullet — a bulleted line inside a quotation]'),
  p(S.BlockQuoteBullet, '[Block Quote Bullet]'),
  runs(S.BodyText, [
    new TextRun({ text: 'Source Title Set in Small Caps', style: C.AuthorityTitle }),
    new TextRun(', Tex. Dep\'t of State Health Servs. (Aug. 13, 2024).'),
    new FootnoteReferenceRun(1),
    new TextRun(' [Body Text used for a source line under a quotation; the title carries the Authority Title character style.]'),
  ]),
  p(S.Heading3, 'Heading 3, if a sub-point is ever needed beneath a Heading 2, is italic only.'),
  runs(S.BodyNumbered, [
    new TextRun('A case name carries the Case Name character style: '),
    new TextRun({ text: 'Doe v. Roe', style: C.CaseName }),
    new TextRun(', 123 S.W.3d 456, 460 (Tex. App.—Dallas 2015, pet. denied).'),
  ]),

  p(S.Heading1, 'C. Causes of Action'),
  p(S.Heading2, 'Count I — [Claim] Against [Defendant]: [one sentence stating the wrong].'),
  p(S.BodyNumbered, 'Defendant owed Plaintiff a duty of [duty]. [Body Numbered.]'),
  p(S.BodyNumbered, 'Defendant breached that duty. Its agents, singly and in combination:'),
  p(S.BodyLettered, 'failed to [act]; [Body Lettered: the letter comes from the style and restarts under each numbered paragraph]'),
  p(S.BodyLettered, 'failed to [act]; and'),
  p(S.BodyLettered, 'failed to [act].'),
  lead('Proximate cause. ', 'Each of these acts and omissions was a proximate cause of Plaintiff\'s injuries. [Body Numbered resumes the count.]'),

  p(S.Heading1, 'D. Damages'),
  p(S.BodyNumbered, 'As a proximate result of Defendants\' conduct, Plaintiff has suffered and seeks:'),
  p(S.BodyLettered, 'past and future medical expenses;'),
  p(S.BodyLettered, 'past and future physical pain and mental anguish; and'),
  p(S.BodyLettered, 'past and future physical impairment.'),

  p(S.Heading1, 'E. Jury Demand'),
  p(S.BodyNumbered, 'Plaintiff demands a trial by jury on all issues so triable and tenders the jury fee.'),

  p(S.Heading1, 'F. Conclusion and Prayer for Relief'),
  p(S.BodyText, 'For these reasons, Plaintiff asks that Defendants be cited to appear and answer and that, on final trial, the Court enter judgment for Plaintiff for:'),
  p(S.BodyLettered, 'actual damages within the jurisdictional limits of this Court;'),
  p(S.BodyLettered, 'pre-judgment and post-judgment interest at the maximum rates allowed by law;'),
  p(S.BodyLettered, 'costs of court; and'),
  p(S.BodyLettered, 'all other relief, at law or in equity, to which Plaintiff is justly entitled.'),

  ...bs.signatureBlock({ role: 'Counsel for Plaintiff [Name]', dated: '[Month] [day], [year]' }),

  p(S.Heading1, 'Certificate of Service'),
  p(S.Certificate, 'I certify that on [date] a true and correct copy of this document was served on all counsel of record through the electronic filing manager under Tex. R. Civ. P. 21a. [Certificate: single-spaced, 12 pt after.]'),
  p(S.SignatureBlock, '/s/ [ATTORNEY NAME]'),
  p(S.SignatureBlock, '[ATTORNEY NAME]'),
];

const doc = new Document({
  creator: 'Bearstone Law, PLLC',
  title: 'Bearstone pleading template',
  description: 'Every paragraph carries a named house style. Do not apply direct formatting.',
  styles: bs.styles({ profile: 'filing' }),
  numbering: bs.numbering(),
  footnotes: {
    1: { children: [p(S.FootnoteText, '[Footnote Text: Montserrat 10 pt, single-spaced.]')] },
  },
  sections: [{
    properties: bs.sectionProperties(),
    footers: { default: bs.footer("Plaintiff's Original Petition") },
    children,
  }],
});

(async () => {
  const packed = await Packer.toBuffer(doc);
  const outDir = path.join(__dirname, '..', 'assets');
  const docx = await bs.finalize(packed);
  const dotx = await bs.finalize(packed, { template: true });
  fs.writeFileSync(path.join(outDir, 'bearstone-pleading-template.docx'), docx);
  fs.writeFileSync(path.join(outDir, 'bearstone-pleading-template.dotx'), dotx);
  console.log('wrote bearstone-pleading-template.docx (' + docx.length + ' bytes) and .dotx (' + dotx.length + ' bytes)');
})().catch((err) => { console.error(err); process.exit(1); });
