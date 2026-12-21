# ENISA 2013 severity score (an aid, not a test)

Read this when you want a numbered severity aid next to the legal test, or when the
user gives you an ENISA score. Run `scripts/enisa.py` for the arithmetic.

## Contents
1. Status of the paper
2. The formula and levels
3. Data processing context (DPC)
4. Ease of identification (EI)
5. Circumstances of the breach (CB)
6. Flags
7. Own working rules (not in the paper)
8. Worked examples (computed with `scripts/enisa.py`)

## 1. Status of the paper

"Recommendations for a methodology of the assessment of severity of personal data
breaches", Working Document v1.0, **December 2013**, written by experts of the Greek
and German data protection authorities with ENISA, for the telecom breach rules of
that time (Reg. 611/2013) and the then-draft GDPR. Its legal notice says it is not
a legal action of ENISA unless adopted under Reg. 526/2013. It says the scores are
"not meant to bear any significance ... let alone an indication to any legal
consequences" (section 2.2). The EDPB says controllers "may find [it] useful"
(EDPB 9/2022 para. 120). It is not a GDPR test.

So in a result: the score goes in the Assessment section, marked "aid". The legal
conclusion (risk at Art. 33(1), high risk at Art. 34(1)) is written in words, from the
facts, and may differ from the score. A low score never lowers a risk that the facts
show; if in doubt, notify (EDPB 9/2022 para. 119). The paper itself says the
level "could be used" to decide on telling people and that the threshold "could be
mutually accepted ... or vary" (section 4.1.2). It gives no actions per level.

## 2. The formula and levels

`SE = DPC x EI + CB`

| SE | Level | The paper's description of the impact |
|---|---|---|
| below 2 | Low | no effect, or a few inconveniences easily overcome |
| 2 to below 3 | Medium | significant inconveniences, overcome with a few difficulties |
| 3 to below 4 | High | significant consequences, overcome with serious difficulties (misappropriation of funds, blacklisting, loss of employment, worsening of health) |
| 4 or more | Very high | significant or irreversible consequences, may not be overcome (substantial debt, long-term ailments, death) |

## 3. Data processing context (DPC), 1 to 4

Classify the data. Start from the basic score, adjust for context, explain every
adjustment in writing (the paper requires it). The DPC of any data type can lie
anywhere from 1 to 4.

| Category | Basic | Examples (paper) |
|---|---|---|
| Simple | 1 | biographical data, contact details, full name, education, family life, professional experience |
| Behavioural | 2 | location, traffic data, preferences and habits |
| Financial | 3 | income, transactions, bank statements, investments, credit cards, invoices; social welfare data with financial information |
| Sensitive | 4 | health, political affiliation, sexual life |

Adjustments in the paper (Annex 1, Table 1):

- Simple: +1 to 2 if volume or the controller's profile allows profiling or
  assumptions about social or financial status; +2 to 3 if assumptions about health,
  sexual preference, political or religious belief; +3 to 4 if, for vulnerable people
  (minors), it is critical for safety or condition.
- Behavioural: -1 to 1 if little insight or easily found in public sources; +1 to 3
  if a detailed profile of everyday life can be built; +2 to 4 if a profile of
  sensitive data can be built.
- Financial: -2 to 1 (for example only "is a customer of a bank"); -1 to 2 (for
  example bare account numbers); +1 to 4 if full financial information (credit card)
  enables fraud or a detailed profile.
- Sensitive: lowered results 1, 2 or 3 are listed when the data give little insight
  or only general assumptions. The printed wording of those three lines is
  inconsistent in the paper; if you lower a sensitive-data score, explain it in words.
- Factors named in Annex 1 A2: volume for the same person (time and content), the
  controller's field of activity, special characteristics of the people, invalid or
  inaccurate data, data already public, how much the nature of the data reveals.

**More than one category:** work each through and use the **highest** score
(section 3.1.1).

**Credentials** (passwords, tokens): the paper says they are "not considered as a
specific data category and should be handled based on the type of data processed by
the systems where they provide access to" (section 3.1.1). Score them by what the
account opens: the paper's cases give a social media login 3 and online banking with
transfers 4.

## 4. Ease of identification (EI)

Levels: 0.25 negligible, 0.5 limited, 0.75 significant, 1 maximum. Take into account
all means reasonably likely to be used, including public data and cross-matching
(section 3.1.2). A combination of identifiers raises the score (Annex 2). Examples
from Annex 2:

| Identifier | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|
| Full name | common name in a country | few share the name in the country | few or none share it in a small city | together with date of birth and e-mail |
| ID, passport, social security number | alone, no access to the reference database | not listed | reveals more (birth date) and linked to other data | with data from the reference database (name, picture) |
| Telephone, home address | not in a public register, whole country | small city, not public (reachable by calling) | not listed | in a public register |
| E-mail | reveals no other identifying information (e.g. a name) and is not used as a primary address on internet sites, forums or social networks | not listed | reveals no name, but is used as a primary address on the web (searchable) | reveals the name and is used as the person's primary address on the web (searchable) |
| Picture | unclear (distant CCTV) | unclear but shows a place | clear, nothing else linked | clear and linked to more data |
| Codes, aliases, initials | cannot be linked without the reference database | not listed | reveals first name and linked to e-mail | reveals the full name |

## 5. Circumstances of the breach (CB), points added

| Loss of | 0 | +0.25 | +0.5 |
|---|---|---|---|
| Confidentiality | exposed, no evidence of illegal processing (laptop lost in transit) | disclosed to a number of known recipients (e-mail to known wrong recipients) | disclosed to an unknown number or published (internet board, P2P, sold CD) |
| Integrity | altered, no wrong use, original obtained before use | altered, possibly used wrongly, recoverable | altered, possibly used wrongly, not recoverable |
| Availability | recoverable without difficulty (other copies) | temporary (reconstruct with effort, or the person can provide it again) | full: no backup and the person cannot provide it |
| Malicious intent | | | +0.5 for an intentional act (to harm the controller or the people) |

## 6. Flags (not part of the score)

More than 100 people affected; data unintelligible (for example strong encryption
without key compromise, which "can substantially decrease the impact"). The program
prints both.

## 7. Own working rules (own aid, not in the paper)

- Use the **EI at the level the facts support**, not a lower one because some
  protection exists; protection goes in the legal reasoning (`legal-points.md`
  section 5), not into a guessed number.
- In an emergency with few facts, **do not enter default scores**. List what is
  missing; give a range only if you show both ends and why, and say it is an aid.
- If the score and the legal reasoning disagree, the legal reasoning goes first
  and the disagreement is written down.

## 8. Worked examples

Fictional cases. The numbers below are what `scripts/enisa.py` printed.

| Case | Inputs | Result |
|---|---|---|
| Name and office telephone number of one employee sent to a wrong colleague, one known recipient | DPC 1, EI 0.5, confidentiality 0.25 | 1 x 0.5 + 0.25 = **0.75, low** |
| Hospital, ransomware, patient records with diagnosis codes published on a leak site | DPC 4, EI 1, confidentiality 0.5, availability 0.25, malicious | 4 x 1 + 1.25 = **5.25, very high**; over 100 people |
| Laptop lost, 200 customer contacts, encryption with the key kept apart | DPC 1, EI 0.5, nothing added | 1 x 0.5 + 0 = **0.5, low**; flags: over 100 people, unintelligible |
| Payroll export (name, IBAN, salary) sent to one wrong external recipient | DPC 3, EI 1, confidentiality 0.25 | 3 x 1 + 0.25 = **3.25, high**; over 100 people |
| Customer database exposed to the internet, preferences and habits | DPC 2, EI 0.75, confidentiality 0.5, malicious | 2 x 0.75 + 1 = **2.5, medium**; over 100 people |

Each line is a score, not a decision. The third line still needs the
Art. 33(1) reasoning (key really separate, backup exists, remote wipe).
