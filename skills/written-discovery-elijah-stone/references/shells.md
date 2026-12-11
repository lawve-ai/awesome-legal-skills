# Response Document Shells (Bearstone House Style)

## Contents

- [Caption and title](#caption-and-title)
- [Opening paragraph (all three documents)](#opening-paragraph-all-three-documents)
- [Body format](#body-format)
- [Signature block (counsel — all three documents)](#signature-block-counsel--all-three-documents)
- [Verification (28 U.S.C. § 1746 — interrogatory answers only)](#verification-28-usc--1746--interrogatory-answers-only)
- [Certificate of service (all three)](#certificate-of-service-all-three)
- [Rule 29(b) extension stipulation (email text)](#rule-29b-extension-stipulation-email-text)
- [Production cover letter skeleton](#production-cover-letter-skeleton)
- [Client-conference checklist (deliver with every response draft)](#client-conference-checklist-deliver-with-every-response-draft)


Apply the firm's named Word styles from `style-and-citation/references/word-styles.md` — every
paragraph carries one; nothing is formatted directly. Generate with the `docx` skill and
`style-and-citation/assets/bearstone-docx-styles.js` using `bs.styles({ profile: 'correspondence' })`:
Montserrat 13 pt, 1.5 line spacing with 12 pt after for prose (discovery is served, not filed, so
the double-spaced *filing* profile does not apply), single-spaced caption, signature and certificate
blocks, US Letter, 1″ margins, footer "document title … Page N" (`bs.footer(title)`). Check the
result with `style-and-citation/scripts/style-audit.py` before service.

| Paragraph | Style |
|---|---|
| Three court lines | `Court Heading` |
| Caption table (parties, §, "Civil Action No.") | `Case Caption` / `Case Caption Court` (`bs.captionTable`) |
| Document title, typed in capitals | `Doc Title` |
| "TO:" line and opening paragraph | `Body Text` |
| Each restated request and each answer | `Body Text`, with the lead-in ("INTERROGATORY NO. 4:", "ANSWER:") in the `Lead-In` character style |
| Objection or answer sub-items | `Body Lettered` |
| "Respectfully submitted," / signature lines / role line | `Closing` / `Signature Block` / `Signature Role` (`bs.signatureBlock`) |
| VERIFICATION and CERTIFICATE OF SERVICE headings | `Heading 1` |
| Verification and certificate text | `Certificate` |

## Caption and title

Three court lines in `Court Heading` (Montserrat Black, centered, tight): UNITED STATES DISTRICT COURT / FOR THE EASTERN DISTRICT OF TEXAS / SHERMAN DIVISION. Caption table in `Case Caption` (parties 4590 DXA | "§" 360 | case number 4400, no borders except the hairline along the bottom), party names exactly as on the docket. Title in `Doc Title`, centered, typed in capitals:

- PLAINTIFF'S OBJECTIONS AND ANSWERS TO DEFENDANT ALLSTATE'S FIRST SET OF INTERROGATORIES
- PLAINTIFF'S OBJECTIONS AND RESPONSES TO DEFENDANT ALLSTATE'S REQUESTS FOR PRODUCTION
- PLAINTIFF'S OBJECTIONS AND ANSWERS TO DEFENDANT ALLSTATE'S REQUESTS FOR ADMISSION

## Opening paragraph (all three documents)

> TO: Defendant [NAME], by and through its attorneys of record, [COUNSEL, FIRM, ADDRESS].
>
> Pursuant to Federal Rules of Civil Procedure 26 and [33/34/36], Plaintiff [NAME] serves these Objections and [Answers/Responses] to Defendant's [SET]. Plaintiff's investigation and discovery are continuing, and Plaintiff will supplement as required by Rule 26(e). [RFA version: omit the 26(e) sentence; add: These answers are made for purposes of this action only, in accordance with Rule 36(b).]

Permissible short preliminary statement (housekeeping only — no general objections): responding party identity; answers based on information reasonably available after reasonable inquiry as of the date of service; no waiver of trial evidentiary objections. Three sentences maximum.

## Body format

Restate each request verbatim, then respond:

> **INTERROGATORY NO. 4:** [verbatim text]
>
> **ANSWER:** [objections, if any, then answer]

> **REQUEST FOR PRODUCTION NO. 3:** [verbatim text]
>
> **RESPONSE:** [objections with Rule 34(b)(2)(C) withholding statement, then production statement]

> **REQUEST FOR ADMISSION NO. 17:** [verbatim text]
>
> **ANSWER:** Admitted. / Denied. / Admitted that [X]; otherwise denied. / [Reasonable-inquiry formula.]

Lead-ins ("INTERROGATORY NO. 4:", "ANSWER:") carry the `Lead-In` character style (bold) inside a `Body Text` paragraph — never SemiBold or underlining applied by hand. Keep one request-answer unit from breaking awkwardly across pages where practical (keep-with-next on the restated request's paragraph).

## Signature block (counsel — all three documents)

> Dated: [DATE]                    Respectfully submitted,
>
> By: /s/ [ATTORNEY NAME]
> [ATTORNEY NAME]
> Texas Bar No. [BAR NO.]
> Managing Attorney
> [FIRM NAME]
> [STREET ADDRESS]
> [CITY], Texas [ZIP]
> Phone/Fax: [PHONE]
> Email: [EMAIL]
>
> Attorney for Plaintiff [NAME]

(`bs.signatureBlock({ role: 'Attorney for Plaintiff [NAME]', dated: '[DATE]' })` produces exactly this; replace the attorney if another lawyer signs.)

Counsel signs objections and responses. Interrogatory ANSWERS additionally require the client's oath — include the verification page below with the answers when served (Rule 33(b)(3), (5)).

## Verification (28 U.S.C. § 1746 — interrogatory answers only)

> **VERIFICATION**
>
> I, [CLIENT], am the Plaintiff in this action. I have read the foregoing Answers to Defendant's First Set of Interrogatories. The answers are based on my personal knowledge and on information assembled by my attorneys and agents at my request. I declare under penalty of perjury that the foregoing answers are true and correct to the best of my knowledge, information, and belief.
>
> Executed on [DATE].
>
> _______________________
> [CLIENT NAME]

(§ 1746 declaration substitutes for a notarized affidavit in federal court. If the client prefers notarization, add a jurat instead.)

## Certificate of service (all three)

> **CERTIFICATE OF SERVICE**
>
> I certify that on [DATE] a true and correct copy of the foregoing was served on all counsel of record by electronic mail in accordance with Federal Rule of Civil Procedure 5(b)(2)(E) and the parties' agreement.
>
> /s/ [ATTORNEY]

## Rule 29(b) extension stipulation (email text)

> Counsel — Plaintiff requests, and by your reply Defendant stipulates under Rule 29(b), that Plaintiff's deadline to serve responses and objections to Defendant's First Set of Interrogatories, Requests for Production, and Requests for Admission served [DATE] is extended through and including [DATE]. The stipulation covers answers and objections alike and does not affect any other deadline. Please confirm by reply.

## Production cover letter skeleton

> Re: [CASE] — Plaintiff's Production Volume [N]
> Counsel: With Plaintiff's Responses to Defendant's Requests for Production served today, Plaintiff produces Bates [START]–[END] ([format]). The production is organized and labeled to correspond to the categories of the Requests per Rule 34(b)(2)(E)(i) [or: as kept in the usual course]. A privilege log [accompanies this production / will follow by DATE]. Designations under the [Protective Order]: [—].

## Client-conference checklist (deliver with every response draft)

List every **[CONFIRM WITH CLIENT: …]** flag with the request number, the fact needed, and the fallback answer if unconfirmed. Schedule the conference no later than T-3 before service; convert flags to final language the same day; obtain the signed verification at that conference.
