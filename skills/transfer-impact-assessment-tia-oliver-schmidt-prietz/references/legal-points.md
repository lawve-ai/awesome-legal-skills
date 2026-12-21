# Legal points (transfers to third countries)

Read this file whenever you write a legal sentence in a result, and when a rule in `SKILL.md` needs its
source. Every point below was read in the official text on **21 December 2026**. Nothing here comes
from memory. A point marked "not checked" was not read: say so in the result (section 11), do not fill
the gap.

**Check again if you rely on this file later than six months after 21 December 2026** (after 21 June
2027), and at once if the Commission, the EDPB or the Court of Justice publishes something on transfers
(the US appeal and the Section 702 point in section 7 are open today). The adequacy list in
`adequacy.json` has its own rule: look at the Commission page if the result is more than 30 days after
the list was checked.

Texts read: GDPR (Reg. 2016/679) Arts 3, 4(11), 7, 13 to 15, 28, 30, 40(3), 42(2), 44 to 49 (Art. 45 only paras 1 and 2,
Art. 47 only paras 1 and 2) and recitals 111 to 115; Commission Implementing Decision (EU) 2021/914 (SCCs) and the
Commission's Q&A on them (questions 23, 24, 29, 30, 44); EDPB Guidelines 05/2021 v2.0, Guidelines 2/2018,
Recommendations 01/2020 v2.0 and 02/2020; the adequacy decisions listed in `adequacy.json` (Decision (EU) 2023/1795 on the US in full; Arts 1 and 4 of Decision (EU) 2021/1772 on the UK); EDPB
information note on the US decision (July 2023); OLG München, Hinweisbeschluss 21 U 3882/25 e. "Para."
means the paragraph number of the EDPB text; Guidelines 2/2018 have no paragraph numbers, so cite
section headings.

## Contents
1. Is it a transfer
2. Adequacy
3. Standard contractual clauses (2021/914)
4. The assessment for an Art. 46 tool (EDPB 01/2020)
5. Art. 49
6. Duties around the transfer
7. The United States
8. Brazil and the United Kingdom
9. Not checked

## 1. Is it a transfer

- The GDPR has no definition. EDPB 05/2021 (section 2) sets three cumulative criteria: (1) the exporter
  is subject to the GDPR for this processing; (2) it discloses or makes the data available to another
  controller, joint controller or processor; (3) the importer is in a third country, **whether or not**
  the importer is itself subject to the GDPR, or is an international organisation.
- Remote access from a third country, even by display on a screen for support, and storage in a cloud
  outside the EEA, are transfers if the three criteria are met (section 2.2; EDPB 01/2020 para. 13).
- No transfer: internal processing (no other controller or processor), direct disclosure by the data
  subject (Examples 1, 3, 8). Even then the controller stays responsible and "must consider" conflicting
  laws and government access (section 4). See `transfer-qualification.md`.

## 2. Adequacy

- Art. 45: no further tool needed for a recipient inside the scope of the decision. The list, with scope
  in words, exclusions, expiry and link, is `adequacy.json`. Where a scope was not read, it says so.
- A decision covers the **recipient** only inside its scope: Japan Art. 1(2) and Korea Art. 1(2) exclude
  named categories; Brazil covers recipients subject to the LGPD; the US decision covers only organisations
  on the Data Privacy Framework List.
- EDPB 01/2020 para. 83: even with a recipient covered by an adequacy decision, measures under Arts 25 and
  32 may be needed. That is for `toms-art32`, not a Chapter V step.

## 3. Standard contractual clauses (2021/914)

- Art. 46(2): appropriate safeguards without special authorisation: (a) instrument between public authorities, (b) BCR
  (Art. 47), (c) SCCs of the Commission, (d) SCCs of an authority approved by the Commission, (e) approved code of
  conduct, (f) approved certification, the last two with binding commitments of the importer. Art. 46(3)(a): contract
  clauses with the authority's authorisation. Art. 48: a third-country judgment or authority decision requiring
  disclosure is recognised or enforceable only if based on an international agreement, "without prejudice to other
  grounds for transfer pursuant to this Chapter": a request alone is no basis; a disclosure needs a legal basis and a
  Chapter V ground.
- Art. 1(1) and recital 7: the clauses are for importers whose processing is **not** subject to the GDPR.
  The Commission page of 21 December 2026 still says that sets for importers directly subject to the GDPR
  are "in the process of" development; Q&A 24 says the clauses "do not work" for such importers. EDPB
  05/2021 section 3 and footnote 29 say the same. Details and routes: `sccs-and-tools.md`.
- Art. 3(1): the GDPR applies to processing "in the context of the activities of an establishment of a controller or a
  processor in the Union", whether or not the processing takes place in the Union. An importer (or a UK or Swiss
  exporter) that processes in that context is under the GDPR by Art. 3(1), not only by Art. 3(2).
- Module 4 (processor to controller), recital 16 and Q&A 44: an EU processor that only sends back the data it received
  from its third-country controller does not apply Section III (Clauses 14 and 15); if the data also includes data
  collected in the EU, it does. The bracket "where the EU processor combines ..." stands in the headings of Clauses 14
  and 15. Recital 9 and Q&A 29: Modules 2 and 3 also fulfil Art. 28(3) and (4).
- Art. 4: the old sets (2001/497/EC, 2010/87/EU) were repealed with effect from 27 September 2021; contracts
  on them counted only until **27 December 2022**. Vintage check: always ask which set.
- Clause 2(a): the clauses may be put into a wider contract and other clauses or safeguards added if they do
  not contradict them or prejudice fundamental rights. Selecting modules and filling the Appendix is allowed.
  EDPB 01/2020 paras 60 to 61: if the clauses are changed, or measures contradict them, the parties no longer
  rely on SCCs and need authorisation under Art. 46(3)(a).
- Clause 14(a): the parties warrant they have "no reason to believe" that the laws and practices of the country
  prevent the importer from meeting its duties. 14(d): document the assessment and make it available to the competent
  authority on request. 14(f): the exporter suspends the transfer if it considers no appropriate safeguards can be
  ensured, or if the authority instructs it. Clause 15.1(a): the importer notifies requests.
  Footnote 12 to Clause 14(b)(ii): experience of requests must cover a "sufficiently representative time-frame".

## 4. The assessment for an Art. 46 tool (EDPB 01/2020 v2.0)

- Six steps: know your transfers; identify the tool; assess law and practice; adopt measures; procedural
  steps; re-evaluate. See `assessment-steps.md`.
- Para. 43.3: three outcomes when the legislation is problematic and the data or importer may fall within
  it: suspend; supplementary measures; or proceed without measures if you have "no reason to believe" the
  law will be applied to your data, **demonstrated and documented with a detailed report** (footnote 54: what
  the report holds, endorsed by the exporter's legal representative). This is EDPB, not only CNIL.
- Para. 49 and paras 43.1, 43.2: the assessment can also end with the tool effective by itself. Where law and practice
  were assessed and nothing impinges on the tool (para. 38), it stands alone: no measures, no footnote 54 report (the
  report belongs to the third outcome of 43.3 only). Good law with bad practice (43.1), or no law with incompatible
  practice (43.2): the tool alone is not enough, supplementary measures are needed.
- Para. 47: the absence of past requests is never decisive alone. Para. 53: contract and organisation alone
  will generally not overcome access based on problematic law. Para. 57: no effective measure: do not start,
  or suspend or end. Para. 58: the authority may impose corrective measures.
- Annex 2, use cases 6 and 7 (cloud or remote access in the clear): where the powers go beyond what is necessary
  and proportionate "where in practice problematic legislation of the third country applies to the transfers in
  question", the EDPB is "incapable of envisioning an effective technical measure" (paras 94, 96; para. 82). They
  matter only where such access is, or may be, applied in practice to this transfer. `measures.md`.
- Rec. 02/2020 (essential guarantees A to D) is the yardstick for surveillance law, para. 24; it is a standard
  to find in the law, not a rating.

## 5. Art. 49

- First subparagraph, (a) to (g), Art. 49(2) (register), the second subparagraph (not repetitive, limited number
  of data subjects, compelling legitimate interests, assessment, suitable safeguards, **inform the authority and
  the data subject**), Art. 49(3), Art. 49(6) (document in the Art. 30 records). `art49.md` has the text in use.
- "Occasional" (recital 111) is tied to (b), (c) and (e) only. EDPB 2/2018 (section on "occasional"): a transfer
  within a stable relationship is basically systematic; direct access to a database on a general basis is not
  occasional. "Last resort" is the EDPB's word for the **second subparagraph** only (section 2.8); recital 113
  says "only in residual cases".
- OLG München, 21 U 3882/25 e, Hinweisbeschluss of 11 May 2026 (an order under § 522(2) ZPO announcing that
  the court intends to dismiss), Rn. 12: the defendant "dürfte sich ... auch auf" Art. 49(1)(b) "stützen können".
  It is an additional, tentative point ("Zudem", "dürfte"), on facts the claimant did not contest (Rn. 14,
  § 138(3) ZPO). The main reasoning is Art. 46 and SCCs (Rn. 7 to 11). It does not mention "occasional". Rn. 15 adds that since 10 July 2023, with the DPF decision in force, a transfer to
  the USA is "ohnehin zulässig" (anyway lawful). A later
  order of 1 July 2026 under the same number is listed on the page; its text was not found.

## 6. Duties around the transfer

- Art. 13(1)(f) and 14(1)(f): tell people that a transfer is intended, whether there is an adequacy decision, and
  for Art. 46, 47 or the Art. 49(1) second subparagraph the safeguards and how to get a copy. Art. 15(2): the
  right to be told of the Art. 46 safeguards.
- Art. 30(1)(e) and 30(2)(c): record the transfer, the country, and for the Art. 49(1) second subparagraph the
  documentation of the safeguards. Art. 28(3)(a): the processor transfers only on documented instructions.

## 7. The United States

- Decision (EU) 2023/1795 of 10 July 2023 is in force (Commission list, 21 December 2026). **Read in full on 21 December 2026**
  at eur-lex.europa.eu/eli/dec_impl/2023/1795/oj. Art. 1: the United States ensures an adequate level for data transferred to
  "organisations in the United States that are included in the 'Data Privacy Framework List'" kept by the Department of
  Commerce (Section I.3 of Annex I). Removal from the List ends the cover (Annex I, I.3). Recital 8: transfers to certified
  organisations need no further authorisation; Art. 3 GDPR stays directly applicable to them. Recital 10: journalistic data is
  excluded. The decision's conclusion (recitals 201 and 203) speaks of certified organisations.
- HR data: the cover reaches HR data only if the organisation indicates it in its self-certification and commits to cooperate with
  the EU authorities (Annex I, I.6; Supplemental Principle 9 "Human Resources Data", a; recitals 28, 67, 73, 85).
- Government access, as the Commission found it (recitals 88 to 200; summary by recital in `countries/us.md`): criminal law
  enforcement by warrant, grand jury and administrative subpoena, Stored Communications Act, wiretap order (recitals 92 to 98);
  national security under FISA (Sections 105, 302, 402, 501, 702) and National Security Letters (121, 148 to 153) and, outside the
  US, EO 12333 (122); **EO 14086** of 7 October 2022 with necessity and proportionality ("validated intelligence priority",
  "proportionate", targeted collection inside the US; recitals 124 to 141); Section 702 "with the compelled assistance of U.S.
  electronic communication service providers" (142); the redress mechanism with the ODNI Civil Liberties Protection Officer and
  the Data Protection Review Court, whose decision is "binding and final" (176 to 194); oversight including the PCLOB (110, 167,
  194). The Commission's conclusion: access "limited to what is strictly necessary" and effective legal protection exists (203).
- EDPB information note (July 2023), points 1 to 2: transfers to listed organisations need no Art. 46 tool and no supplementary
  measures; for others the US safeguards in the area of national security apply "regardless of the transfer tool used", and
  exporters "should take into account the assessment conducted by the Commission". The decision does not cover exporters outside
  the EU under Art. 3(2) (note, footnote 5).
- Art. 3(4) and recital 211: first review within one year; the interval afterwards is set later. Art. 3(5): the Commission may
  suspend, amend or repeal.
- Appeal C-703/25 P (Latombe v Commission) against the judgment T-553/23 of 3 September 2025 was lodged on 31 October
  2025 and was pending on 21 December 2026 (OJ C/2025/6610; no judgment found). Trump v. Slaughter (29 June 2026)
  overruled Humphrey's Executor (EDPB letter of 31 July 2026); the EDPB asks the Commission to assess the effect on
  the decision. The letter names the FTC, not PCLOB. PCLOB: the Board page lists one member (21 December 2026).
- Section 702 FISA, status: both chambers passed an extension to 17 June 2027 in December 2026 (S. 1353 as amended: House
  333 to 88 on 16 December, Senate 73 to 25 on 20 December). Signature not confirmed on 21 December 2026: check on
  the day. The extension takes effect only on conditions in its section 2(c).

## 8. Brazil and the United Kingdom

- Brazil: Decision (EU) 2026/179 of 26 January 2026, Art. 1: recipients subject to the LGPD; no sunset clause;
  review four years after notification (Art. 3(4)). Processing outside the LGPD is outside the decision.
- United Kingdom: Decision (EU) 2021/1772, Art. 1(1) read at eur-lex.europa.eu on 21 December 2026: the UK "ensures an adequate
  level of protection for personal data transferred within the scope of Regulation (EU) 2016/679 from the European Union to
  the United Kingdom". As amended on 19 December 2025: expires on 27 December 2031 unless extended; Art. 1(2) of the 2021
  decision (the immigration exclusion) is repealed. The Commission reviews after
  four years (press release IP/25/3059). If the decision ends, `countries/gb.md` says what to do.

## 9. Not checked

The later Munich order of 1 July 2026; BCR, code and certification guidelines beyond the pointers in `sccs-and-tools.md`; the
text of 50 U.S.C. § 1881a, of Executive Order 14086 and of EO 12333 themselves (only the Commission's description in Decision
2023/1795 was read) and Annexes II to VII of that decision; the quorum of PCLOB; EDPB Opinion 26/2025 on the UK renewal.
