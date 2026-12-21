# The assessment, step by step

Sources, read on 21 December 2026: EDPB Recommendations 01/2020 v2.0 (adopted 18 June 2021), steps 1 to 6 and
Annex 2; Recommendations 02/2020 (European Essential Guarantees). Check again if older than six months (after
21 June 2027). Pinpoints are paragraph numbers of the EDPB text. Link:
https://www.edpb.europa.eu/system/files/2021-06/edpb_recommendations_202001vo.2.0_supplementarymeasurestransferstools_en.pdf

## Contents
1. The order of the gates
2. The facts to ask, in one round
3. The six steps
4. The outcomes (paras 43.1 to 43.3, 49)
5. Sources of the assessment (paras 44 to 49)
6. What the detailed report must contain
7. The essential guarantees, shortly
8. What the result says

## 1. The order of the gates

The first gate that answers the case decides the path. Do not run the full assessment when an earlier gate
answers.

1. **Transfer?** (`transfer-qualification.md`.) No: path `no_transfer`.
2. **Adequacy** for the country **and** this recipient (`adequacy.json`). Yes: path `adequacy`, short.
3. **Is the recipient itself subject to the GDPR** for this processing (Art. 3(2), or Art. 3(1))? Always ask. It decides
   which Art. 46 tool fits (`sccs-and-tools.md`).
4. **Art. 46 tool in place:** path `art46`, the full assessment below. A tool that is only planned carries nothing
   today: stop "sign before the start" (`sccs-and-tools.md`).
5. **No tool:** Art. 49, path `art49` (`art49.md`), interpreted restrictively.

EDPB step 2 (para. 27): a transfer that rests neither on an adequacy decision nor on an Art. 49 derogation
needs step 3. Art. 49 is "a third avenue" (paras 24 to 26), not a step inside Art. 46.

## 2. The facts to ask, in one round

Ask once, in plain words, and write what stays unknown as an open point:
- Who is exporter and importer, in which roles, in which country (and region)?
- Which data, whose, how many; special categories?
- Purpose, how often, since when; one-off or ongoing?
- Is the importer itself subject to the GDPR for this processing (does it offer goods or services to people in
  the EU, or monitor their behaviour there (Art. 3(2)), or process in the context of an establishment in the EU
  (Art. 3(1)))?
- Does the importer work with the data in the clear (storage with keys at the importer, remote access, support)?
- Does the importer pass the data on (sub-processors, group companies, authorities), and to which countries?
- Which tool is in place (adequacy, SCCs and which module and set, BCR, other)? Is the importer certified under
  the EU-US Data Privacy Framework (US only)?
- Has the importer ever received a government request? (An answer, or "the law forbids telling", counts: para. 47.)
- Does an assessment already exist? Ask for it first: "not shown to me" is not "does not exist".

What the user did not say is "not stated", never "there is none" (measures, report, BCR, requests).

## 3. The six steps (EDPB 01/2020)

| Step | Paras | What to do |
|---|---|---|
| 1 Know your transfers | 8 to 13 | Map every transfer, onward transfers (para. 10) and remote access (para. 13). |
| 2 Identify the tool | 20 to 27 | Adequacy, Art. 46 tool, or Art. 49. |
| 3 Assess the tool in light of all circumstances | 28 to 49 | Law and practice of the country, as applied to this transfer. Section 4 below. |
| 4 Adopt supplementary measures | 50 to 55 | Only if step 3 shows the tool is not effective alone. `measures.md`. |
| 5 Procedural steps | 56 to 66 | Authorisation only if SCCs are changed or contradicted (paras 60 to 61); BCR and ad hoc clauses follow the same reasoning (paras 62 to 66). |
| 6 Re-evaluate | 67 to 68 | At appropriate intervals; the review date in the result. |

Para. 30: first assess whether anything in the law or practice of the country may impinge on the effectiveness
of the tool; the assessment rests "first and foremost on legislation publicly available". Para. 38: a power
impinges if it does not respect the essence of the fundamental rights or exceeds what is necessary and
proportionate in a democratic society. Para. 49: step 3 ends in one of two results, tool effective or not.

## 4. The outcomes (paras 43.1 to 43.3, 49)

**Nothing impinges.** If law and practice were assessed and nothing in them impinges on the tool (para. 38), the tool
is effective by itself (para. 49): head value `no_problem_found`. No measures, no footnote 54 report. Give the
reasons and the sources in section 6; never conclude this from law marked "not checked". Para. 43.1 (good law, bad
practice) and 43.2 (no law, incompatible practice) are the opposite: the tool alone is not enough, measures are needed.

**Module 4, pure return.** `not_required` (only SCCs Module 4): the EU processor sends back only the data it received
from its third-country controller, so Section III does not apply (`sccs-and-tools.md`, section 2).

When the legislation is problematic and the data or the importer fall, or might fall, within it (para. 43.3), the
exporter may:
1. **suspend** the transfer;
2. **implement supplementary measures** (`measures.md`); or
3. **proceed without measures** if it has "no reason to believe" the problematic law will be applied, in
   practice, to this data or importer, **demonstrated and documented with a detailed report** (below).

Head value: `no_reason_to_believe`, `measures_needed`, `no_measure_works`; `open` while not decided. The sheet for
the country says what was checked; the conclusion is the exporter's, with your reasons.

Footnote 55: even with "no reason to believe", necessary measures to protect data during transmission and
processing in the country (for example end-to-end encryption) are still needed where access may happen without
the importer's help. Measures named next to `no_reason_to_believe` give a warning from the check program: if
the transfer relies on them, the conclusion is `measures_needed`.

Para. 57: where no measure is effective, do not start; if already transferring, suspend or end, and return or
destroy data and copies. Para. 58: the authority may impose corrective measures.

## 5. Sources of the assessment (paras 44 to 49)

- Sources must be relevant, objective, reliable, verifiable and publicly available or accessible (paras 44 to 46).
- **Para. 47:** the importer's experience of earlier requests may be used only if the law does not forbid the
  importer to report them. "The absence of prior instances of requests received by the importer can never be
  considered, by itself, as a decisive factor."
- Para. 48: due diligence, documented thoroughly; authorities may ask for it (Art. 5(2) GDPR).
- Do not search the web for the case without consent (`web-research.md`).

## 6. What the detailed report must contain

Footnote 54 to para. 43.3: the report includes
- comprehensive information on the **legal assessment** of the legislation and practices and of **their
  application to the specific transfer**;
- the **internal procedure** that produced it, with the **actors involved** (law firm, consultants, internal
  department);
- the **dates of the checks**;
- and it is **endorsed by the legal representative of the exporter**.

In the result, section 6 holds the report for `no_reason_to_believe` only. The report missing is a blocking open point
(status stays `draft`). The endorsement is "should be endorsed" in the text: if it is not there yet, it is an open
point, not a blocking one.

## 7. The essential guarantees, shortly

Recommendations 02/2020, para. 24, four guarantees for surveillance measures: (A) processing based on clear,
precise and accessible rules; (B) necessity and proportionality shown; (C) an independent oversight mechanism
exists; (D) effective remedies for the individual. Para. 25 (and 55): the guarantees apply regardless of the
person's nationality. Para. 27: rights must be actionable. They are the yardstick to hold the country's law up
against; they are not a rating. The country sheet lists what is known; what is not known goes in section 11 of
the result.

## 8. What the result says

Section 6 of the result: the laws found (from the sheet, with pinpoint), what they allow, whether this data or
importer is likely within them, the conclusion in one of the outcomes of section 4, and the report items above (the
report for `no_reason_to_believe` only). Never
write that a tool or measure "is effective" as a fact: write what was found and who concluded.
