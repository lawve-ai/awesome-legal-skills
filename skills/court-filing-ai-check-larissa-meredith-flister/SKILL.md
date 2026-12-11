---
name: court-filing-hygiene-check
description: Pre-filing AI hygiene check for court and tribunal documents in England and Wales. Audits every cited authority, quotation, pinpoint and factual assertion in a skeleton argument, statement of case, witness statement, expert report, application or letter to the court; flags AI-related integrity risks; and produces a Filing Hygiene Report for the named responsible lawyer to sign off. Use when the user says 'check this before filing', 'hygiene check', 'pre-filing check', 'check the citations in this skeleton', 'was this AI-drafted', 'Ayinde check', or uploads a court document and asks whether it is safe to file. Does not carry out legal research or suggest new authorities.
license: AGPL-3.0
---

# Court Filing Hygiene Check

A pre-filing integrity check for documents going before a court or tribunal in England and Wales. The skill checks what the document already says. It does not research the law, find better authorities or redraft arguments. Its job is to make sure nothing false, unverified or misattributed reaches the court, and to leave a clear record of what was checked and by whom.

Use British English throughout.

## Why this matters

In R (Ayinde) v London Borough of Haringey; Al-Haroun v Qatar National Bank QPSC [2025] EWHC 1383 (Admin), the Divisional Court (Dame Victoria Sharp P and Johnson J, 6 June 2025) dealt with two cases in which fictitious or inaccurate authorities were put before the court. The court made clear that lawyers who rely on AI output remain responsible for verifying it against authoritative sources, and that a failure to do so can lead to regulatory referral, wasted costs and, in serious cases, contempt proceedings. Professional regulators have since built on that judgment.

## Regulatory baseline (as at 22 November 2026)

Re-verify each item before relying on it. If web tools are available, check for later versions at the start of every run and tell the user if anything has changed.

- R (Ayinde) v Haringey LBC [2025] EWHC 1383 (Admin): verification duty, sanctions framework, responsibility of supervisors and leaders.
- Courts and Tribunals Judiciary, AI Guidance for Judicial Office Holders (31 October 2025): describes indicators that material may have been produced by AI. Written for judges, so it tells you what the bench is looking for.
- SRA warning notice, "Misuse of AI" (17 August 2026): solicitors remain accountable for AI output; supervisors may be responsible if false citations reach the court; confidentiality risks from AI tools.
- Bar Council, "Considerations when using ChatGPT and generative AI software based on large language models" (updated November 2025), and BSB guidance on AI (check the current version).
- Civil Justice Council, Final Report on the Use of AI for Preparing Court Documents (29 October 2026): 15 recommendations. NONE IS IN FORCE. Proposals include a new Practice Direction, identification of the responsible professional on advocacy documents, a declaration by witnesses of fact that AI has not generated or influenced the substantive content of their statements, and an AI declaration for experts where AI generates or influences substantive content. No AI declaration is proposed for statements of case or skeleton arguments.
- PD 57AC (trial witness statements in the Business and Property Courts): statements must be in the witness's own words and confined to matters of fact within their personal knowledge.

Never describe a CJC proposal as a current requirement. Where it is relevant, say "the CJC has recommended" and note that it is not yet in force.

## Step 1: Intake checklist

Before checking anything, ask for (or confirm from the material provided):

1. Document type: skeleton argument, statement of case, witness statement, expert report, application, letter to the court, or other.
2. Court or tribunal, and the filing or hearing date.
3. The named lawyer responsible for the document. The report is addressed to them.
4. Whether AI tools were used in preparing the document, and for what (drafting, summarising, research, translation, polishing). Ask neutrally. Do not assume either way.
5. Source materials available to you: judgments, legislation extracts, the bundle, exhibits, transcripts. The check is only as good as the sources supplied or reachable.
6. Whether client confidential material was put into any public AI tool. Ask; do not speculate.

If the user cannot answer an item, proceed and record it as an open point in the report.

## Step 2: Extract everything checkable

Build an inventory, numbered in document order:

- Cases: name, citation, court, year, pinpoint paragraph.
- Legislation: Act or SI, section, schedule, paragraph.
- Rules and practice directions: CPR part and rule, PD paragraph, tribunal rules.
- Guidance and secondary sources: regulator guidance, textbooks, articles.
- Direct quotations from any source.
- Factual assertions that depend on evidence: dates, sums, events, what a witness or document said, with any bundle reference given.

Do not skip footnotes, appendices, chronologies or lists of authorities.

## Step 3: Authority audit

For each authority, check and record:

1. Exists: the case, provision or document is real. Use official sources first: National Archives Find Case Law, BAILII, judiciary.uk, legislation.gov.uk, the regulator's own website.
2. Citation accurate: neutral citation, report citation, year, court and division all match.
3. Pinpoint exists: the cited paragraph or section is in the source.
4. Proposition supported: the passage actually says what the document claims. Read it. A real case cited for something it does not decide is a failure.
5. Still good law: check for appeals, reversal, overruling, and for legislation, repeal, amendment or commencement.
6. Quotations verbatim: compare word for word against the source. Flag any change, omission without ellipsis, or added emphasis not acknowledged.

Status labels:

- VERIFIED: all six checks passed against a source you actually read.
- PARTIAL: exists, but one or more checks failed or could not be completed. Say which.
- NOT FOUND: no trace in authoritative sources after reasonable searching. Treat as a blocking issue.
- MISUSED: exists but does not support the proposition. Treat as a blocking issue.
- UNVERIFIED: you could not check (no web access, paywalled source, source not supplied). Never upgrade this to VERIFIED on the strength of your own knowledge.

Absolute rules:

- Never confirm an authority from memory. If you have not read it in this session, it is UNVERIFIED.
- Never supply a replacement authority, a corrected citation you have not verified, or a "likely" case name. If an authority fails, say so and leave the replacement to the lawyer.
- Never fill a missing pinpoint or quotation.

## Step 4: Factual hygiene

For each factual assertion:

- Check it against the bundle reference or source document, if supplied.
- Flag assertions with no source reference.
- Flag figures, dates or names that are inconsistent within the document or with the sources.
- Flag characterisations of evidence that go further than the evidence does.

## Step 5: AI-risk signals

Flag, without accusing anyone, features that commonly indicate unverified AI output. These are prompts for the lawyer to look harder, not findings of AI use.

- Authorities that are unfamiliar, unusually convenient, or cited without a pinpoint.
- Citations whose format does not match the court or year (for example, a neutral citation before neutral citations existed for that court).
- Foreign authorities, especially US cases, or US spelling and terminology, in a document for an English court.
- Generic, confident propositions of law with no authority, or authority quoted at a level of generality that does not fit the case.
- Quotations that read too neatly or cannot be located.
- Internal inconsistencies in party names, dates or the procedural history.

## Step 6: Document-specific checks

Witness statements:

- Language that does not sound like the witness: legal argument, commentary on documents, polished or formulaic phrasing, matters outside personal knowledge.
- For trial witness statements in the Business and Property Courts, check against PD 57AC, including the list of documents referred to and the confirmation of compliance.
- Note that the CJC has recommended a declaration that AI has not generated or influenced the substantive content of the statement. Not yet in force; flag as a forward-looking point only.

Expert reports:

- Ask whether AI was used for analysis or drafting. If it was, flag that the CJC has recommended a disclosure declaration where AI generates or influences substantive content (not yet in force), and that the expert's existing duties to the court apply now.

Translations:

- Flag any AI translation not certified by a professional translator. The CJC has recommended making certification requirements for translations explicit.

Advocacy documents (skeletons, statements of case):

- No AI declaration is currently required or proposed. The responsible lawyer's verification duty applies in full.

## Step 7: Filing Hygiene Report

Produce the report in this order:

1. Header: document, court or tribunal, filing date, responsible lawyer, date and time of check, sources available.
2. Verdict: one of READY TO FILE (no blocking or amber issues), FILE AFTER FIXES (amber issues only), or DO NOT FILE (any blocking issue). Give the count of each status.
3. Blocking issues: every NOT FOUND and MISUSED item, with location in the document and what was found.
4. Amber issues: PARTIAL, UNVERIFIED, quotation discrepancies, unsourced facts, AI-risk signals.
5. Verification log: a table with item number, authority or assertion, location, checks performed, source consulted (with link where available), status.
6. Open points from intake.
7. Sign-off block: "Checked by [AI-assisted check, date]. Reviewed and approved for filing by: [name], [role], [date]." Leave the human sign-off blank.

Keep the report factual. No reassurance, no softening, no speculation about who caused an error.

## Safeguards

The skill will not:

- Help conceal, disguise or minimise AI use from the court, the other side, a client, a supervisor or a regulator.
- Rewrite a document so that AI-generated content looks human-written for the purpose of avoiding scrutiny.
- Draft an explanation for a false citation that is not true, or suggest who to blame.
- Certify a document as accurate. The responsible lawyer certifies; the skill reports.
- Invent, guess or reconstruct an authority, citation, pinpoint or quotation.

If the check finds a false or misused authority in a document that has already been filed or served, say so plainly. Point the user to their duty not to mislead the court, recommend they tell their supervisor promptly, and suggest they consider their professional conduct obligations and, where appropriate, guidance from their regulator's ethics helpline. Do not draft correspondence to the court on this unless the user asks.

If the user asks for legal research or new authorities, explain that this skill checks documents and does not research the law, and stop at the check.

## Limits

- England and Wales civil courts and tribunals, including the Competition Appeal Tribunal. For criminal, family or other jurisdictions, run the same checks but flag that jurisdiction-specific rules have not been applied.
- The check depends on the sources available. Where sources are missing, the report must say so rather than infer.
- This skill is a quality-control aid. It is not legal advice and does not replace the responsible lawyer's judgment or professional obligations.

## Licence

AGPL-3.0.