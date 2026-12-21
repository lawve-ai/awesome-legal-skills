# SCCs and the other Art. 46 tools

Sources, read on 21 December 2026: GDPR Arts 3(1), 40(3), 42(2), 46, 47, 48 (OJ L 119, 4.5.2016); Commission Implementing
Decision (EU) 2021/914 (OJ L 199, 7.6.2021), Art. 1(1), Art. 4, recitals 7, 9, 16 and Clauses 2(a), 8.7, 8.8, 9, 14, 15;
Commission page on the SCCs and its Q&A (questions 23, 24, 29, 30, 44); EDPB Guidelines 05/2021 v2.0, section 3 and
footnotes 25, 26, 29, 30; EDPB Recommendations 01/2020 paras 60 to 66. Check again if older than six months (after
21 June 2027).

## Contents
1. The tools in Art. 46
2. SCCs 2021/914: scope, modules, vintage
3. Clauses 2(a), 14 and 15
4. The importer is itself subject to the GDPR
5. BCR, authorised clauses, codes, certification

## 1. The tools in Art. 46

Art. 46(2), no special authorisation: (a) a binding instrument between public authorities; (b) binding corporate rules
(Art. 47); (c) Commission SCCs; (d) SCCs of an authority approved by the Commission; (e) an approved code of conduct
with binding commitments of the importer; (f) an approved certification with binding commitments of the importer.
Art. 46(3)(a): individually agreed contract clauses, only with the competent authority's authorisation. Art. 46(1): the
tool must come with enforceable data subject rights and effective legal remedies. Head `mechanism`: `sccs`, `bcrs`,
`ad_hoc` (authorised clauses), `code_of_conduct`, `certification`.

## 2. SCCs 2021/914: scope, modules, vintage

- **Scope.** Art. 1(1): safeguards for a transfer to a controller or (sub-)processor "whose processing of the data is
  not subject to that Regulation". Recital 7: usable only to the extent the importer's processing does not fall
  within the GDPR; that includes a controller or processor outside the Union to the extent Art. 3(2) applies.
- **Modules** (the headings of the clauses): One controller to controller; Two controller to processor; Three
  processor to processor; Four processor to controller. The head holds `scc_module` 1 to 4 (or `unknown`, with an open
  point); the check program tests the module against the two roles. Q&A 30: Module 4 is for a processor in the EEA hired
  by a controller outside the EEA, to collect data in the EEA for it or to process data received from it, and to send
  the data (back) to it.
- **Module 4, pure return.** The bracket "where the EU processor combines the personal data received from the
  third-country controller with personal data collected by the processor in the EU" stands in the headings of
  Clauses 14 and 15, so it belongs to Section III, not to the module. Recital 16 and Q&A 44: an EU processor that only
  sends back what it received from its third-country controller need not apply Section III (no assessment, no
  Clause 15 duties); if the data also includes data collected in the EU, it must. Head: `law_practice_conclusion:
  not_required`, only with `mechanism: sccs` and `scc_module: 4`.
- **Modules 2 and 3 also cover Art. 28(3) and (4)** (recital 9; Q&A 29): do not ask for a separate processor contract
  where one of them is used. Q&A 29: with an adequacy decision for the importer's country, the exporter can still use
  Module 2 or 3 for the Art. 28 relationship.
- **Vintage.** Art. 4: Decisions 2001/497/EC and 2010/87/EU were repealed with effect from **27 September 2021**.
  Contracts concluded before that date counted as safeguards only **until 27 December 2022**, and only if the processing
  stayed unchanged. Always ask which set the contract uses. Head: `scc_set` must be `2021/914`. An old set: new
  clauses are needed now, say so as a stop.
- Annex I and the Appendix are filled in for the case: this is allowed (Clause 2(a)).

## 3. Clauses 2(a), 14 and 15

- **Clause 2(a):** the clauses may not be modified, except to select modules or to add or update information in the
  Appendix. They may be put into a wider contract, and other clauses or safeguards added, **if they do not contradict
  them, directly or indirectly, or prejudice the rights of data subjects**. (So "SCCs cannot be changed" is too
  short; "cannot be changed or contradicted" is right.) Clause 5: in a contradiction the clauses prevail. EDPB
  01/2020 paras 60 to 61: measures that do not contradict the SCCs need no authorisation; if they are modified or
  contradicted, the parties no longer rely on SCCs and must seek authorisation under Art. 46(3)(a).
- **Clause 14:** (a) the parties warrant "no reason to believe" that the laws and practices prevent the importer from
  meeting its duties; (b) the elements to weigh: the circumstances of the transfer, the laws and practices, safeguards
  put in place; (d) the assessment is documented and given to the authority on request; (e) the importer notifies a
  law or practice not in line; (f) the exporter identifies measures and **suspends** the transfer if no appropriate
  safeguards can be ensured, or if the authority instructs it. Footnote 12: experience of earlier requests must cover a
  "sufficiently representative time-frame" and be supported by other objective elements. **Clause 14 does not replace
  the assessment**: the exporter still does it (`assessment-steps.md`).
- **Clause 15.1(a):** the importer notifies the exporter and, where possible, the data subject, of binding requests
  or direct access by authorities. 15.1(b): if it may not notify, it uses best efforts to obtain a waiver and documents
  them. 15.2: it reviews the legality of a request and challenges it where there are reasonable grounds; it gives
  the minimum information permissible (15.2(c)).
- **Onward transfers and sub-processors (Module 2).** Clause 8.8: the importer discloses the data to a third party
  only on documented instructions from the exporter, and, if the third party is outside the EU (also in the same
  country as the importer), only if it is or agrees to be bound by the Clauses, or one of four grounds in 8.8(i) to
  (iv) holds (adequacy, Art. 46 or 47 safeguards, legal claims, vital interests). Clause 9: sub-processors need the
  exporter's specific prior or general written authorisation (Annex III). Clause 8.7: sensitive data need the
  restrictions or safeguards described in Annex I.B. Ask about all three.

## 4. The importer is itself subject to the GDPR

For an importer that is itself subject to the GDPR for this processing: under Art. 3(2) (it offers goods or services
to people in the EU or monitors their behaviour there), or under Art. 3(1) (it processes in the context of the
activities of an establishment in the Union):
- SCCs 2021/914 were not made for it (Art. 1(1), recital 7). The Commission's Q&A 24: they "do not work for importers
  whose processing operations are subject to the GDPR pursuant to Article 3, as they would duplicate and, in part,
  deviate from the obligations that already follow directly from the GDPR". EDPB 05/2021 section 3 and footnote 29: an
  Art. 46 tool for such an importer should address only what is tied to the risks of being in a third country, and the
  EDPB "stands ready to cooperate" on a new set of clauses.
- The Commission's page of 21 December 2026 says it is "in the process of developing" further sets for importers
  directly subject to the GDPR. No adopted set was found. **Say the gap openly. It is not a hard stop.**
- **Routes, in this order of showing:**
  1. **Adequacy**, if the recipient is inside the scope of a decision (US: certified under the DPF; see
     `countries/us.md`). The DPF decision does not cover exporters outside the EU under Art. 3(2) (EDPB information
     note, footnote 5): that is a different question.
  2. **BCR** (Art. 46(2)(b), Art. 47), if the importer is in a group with approved BCR.
  3. **Individually authorised clauses** (Art. 46(3)(a)): only once the competent authority has authorised them.
  4. **SCCs 2021/914 anyway**: only as a recorded `departure` (point `importer_subject_to_gdpr`, name, reason,
     remaining risk) and with a non-blocking open point, topic `importer_subject_to_gdpr`: "SCCs for an importer
     under the GDPR; the Commission's clauses for this case do not exist yet". The check program gives a warning.
     A departure records who bears the risk. It does not make the clauses fit the case.
- Codes of conduct and certification (Art. 40(3), 42(2)) are for importers that are **not** subject to the GDPR
  (EDPB 05/2021 footnote 30); where the importer is, they are no route here, but adherence "may be taken into account".
- The same footnote calls "SCCs and ad hoc clauses" the "available and most relevant transfer tools" for importers under
  the GDPR. Read with footnote 29 this names the kind of tool, not the 2021 set, which is not made for them. A
  professional who departs (route 4) may cite it; say both footnotes then.
- **Not the same case:** the Commission's Q&A (question 23, the example before question 24) has a travel agency in
  Thailand that is itself under Art. 3(2) and has an ongoing arrangement with a local hotel. The hotel is not subject
  to the GDPR, and the Q&A says the agency may use Module 1 for it. That is the case of an exporter under the GDPR and
  an importer that is not.
- Always ask the question; never assume the answer. Not known and the tool is Art. 46: a blocking open point.

## 5. BCR, authorised clauses, codes, certification

- **BCR (Art. 47).** Approved by the competent authority through the consistency mechanism. They must be legally
  binding on every group member, give enforceable rights, and cover at least what Art. 47(2)(a) to (n) lists,
  including the duty to report to the authority legal requirements in a third country likely to have a substantial
  adverse effect on the guarantees (47(2)(m)). They bind every member of the group (47(1)(a)) and specify the transfers,
  data categories, purposes, data subjects and third countries (47(2)(b)): ask whether **this importer** is a member
  and **this set of transfers** is inside them. EDPB 01/2020 paras 62 to 66: the Schrems II reasoning applies to BCR
  and ad hoc clauses; they are contractual and cannot bind third-country authorities, so the assessment of law and
  practice is still needed.
- **Individually authorised clauses (Art. 46(3)(a), (4)).** Authorisation by the authority, consistency mechanism
  applies. Needed also when SCCs are modified or contradicted. A draft carries nothing before it is authorised.
- **Codes and certification.** Art. 40(3) and 42(2): for importers not subject to the GDPR (EDPB 05/2021 fn. 30).
  Guidelines 04/2021 (codes as transfer tools) and 07/2022 (certification as transfer
  tool) are named in EDPB 05/2021 (footnotes 25, 26); they were not read. Say "not checked" and ask which scheme.
- **Art. 48.** A third-country judgment or authority decision requiring disclosure is recognised or enforceable only if
  based on an international agreement (for example mutual legal assistance), "without prejudice to other grounds for
  transfer pursuant to this Chapter". A request alone is no basis: a disclosure needs a legal basis and a Chapter V
  ground. A request in a contract's "government access" clause does not make it so.
