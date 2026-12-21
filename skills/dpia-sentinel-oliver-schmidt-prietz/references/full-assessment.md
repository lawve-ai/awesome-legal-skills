# Full assessment: working order and the law behind it

Read this file when you run the full mode. It keeps the working order of the
earlier skill and adds what the official texts require. "Read" dates: each
source was read in its official text on 2026-12-20 unless the line says
otherwise.

## Contents
1. Working order
2. Description, necessity, proportionality (Art. 35(7)(a), (b))
3. The data protection officer
4. Views of data subjects (Art. 35(9))
5. Roles: joint controllers, processors, codes of conduct
6. Risks and measures
7. AI training and AI use
8. The residual risk assessment in words
9. After the assessment: consultation, recommendation, decision, review

## 1. Working order

Threshold (if not yet done) -> description -> asset inventory -> necessity ->
proportionality -> risks (tracks A and B) -> measures -> residual risk
assessment -> consultation check -> recommendation, decision record, review.
This is the logical order, not a rigid script: go faster with an experienced
user. If a measure changes the design of the processing, go back and say so.
WP 248 rev.01 (section III.D.a, read 2026-12-20): the assessment "should be
started as early as is practicable in the design of the processing operation"
and "is a continual process, not a one-time exercise".

Art. 35(1) says the assessment is carried out "prior to the processing". If
the processing has already started, add a stop or an open point saying so, and
still carry out the assessment.

Art. 35(7) (read 2026-12-20): the assessment contains at least (a) a systematic
description of the processing and its purposes, including the legitimate
interest where applicable; (b) an assessment of necessity and proportionality;
(c) an assessment of the risks to the rights and freedoms of data subjects;
(d) the measures envisaged, including safeguards, security measures and
mechanisms. Judge risks from the data subject's side (Art. 35(1), (7)(c)), not
the company's.

## 2. Description, necessity, proportionality (Art. 35(7)(a), (b))

- Use `intake.md` for the required facts. Ask, never assume.
- Asset inventory (EDPB template 2026, section 1.3): collect the assets whose
  compromise would plausibly affect data subjects: hardware, software,
  interfaces and models, staff, sites, organisational assets. Group them by
  module or layer.
- Necessity and proportionality are two gates before the measures. Necessity:
  is the processing effective and the least intrusive way? Proportionality:
  do the benefits justify the impact? Where the user wants a document in the
  EDPB format, the template sections 2 and 3 follow this order
  (`edpb-2026-template.md`).
- **Lawfulness checklist.** WP 248 rev.01, Annex 2, p. 22 (read 2026-12-20),
  says that necessity and proportionality are assessed (Art. 35(7)(b)) when the
  "measures envisaged to comply with the Regulation are determined (Article
  35(7)(d) and recital 90), taking into account":
  - "measures contributing to the proportionality and the necessity of the
    processing on the basis of": "specified, explicit and legitimate purpose(s)
    (Article 5(1)(b))"; "lawfulness of processing (Article 6)"; "adequate,
    relevant and limited to what is necessary data (Article 5(1)(c))"; "limited
    storage duration (Article 5(1)(e))";
  - "measures contributing to the rights of the data subjects": "information
    provided to the data subject (Articles 12, 13 and 14)"; "right of access and
    to data portability (Articles 15 and 20)"; "right to rectification and to
    erasure (Articles 16, 17 and 19)"; "right to object and to restriction of
    processing (Article 18, 19 and 21)"; "relationships with processors (Article
    28)"; "safeguards surrounding international transfer(s) (Chapter V)"; "prior
    consultation (Article 36)".

  Record each item as shown, not shown, or not applicable, with the fact. Add,
  as the skill's own steps drawn from the Regulation: where special categories
  are processed, the Art. 9(2) exception (Art. 9(1) prohibits the processing
  unless one applies); where criminal-conviction data are processed, the Art. 10
  authority (Art. 10: "under the control of official authority or when the
  processing is authorised by Union or Member State law providing for
  appropriate safeguards"); and alternatives considered.
- A legal basis under Art. 6 is needed in every case; for special categories
  also an exception under Art. 9(2). The two are separate hurdles (CJEU
  C-667/21, operative part point 3; carried over from the legal check of 17
  December 2026, not re-read in this run).
- **Missing legal basis is blocking.** If the Art. 6 basis, a needed Art. 9(2)
  exception or the Art. 10 authority is missing or not shown, write a
  **blocking open point**. The result is a draft, and the recommendation is
  never `proceed` or `proceed_with_conditions`: a start cannot be recommended
  on an unshown legal basis. Use `redesign_or_abandon`, written as provisional
  while the basis is only not yet shown, and say what must be shown to change
  it. The skill's own reasoning, not a quote: prior
  consultation under Art. 36 concerns the residual risk; it does not replace a
  missing legal basis.

## 3. The data protection officer

Sources: Art. 35(2): the controller "shall seek the advice of the data
protection officer, where designated, when carrying out a data protection
impact assessment". Art. 38(1): the officer is "involved, properly and in a
timely manner, in all issues which relate to the protection of personal data".
Art. 38(3): the officer "does not receive any instructions regarding the
exercise of those tasks" and "shall directly report to the highest management
level". Art. 39(1)(c): the officer gives "advice where requested as regards the
data protection impact assessment and monitor[s] its performance". WP 248
(section III.D.b, pp. 14-15): the advice "and the decisions taken by the
controller, should be documented within the DPIA". (All read 2026-12-20.)

What to do:

1. **Involve the officer early**, not at the end. Ask for the advice before the
   risk and measures part is final, and again on the result.
2. **Record** the advice with its date in the result (`officer_advice`,
   `officer_advice_date`) and what the controller decided on it
   (`officer_advice_followed`). The advice stands at the top of the result.
3. **The advice concerns a part:** record which part (`against_part`), and keep
   the rest of the advice (for example "in favour of the rest") in the text.
4. **No officer designated:** write `none_designated` and say so in the
   result. Art. 35(2) asks for advice only "where designated". In Germany see
   `threshold-steps.md` step 8 for the duty to designate (the check program
   gives a warning for a German non-public body with a required assessment and
   no officer). With `none_designated` or `not_asked` there is no advice, so
   leave out `officer_advice_date` and `officer_advice_followed`: a date or a
   "followed" value makes no sense without advice (the check program reports
   an error).
5. **The officer advises against:** there is no veto in the text of Arts. 35(2),
   38(3), 39(1)(c) and no automatism in this skill. If the controller goes
   ahead, require a written reason (`deviation_reason`) and who decided
   (`decided_by`). Recommend, as an internal standard and not as law, that
   senior management is involved.
6. **Offer "abandon" as one possible decision.** The EDPB explainer to its
   template (v1, 2026, a text under public consultation, not law), para. 49,
   lists among the reasons to abandon a processing that it was "advised by the
   DPO, data subjects or Supervisory Authority, etc.". Say that source when you
   offer the option.

## 4. Views of data subjects (Art. 35(9))

Art. 35(9): "Where appropriate, the controller shall seek the views of data
subjects or their representatives on the intended processing, without
prejudice to the protection of commercial or public interests or the security
of processing operations." WP 248 (pp. 14-15, read 2026-12-20): views can be
sought in various ways (for example a question to the staff representatives
or a survey); consent is "obviously not a way for seeking the views"; if the
final decision differs from the views, "its reasons for going ahead or not
should be documented"; and the controller "should also document its
justification for not seeking the views of data subjects".

Record in the result: whom you asked (or why nobody), what they said, and
where the decision differs, the reason.

## 5. Roles: joint controllers, processors, codes of conduct

- Joint controllers: Art. 26(1) (read 2026-12-20): they "in a transparent
  manner determine their respective responsibilities for compliance with the
  obligations under this Regulation" by an arrangement. Record who does what
  for the assessment.
- Processor: Art. 28(3)(f): the processor "assists the controller in ensuring
  compliance with the obligations pursuant to Articles 32 to 36". Record what
  the processor delivers (for example information on the system).
- Codes of conduct: Art. 35(8): compliance with approved codes of conduct under
  Art. 40 "shall be taken into due account". Ask whether one applies.
  The own 12-section format has rows for these roles (`templates.md`).

## 6. Risks and measures

- Risks: use `risk-catalog.md` (find the risks of this kind of processing) and
  `scoring.md` (scales, tracks A and B, matrix). The matrix is a working aid;
  a score decides nothing.
- Measures (Art. 35(7)(d)): name each measure and the risk it addresses. State
  whether it is in place, partly in place or only planned. Do not grade a
  security control here. Hand it to the `toms-art32` skill when the question
  becomes "is this control good enough, and is it real". Never count a planned
  measure as if it were in force, and never say that a measure is implemented
  unless the user shows it.

## 7. AI training and AI use

Look at both the development (training) and the use (deployment) of an AI
system. Do not assume that they are separate processing activities, and do not
assume that they are one. EDPB Opinion 28/2024 (read 2026-12-20), para. 64:
"the different stages within the development or deployment phases may
constitute the same or different processing activities"; para. 122: whether
the phases "involve separate purposes (thus constituting separate processing
activities) ... should be assessed on a case-by-case basis". Decide from the
purposes and the responsibilities. A deployer carries out the assessment for
its own processing (Art. 35(1)); the provider's information is an input
(Art. 26(9) AI Act, see `threshold-steps.md` step 9).

## 8. The residual risk assessment in words

After the matrix, answer one question in words: **does a high risk remain once
the measures are taken into account, including a rare but very grave harm?**

1. Name the measures the assessment relies on, and say in words what each one
   changes (which risk, which likelihood or severity). A link or a code alone
   is not enough.
2. Each measure that is not yet in place becomes a **condition before the
   start**, including each measure you propose yourself. The recommendation is
   then at most "proceed with conditions" (`proceed_with_conditions`).
   `measures_not_in_place` counts every measure the assessment relies on that
   is not yet in place (0 if it relies on none) and equals the number of
   conditions in the text.
3. If a high risk remains: the recommendation is "consult the authority before
   starting" (Art. 36) or "redesign or abandon". Never "proceed".
4. If you cannot tell yet: write `high_risk_remains: open`. The status is
   `draft`, the recommendation is written as provisional ("provisionally:
   proceed with conditions, if the residual-risk question is answered in the
   controller's favour"), and it is never plain `proceed` (the check program
   reports an error).
5. No level name decides. "High" and "Very High" in the matrix are both covered
   by this question; a low score does not settle it where the possible harm
   is very grave (EDPB template 2026, footnote 9: a risk may be non-acceptable
   even at low likelihood if the severity is very high).
6. The skill proposes; the user confirms. The skill never certifies that a
   measure is implemented.

Law: Art. 35(7)(d) (the measures "envisaged") and Art. 36(1) (consult where the
assessment "indicates that the processing would result in a high risk in the
absence of measures taken by the controller to mitigate the risk"), both read
2026-12-20. WP 248 (section III.E, pp. 18-19; the sentence is on p. 19, read 2026-12-20): "Whenever
the data controller cannot find sufficient measures to reduce the risks to an
acceptable level (i.e. the residual risks are still high), consultation with
the supervisory authority is required." Art. 36(1) leaves open how the words
"in the absence of measures" relate to measures not yet in place; WP 248 reads
it as the residual risk. That is why the skill asks the residual question and
treats unfinished measures as conditions.

## 9. After the assessment: consultation, recommendation, decision, review

- Consultation: if the recommendation is to consult, read `consultation-art36.md`
  and prepare the package. Check also whether Member State law requires prior
  consultation or authorisation for a public-interest task (Art. 36(5)); where
  it does, that is needed whatever the residual risk, and silence does not
  replace an authorisation. Which authority: `consultation-art36.md` section 1.
- Recommendation: one of the four values (`result-format.md`). It is a
  proposal.
- Decision: the controller decides (Art. 24(1), 35(1)). Record the decision,
  who decided, when, and the reason for a deviation from the recommendation or
  the officer's advice.
- Review. Legal occasions are duties: Art. 35(11) (read 2026-12-20): "Where
  necessary, the controller shall carry out a review to assess if processing
  is performed in accordance with the data protection impact assessment at
  least when there is a change of the risk represented by processing
  operations." WP 248 (section III.C, read 2026-12-20): "As a matter of good practice, a
  DPIA should be continuously reviewed and regularly re-assessed.". Name the occasions: change in the risk, new
  technology, incident, change of law, change in purpose or scope. A date of
  twelve months is a **proposal and an internal standard, not a legal
  deadline**; the user can change it. Write `review_date` with
  `review_is_internal_standard: true`.
