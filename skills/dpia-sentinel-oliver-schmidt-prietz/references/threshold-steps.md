# Threshold steps: the law behind each step

Read this file when you run the threshold mode, or the first part of the full
mode. The steps keep the order of `SKILL.md`. "Read" dates: each source below
was read in its official text on 2026-12-20 unless the line says otherwise;
where a text could not be read, the line says "not checked".

## Contents
1. Does the GDPR apply, and to whom (Arts. 2 and 3)
2. Public or non-public body
3. The exception of Art. 35(10)
4. The three cases of Art. 35(3)
5. The national lists
6. The nine criteria of WP 248
7. The outcome and the written reason
8. What follows in Germany
9. The AI switch

## 1. Does the GDPR apply, and to whom (Arts. 2 and 3)

The scope gate has two parts. Run both before the other steps. A connecting
fact you do not know is an **open point**: never write "the GDPR does not
apply" because a fact is missing.

**First, material scope (Art. 2).** All of these must hold (Regulation (EU)
2016/679, EUR-Lex ELI 2016/679, read 2026-12-20):

- There is personal data. Art. 4(1): "any information relating to an identified
  or identifiable natural person".
- Art. 2(1): the Regulation "applies to the processing of personal data wholly
  or partly by automated means and to the processing other than by automated
  means of personal data which form part of a filing system or are intended to
  form part of a filing system".
- No exclusion of Art. 2(2) applies. The four exclusions are: (a) an activity
  outside the scope of Union law; (b) Member States' activities under Chapter 2
  of Title V TEU; (c) "by a natural person in the course of a purely personal or
  household activity"; (d) competent authorities for criminal law enforcement
  and public security. Point (c) is the household exemption.

**Then the territory (Art. 3).** Look at the processing and at each party
separately. Why: the GDPR can apply to one party's processing and not to
another's.

- Art. 3(1) (read 2026-12-20): the GDPR "applies to the processing of personal
  data in the context of the activities of an establishment of a controller or
  a processor in the Union, regardless of whether the processing takes place in
  the Union or not." Where the servers stand is therefore no connecting factor
  under Art. 3(1).
- Art. 3(2): a controller or processor not established in the Union is caught
  for data subjects in the Union where the processing relates to "the offering
  of goods or services" to them, or to "the monitoring of their behaviour as
  far as their behaviour takes place within the Union".
- Online collection alone is not "monitoring". EDPB Guidelines 3/2018 on
  territorial scope, section 2(c), p. 20 (read 2026-12-20): "The EDPB does not
  consider that any online collection or analysis of personal data of
  individuals in the EU would automatically count as 'monitoring'. It will be
  necessary to consider the controller's purpose for processing the data and,
  in particular, any subsequent behavioural analysis or profiling techniques
  involving that data."
- Art. 3(3): a controller not established in the Union, "in a place where
  Member State law applies by virtue of public international law".
- A processor in the EU does not by itself bring its client under the GDPR.
  EDPB Guidelines 3/2018 on territorial scope, example 7 (read 2026-12-20): a
  Mexican retailer serving only the Mexican market uses a processor in Spain;
  the retailer's processing "is therefore not subject to the GDPR", while the
  processor's processing "will fall within the scope of the GDPR by virtue of
  Art 3(1)".
- Iceland, Liechtenstein and Norway: the GDPR applies there through the EEA
  Agreement. Not checked here (EEA Joint Committee Decision No 154/2018 was not
  read); if only one of these states is concerned, say so and name its
  authority.
- If you have found that none of Art. 2 and Art. 3(1) to (3) lets the GDPR
  apply, say that the EU GDPR does not govern this processing and stop. For a
  UK-only processing name the UK GDPR and the Information Commissioner's Office
  (ICO) as the regime to look at; this skill does not cover it. If a fact is
  missing, write an open point instead (blocking, if the missing fact decides
  whether the GDPR applies at all).

## 2. Public or non-public body

Ask it; never guess it. The result head carries `body_type`.

- Germany: the DSK list in `jurisdictions/de-dsk.md` covers the non-public
  sector only. For a German public body write "not checked for public bodies",
  name the competent data protection supervisory authority
  (Datenschutzaufsichtsbehörde) as the official body to ask, and give no
  answer on a national list. Which authority is competent for the body was
  not checked here.
- Other countries: treat a public body the same way unless the country file
  says that its list covers public bodies.
- Art. 55(2) (read 2026-12-20): where processing is carried out by public
  authorities or private bodies acting on the basis of Art. 6(1)(c) or (e),
  "the supervisory authority of the Member State concerned shall be
  competent. In such cases Article 56 does not apply."

## 3. The exception of Art. 35(10)

Art. 35(10) (read 2026-12-20): "Where processing pursuant to point (c) or (e)
of Article 6(1) has a legal basis in Union law or in the law of the Member
State to which the controller is subject, that law regulates the specific
processing operation or set of operations in question, and a data protection
impact assessment has already been carried out as part of a general impact
assessment in the context of the adoption of that legal basis, paragraphs 1 to
7 shall not apply unless Member States deem it to be necessary to carry out
such an assessment prior to processing activities."

All five must hold: (1) the basis is Art. 6(1)(c) or (e); (2) a Union or
Member State law is the legal basis; (3) that law regulates this specific
processing; (4) an impact assessment was already made when the law was
adopted; (5) the Member State has not required a new one. WP 248 rev.01 lists
the same exception (section III.B, pp. 12-13, read 2026-12-20). The exception
displaces only paragraphs 1 to 7 of Art. 35 (the quoted text; WP 248 footnote
27, p. 17: "Article 35(10) explicitly excludes only the application of article
35 paragraphs 1 to 7."): paragraphs 8 to 11 (codes of conduct, views of data
subjects, the review duty) stay.

German example: s. 307(1) sentences 3 and 4 SGB V (gesetze-im-internet.de, read
2026-12-20) say that Annex 2 contains "eine Datenschutz-Folgenabschätzung nach
Artikel 35 Absatz 10" and that for the persons responsible concerned Art. 35(1)
to (7) GDPR and s. 38(1) sentence 2 BDSG do not apply. Annex 2 itself was not
read.

How to apply: first look at the legal basis. If the processing does not rest
on Art. 6(1)(c) or (e), the exception is not in play: say so with the reason
and go on to step 4; the outcome of the threshold check is then decided by
steps 4 to 7, not here. If the legal basis is not stated, record that as an
open point (not blocking, unless an Art. 6(1)(c) or (e) basis is likely) and go
on to step 4. If the exception is in play, ask for the law, the provision that
regulates this processing, the assessment made when it was adopted, and whether
the Member State requires a new one. **All five conditions must be shown.**
Only then write `assessment_required: not_required` with
`art35_10_exception: applies` and the reason in `no_reason` (name the law, its
provision and the assessment, and say why no new one is required); the check
program then gives a warning, not an error, next to a case of Art. 35(3), a
list match or an `open` value. Without a reason it reports an error in every
case. If any condition is not shown, including "the Member State has not
required an assessment", write `assessment_required: open` and a **blocking**
open point "Art. 35(10): the controller or the officer shows the law, the
assessment made when it was adopted, and that no new assessment is required";
the result stays a draft and the exception is not relied on until it is shown.
Also in WP 248 (p. 12, read 2026-12-20): a processing checked by a supervisory
authority before May 2018 under conditions that have not changed needs no
assessment yet.

## 4. The three cases of Art. 35(3)

Art. 35(3) (read 2026-12-20): an assessment "shall in particular be required in
the case of": (a) "a systematic and extensive evaluation of personal aspects
relating to natural persons which is based on automated processing, including
profiling, and on which decisions are based that produce legal effects
concerning the natural person or similarly significantly affect the natural
person"; (b) "processing on a large scale of special categories of data
referred to in Article 9(1), or of personal data relating to criminal
convictions and offences referred to in Article 10"; (c) "a systematic
monitoring of a publicly accessible area on a large scale".

- If one case applies, the assessment is required. No balancing against the
  number of criteria. The only exception is step 3. If a case cannot yet be
  excluded (a fact is missing), write `art35_3_case: open`; the outcome is then
  `open` or `required`, never `not_required`.
- "Large scale" has no fixed number. WP 248 (criterion 5, read 2026-12-20)
  names four factors: number of data subjects (as a number or as a share of
  the relevant population), volume or range of data, duration or permanence,
  geographical extent. Never quote a number.
- "Publicly accessible area" (WP 248 footnote 15, read 2026-12-20): "any place
  open to any member of the public, for example a piazza, a shopping centre, a
  street, a market place, a train station or a public library". A warehouse
  that only staff enter is not such a place; then (c) does not apply, but
  criteria 3 and 7 (step 6) usually do.
- "Systematic" (WP 248 footnote 15): occurring according to a system;
  pre-arranged, organised or methodical; part of a general plan for data
  collection; carried out as part of a strategy.

## 5. The national lists

Each authority makes its own list: Art. 35(4) (read 2026-12-20) says "The
supervisory authority shall establish and make public a list of the kind of
processing operations which are subject to the requirement for a data
protection impact assessment". Art. 55(1): each authority is competent "on the
territory of its own Member State". Art. 56(1): the authority of the main
establishment or of the single establishment is competent as lead authority
"for the cross-border processing".

No official text read says which Member State's list governs when one
processing touches several states, and none says that the strictest list
wins (the earlier rules of this skill on that point had no official source and
are withdrawn). Say this plainly to the user. So do this:

1. Name the competent authority under Art. 55 and 56 (normally the lead
   authority of the controller's main or single establishment) and check
   **its** list, using the country file. This is "the list of the competent
   (lead) authority", not "the list that applies in law". This result goes into
   `national_list_match`.
2. Then, **apart and marked as a precaution**, check a stricter list of another
   state concerned if a country file exists and the processing touches that
   state (data subjects or an establishment there). Say plainly: "This is a
   precaution, not a duty derived from an official text. You decide." The
   result records the user's choice and the reason.
3. If a state has no file: write "not reproduced here", name the authority,
   point to the EDPB register of decisions
   (edpb.europa.eu, consistency findings, register of decisions) and the
   authority's own site, and offer the online check (`intake.md`). Never
   answer from memory.

Which authority to consult under Art. 36 is a separate question: for
cross-border processing with a lead authority, the lead authority (Art. 56(6),
EDPB Guidelines 8/2022 paras. 19 and 21); for local processing or Art. 55(2)
cases, the local authority. Detail and sources: `consultation-art36.md` section
1. Let the user confirm with the authority.

Use each entry as the country file numbers it and with its own conditions
(e.g. DE nos. 1 and 2 need a further WP 248 criterion; IE entries apply where a
documented screening indicates likely high risk; IT no. 7 needs another
criterion; PL is a table that works with two criteria). If the list was read
but a fact or an entry's own condition is not confirmed, write
`national_list_match: open` (not `not_checked`, which means no list was read);
the outcome is then `open` or `required`, never `not_required`. A list is not
exhaustive: no match does not mean "not required". A list can be amended:
always say which version and date you used.

Exemption lists: Art. 35(5) lets an authority publish a list of processing for
which no assessment is required. This skill reproduces none. WP 248 (p. 13,
read 2026-12-20) says that such an exemption holds only if the processing
"falls strictly within the scope of the relevant procedure mentioned in the
list and continues to comply fully with all the relevant requirements of the
GDPR". If the user relies on an exemption, send them to the authority's
official list and write "exemption list not checked here".

Which lists changed since the dates in the files was not checked (see each
file).

## 6. The nine criteria of WP 248

WP 248 rev.01 (Article 29 Working Party, adopted 4 April 2017, revised 4
October 2017, endorsed by the EDPB; read 2026-12-20) lists nine criteria; the
text of each is in `edpb-criteria.md`. For each criterion write **met**,
**not met** or **unknown**, with the fact it rests on and the source. Do not
leave one out. Points that went wrong before:

- Criterion 4: criminal convictions and offences are Art. 10 data, a separate
  article; they are not "special categories" under Art. 9(1). Biometric data
  fall under Art. 9(1) only when processed "for the purpose of uniquely
  identifying a natural person" (Art. 9(1), read 2026-12-20). WP 248 puts
  Art. 9 and Art. 10 data together under criterion 4.
- Criterion 2: Art. 22(1) covers a "decision based solely on automated
  processing". "Mostly automated" is not the wording. A score a third party
  draws strongly on can count: CJEU, judgment of 7 December 2023, C-634/21,
  para. 73 (read 2026-12-20): the automated establishment of a probability
  value on a person's ability to meet payment commitments "constitutes
  'automated individual decision-making' ... where a third party ... draws
  strongly on that probability value". WP 248 itself ties criterion 2 to
  Art. 35(3)(a), not to Art. 22. A human in the loop does not remove criterion
  2 or Art. 35(3)(a): WP 251 rev.01, section VI, p. 29 (read 2026-12-20) takes
  Art. 35(3)(a) to "apply in the case of decision-making including profiling
  with legal or similarly significant effects that is not wholly automated, as
  well as solely automated decision-making defined in Article 22(1)". Test
  Art. 22 separately. The exceptions of Art. 22(2) to (4) are in
  `edpb-criteria.md` criterion 2.
- Criterion 7: WP 248 names "employees" among the vulnerable data subjects and
  adds "any case where an imbalance in the relationship between the position
  of the data subject and the controller can be identified" (p. 10, read
  2026-12-20; wording in `edpb-criteria.md`). Count it whenever staff are the
  data subjects. WP 248 does not name job applicants; whether they are
  vulnerable rests on the imbalance wording and is decided on the facts.
- Criterion 6: matching or combining datasets counts "in a way that would
  exceed the reasonable expectations of the data subject".

## 7. The outcome and the written reason

WP 248 (p. 11, read 2026-12-20): "In most cases, a data controller can consider
that a processing meeting two criteria would require a DPIA to be carried out."
Also: "in some cases, a data controller can consider that a processing meeting
only one of these criteria requires a DPIA." So: two or more criteria point to
"required"; one criterion can still lead to "required".

A controller may conclude "not required" although two or more criteria are
met. WP 248 (p. 12, read 2026-12-20): "the controller should justify and
document the reasons for not carrying out a DPIA, and include/record the views
of the data protection officer." So:

- "Not required" with two or more criteria: write the reason in `no_reason`
  and record the officer's views, or say that no officer is designated. The
  check program gives a warning with a reason and an error without one.
- If the user gives a reason, test it against each criterion met: does it deal
  with purpose, scale, duration, access? Count the criteria from
  `edpb-criteria.md`, not from the user's count. If you find more criteria, or
  a list entry is `open`, write the outcome the facts support (`required` or
  `open`), keep the user's view and reason on record, and say why you differ.
- Record the officer's view: `officer_advice` and `officer_advice_date` may be
  given in the head in threshold mode too; or say that no officer is designated.
- Write the result as `required`, `not_required` or `open`. Use `open` when a
  fact is missing and name the fact.
- Whatever the outcome, review it when the risk changes: Art. 35(11) (read
  2026-12-20): "Where necessary, the controller shall carry out a review ...
  at least when there is a change of the risk represented by processing
  operations." Every threshold result names this occasion (section 1 of the
  result: "review when the risk changes, Art. 35(11)").

## 8. What follows in Germany

Only for a non-public controller. Two separate checks; the works council check
does not depend on the assessment being required.

**Works council.** s. 87(1) no. 6 BetrVG (gesetze-im-internet.de, read
2026-12-20): the works council has a right of co-determination, where no law or
collective agreement regulates the matter, in "Einführung und Anwendung von
technischen Einrichtungen, die dazu bestimmt sind, das Verhalten oder die
Leistung der Arbeitnehmer zu überwachen". Run this check whenever staff are
involved, whether or not an assessment is required. The trigger: a works
council exists, no statute or collective agreement regulates the matter, and the
equipment is objectively suited to monitor behaviour or performance. BAG,
decision of 16 July 2024, 1 ABR 16/23, para. 25 (bundesarbeitsgericht.de, read
2026-12-20): technical equipment is "bestimmt" to monitor "wenn sie objektiv
geeignet sind, Verhaltens- oder Leistungsinformationen über den Arbeitnehmer zu
erheben und/oder aufzuzeichnen. Auf die subjektive Überwachungsabsicht des
Arbeitgebers kommt es nicht an". Where the trigger is met, add a stop:
co-determination before introduction and use. If no agreement is reached, the
conciliation board decides and its award "ersetzt die Einigung zwischen
Arbeitgeber und Betriebsrat" (s. 87(2) BetrVG, read 2026-12-20). Whether a given
system meets the trigger was not checked beyond this wording; say so. If no
works council exists, record that fact; whether another body or duty replaces it
was not checked.

**Data protection officer.** s. 38(1) sentence 2 BDSG (gesetze-im-internet.de,
read 2026-12-20), which applies when an assessment is required (this includes
the case where a national list entry matches): "Nehmen der Verantwortliche oder
der Auftragsverarbeiter Verarbeitungen vor, die einer
Datenschutz-Folgenabschätzung nach Artikel 35 ... unterliegen, ... haben sie
unabhängig von der Anzahl der mit der Verarbeitung beschäftigten Personen
eine Datenschutzbeauftragte oder einen Datenschutzbeauftragten zu
benennen." The duty falls on the controller or the processor. Tell the user:
even a small employer needs an officer once the processing is subject to an
assessment. Exception: step 3 (s. 307(1) SGB V). The general designation duties
(Art. 37(1) GDPR; s. 38(1) sentence 1 BDSG: "in der Regel mindestens 20
Personen ständig mit der automatisierten Verarbeitung personenbezogener Daten")
exist apart from the assessment and are not examined here.

## 9. The AI switch

One switch, no examination of its own. Ask: "Is an AI system involved?" If yes:
"Is it high-risk, and is a fundamental rights impact assessment (FRIA) needed?"
Take the answer from the user or from the AI Act skills; do not classify the
system here, and do not examine prohibited practices here.

Source: Regulation (EU) 2024/1689, consolidated text of 27 July 2026 (including
Regulation (EU) 2026/1744), EUR-Lex ELI `reg/2024/1689/2026-07-27`, read
2026-12-20. The page says it "has no legal effect"; the Official Journal text
governs.

- High-risk system: the provider's information goes into the assessment.
  Art. 26(9): deployers "shall use the information provided under Article 13
  ... to comply with their obligation to carry out a data protection impact
  assessment under Article 35". If the information is missing, add the task
  "ask the provider for it".
- The plan of measures names the duties to inform workers and their
  representatives (Art. 26(7): deployers who are employers, before using a
  high-risk system at the workplace) and the persons concerned (Art. 26(11):
  deployers of Annex III systems that decide or assist in deciding on natural
  persons).
- The AI switch does not make the assessment mandatory by itself. That stays
  with Art. 35 GDPR. Art. 6(3) AI Act: an Annex III system that performs
  profiling of natural persons "shall always be considered to be high-risk".
- FRIA (Art. 27(1)): only for deployers that are bodies governed by public law
  or private entities providing public services, and for deployers of systems
  under Annex III points 5(b) and (c) (creditworthiness; life and health
  insurance), with the exception of Annex III point 2. If a FRIA is needed,
  finish the DPIA and add the task "make the FRIA". Art. 27(4): where a duty
  is already met by the DPIA, the FRIA "may include cross-references to the
  relevant sections of that data protection impact assessment or include
  relevant parts thereof".
- Dates (Art. 113(c)): Chapter III sections 1 to 3 (these include Art. 6(3),
  26 and 27) apply from 2 December 2027 for systems classified high-risk under
  Annex III and from 2 August 2028 for systems under Annex I. Before those
  dates, write these duties as preparation, not as a defect.
