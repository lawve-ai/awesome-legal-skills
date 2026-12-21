# Other regimes that may apply to the same incident

Read this when the facts point to a second duty next to the GDPR: telecoms, NIS2, DORA,
the Cyber Resilience Act (CRA), trust services, an AI system, or contracts. The rule: **name the regime, give the one
fact that was read, say what was not checked. Do not work a regime out.** The sources
are in `legal-points.md` section 13 (read on 21 December 2026).

## Contents
1. How to use this in the result
2. Screening table
3. AI Act, Art. 73 in more detail
4. Not checked

## 1. How to use this in the result

- Ask the one question of step 7 in every `full` and `emergency` case, also when nothing
  points to it; then name only plausible hits from the table.
- **Each regime has its own clock, its own recipient and its own test.** A GDPR
  notification does not replace the others, and the others do not replace it. A plan
  for one common entry point (Digital Omnibus) is not law.
- Write them in the head as `other_regimes_to_check` (telecoms, nis2, cra, dora,
  eidas, ai_act, other; medical devices go under `other`) and in section 5 of the result in one line each.
- Several of these time limits are **shorter than 72 hours**. If a hit is plausible, say
  so at the top of section 1.
- Say plainly: "Not assessed in detail. Not checked: ...". Offer to go deeper only when
  the user asks, or point to the skill for that regime (`nis2-navigator`; the AI Act
  skills).

## 2. Screening table

| Regime | Ask | What was read | Not checked |
|---|---|---|---|
| Telecoms (Germany) | Is the service a public telecommunications service? | TKG s. 169(1): notify, without delay, **both** the Bundesnetzagentur **and** the Federal Commissioner for Data Protection (BfDI), with no risk threshold in the text (read with GDPR Art. 95 and EDPB 9/2022 para. 75); the people too if seriously affected; sentence 3 (recognised encryption shown in the security concept) read with sentence 4 concerns telling the people. The register need not cover breaches older than five years (s. 169(3)) | Reg. 611/2013; TDDDG; which rules apply to non-public services |
| NIS2 | An organisation in a sector of the national NIS2 law (in Germany roughly from 50 staff, BSIG s. 28)? A significant incident? | **24 hours** early warning, **72 hours** notification, one month after it the final report (Art. 23(4)); Germany: BSIG s. 32(1), the same steps, to the joint reporting office of BSI and BBK | whether the organisation is in scope (BSIG s. 28(5) to (8) has exceptions, for example telecoms, energy networks and DORA firms); what is "significant"; other states |
| CRA (Reg. 2024/2847) | Does the organisation **make** software or devices sold in the EU? Is there an actively exploited vulnerability in the product, or a severe incident hitting its security? | Art. 14, **applies since 11 September 2026**, also to products placed on the market before (Art. 69(3)): **24 hours** early warning, **72 hours** notification; final report 14 days after a fix is available (vulnerability) or one month after the notification (incident); to the CSIRT and ENISA through the single reporting platform; the users of the product are told too (Art. 14(8)) | whether the thing is a "product with digital elements"; exceptions in Art. 2 (for example medical devices); a mere user of the product has no duty under Art. 14 |
| DORA | A financial entity? A major ICT-related incident? | Art. 19 with Art. 5 of Delegated Reg. 2025/301: first notification **4 hours** after classifying it as major, at the latest **24 hours** after awareness; intermediate report 72 hours after that; final report one month later; clients too if their financial interests are affected | the classification criteria; the weekend rule in Art. 5(4) to (6) |
| Trust services (eIDAS) | A trust service provider? | Art. 19 of Reg. 910/2014 was deleted from 18 October 2024 (NIS2 Art. 42). Qualified providers: Art. 24(2)(fb) as inserted by Reg. 2024/1183, 24 hours "of the incident". Non-qualified: new Art. 19a(1)(b), 24 hours "of having become aware". Both: to the supervisory body **and the identifiable people affected** | the consolidated text; which body is the recipient |
| AI Act | Provider of a high-risk AI system? Serious incident (Art. 3(49))? | section 3 below | when Art. 73 applies to a given system |
| Medical devices | Does the organisation make the device? A serious incident with it? | MDR Art. 87: at the latest **15 days**, **10 days** (death or serious deterioration), **2 days** (serious public health threat) | in vitro devices (Reg. 2017/746); duties of hospitals |
| Police | A crime (hacking, blackmail, theft)? | A report is the controller's choice; the EDPB breach template has a field for it | whether a report is required in the country |
| Insurance, contracts, works council | Does a policy or contract require notice? Staff data? A works council? | not read | all of it: ask the user to check the documents now; notice windows can be short |

Named from common knowledge, not read: listed companies (ad-hoc disclosure, Market Abuse
Regulation Art. 17) and laws outside the EU, for example Switzerland. Name them when the
facts fit and write "not checked".

## 3. AI Act, Art. 73 in more detail

- Who: providers of high-risk AI systems. Deployers: Art. 26(5) says they inform the
  provider first, then importer or distributor and the market surveillance
  authorities; if the provider cannot be reached, Art. 73 applies "mutatis mutandis".
  (The duty to report is not in Art. 73(4); that paragraph is the 10-day limit for a
  death.)
- What: a serious incident, Art. 3(49): (a) death or serious harm to health; (b) serious
  and irreversible disruption of critical infrastructure; (c) infringement of Union law
  that protects fundamental rights; (d) serious harm to property or environment.
  A significant GDPR breach caused by such a system can fall under (c): check it.
- To whom: the market surveillance authorities of the Member States where it happened
  (Art. 73(1)), not the data protection authority by default.
- When (Art. 73(2) to (4)): immediately after a causal link is established or
  reasonably likely, **at the latest 15 days** after the provider or deployer becomes
  aware; **2 days** for a widespread infringement or Art. 3(49)(b); **10 days** for a
  death. An incomplete first report is allowed (73(5)). Do not change the system in a
  way that affects the assessment before telling the authorities (73(6)).
- Dates: Reg. (EU) 2026/1744 sets **2 December 2027** (Annex III systems) and **2 August
  2028** (Annex I products) for Chapter III Sections 1 to 3, and adds Art. 75(1a):
  providers of systems under AI Office competence report there. Art. 73 is outside
  those Sections; from when it bites for a given system is **not checked**. Do not say
  "2 August 2027"; that date was the original one for Annex I and no longer applies.
- Art. 73(9) and (10): for some systems equivalent EU rules (for example for medical
  devices) limit the AI Act report to Art. 3(49)(c).

## 4. Not checked

Everything in the right-hand column of the table; also the recitals of the acts and any
national law not named. Write "not checked" for each regime you mention without having
read it.
