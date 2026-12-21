# Measures: what helps against which gap

Source, read on 21 December 2026: EDPB Recommendations 01/2020 v2.0, step 4 (paras 50 to 55) and Annex 2 (paras 79
to 121). Check again if older than six months (after 21 June 2027). This file is a guide to choosing measures. It never
says that a measure works: whether it does is the exporter's conclusion in section 6 and 7 of the result.

## Contents
1. When measures come into play
2. The gap, then the measure
3. The seven use cases (Annex 2)
4. Clear access: use cases 6 and 7
5. Contractual measures
6. What goes in the result

## 1. When measures come into play

Only after the assessment of law and practice (`assessment-steps.md`) found a problem for **this** transfer
(para. 43.3: measures needed). Para. 82: the use cases assume the assessment found that measures are needed, "i.e. where in
practice problematic legislation of the third country is applied to the transfer in question". Para. 53: contractual
and organisational measures alone will generally not overcome access based on problematic law or practice. Measures
that contradict the SCCs take the parties out of the SCCs (para. 60 to 61: `sccs-and-tools.md`).

## 2. The gap, then the measure

| The gap found | Measures the EDPB discusses (technical first) |
|---|---|
| Authorities may read data at rest at the importer | encryption before transfer with keys held by the exporter or a trusted entity in the EEA or an essentially equivalent country (use case 1); pseudonymisation with the additional information kept by the exporter (use case 2) |
| Authorities may read data in transit | transport encryption, end-to-end encryption (use case 3) |
| The importer needs the data in the clear | only the cases below (use cases 6 and 7); possibly split processing (use case 5) or a protected recipient (use case 4) |
| The importer is exempt from the access powers by the law of its country | protected recipient, with the conditions in use case 4 |
| Data can be split so that no single recipient has enough | split or multi-party processing (use case 5) |
| Government requests may come | contractual: notify before access, review and challenge orders (paras 115, 118) |

## 3. The seven use cases (Annex 2)

1. Storage for backup without access in the clear: effective if strong, state-of-the-art encryption is applied before
   transmission, keys are kept solely by the exporter or a trusted entity in the EEA or an essentially equivalent
   country, and further conditions in the text hold.
2. Pseudonymised data: the additional information is held exclusively by the exporter, and the authorities cannot
   re-identify with information they may hold.
3. Transport and end-to-end encryption against access in transit.
4. Protected recipient: the law exempts the importer (for example professional secrecy), with end-to-end encryption and
   the key held by the protected importer.
5. Split or multi-party processing: the pieces go to processors in different jurisdictions, with no reconstruction
   possible by the authorities.
6. Cloud services and other processors that need the data in the clear.
7. Business purposes including remote access in the clear.

(These summarise Annex 2; the conditions in the EDPB text are the test. Read paras 84 to 97 before relying on any of
them.)

## 4. Clear access: use cases 6 and 7

Where the importer needs the data in the clear and the power of the country's authorities to access the data "goes beyond
what is necessary and proportionate", the EDPB is, "considering the current state of the art, incapable of envisioning an
effective technical measure to prevent that access" (para. 94 for use case 6; paras 96 to 97 for use case 7). Transport
and at-rest encryption together do not suffice if the importer holds the keys (para. 95).
**These two use cases matter only where such access is, or may be, applied in practice to this transfer** (paras 82,
94, 96: "where in practice problematic legislation of the third country applies to the transfers in question"). Where
it is not, they say nothing against the transfer. If the excessive access power is, or may be, applied to this transfer
and the importer needs the data in the clear, the conclusion is `no_measure_works`, and the recommendation cannot be
`proceed` or `proceed_with_conditions` (rule `MEAS-1`). If the law is problematic but there is "no reason to
believe" it will be applied in practice to this data or importer, `no_reason_to_believe` stays possible, with its
detailed report (para. 43.3). The exporter may think about a different design (the data not in the clear at the
importer); that is a new transfer to assess.

## 5. Contractual measures

Annex 2, paras 98 to 121: duty to use specific technical measures; transparency duties; importer certifications (no back
doors); audit rights; the importer's duty to notify inability to comply, **before** access (para. 115); warrant canary;
duty to review and challenge orders (para. 118; it "will always offer a very limited additional protection", para. 119);
informing the authority of the conflict (para. 120). Para. 101: contractual measures cannot rule out the application of a
third-country law that obliges the importer to comply with disclosure orders.

## 6. What goes in the result

- Head `measures`: each measure with `in_place: true` or `false`. A measure not in place: plain `proceed` is an error;
  make it a stop (`proceed_with_conditions`).
- Section 7: for each measure what it is meant to answer (the gap), whether it is in place, who keeps the keys or holds
  the data where relevant. No measure listed as "effective" in the skill's voice: write "the exporter relies on it".
- **The Munich court did not test the measures** it names (OLG München 21 U 3882/25 e, Rn. 7 to 11 name encryption,
  strictly necessary disclosure, a transparency report; the order does not examine whether they work). Do not cite it as
  a ruling that a set of measures is enough.
- Measures taken voluntarily, where the conclusion is "no reason to believe": say so in section 7. The check program
  asks whether the transfer relies on them (`CONCL-1`, warning).
- Footnote 55 to para. 43.3: even when the law is not applied in practice, protection during transmission and processing
  (for example end-to-end encryption) may still be needed. Security measures themselves are for `toms-art32`.
