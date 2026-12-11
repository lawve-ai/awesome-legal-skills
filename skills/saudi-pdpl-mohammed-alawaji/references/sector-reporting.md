# Other regulators' reporting duties (sector rules)

Verified on 7 December 2026 against the official texts listed below (SAMA Rulebook pages, CMA, NCA and CST PDFs, and the MCIT copy of the Telecommunications and Information Technology Act).
Paraphrased for this skill; not the regulators' text. Quotations are short and in the language of the source.

## How to use this file

- These duties are **in addition to** SDAIA's notice under IR.24(1). IR.24 does not affect reporting duties to the National Cybersecurity Authority or under other laws (IR.24(4)). A sector duty never extends or replaces SDAIA's 72 hours from awareness.
- Except where noted (Telecommunications and IT Act Art. 23(3)), these duties concern **cybersecurity or IT incidents generally**, not only personal data breaches. A personal data breach is often also such an incident; whether it is one under each framework is for the user and their reviewer.
- **Deadlines as worded.** Every first-notice duty below says "immediately" (or «فوراً» / «فور»). None of the verified texts gives a first-notice deadline in hours. Write "immediately", never a number of hours. Hour figures sometimes attributed to the NCA (for example 2, 12, 48 or 72 hours) come from draft response times for answering NCA requests, not from a reporting deadline; they are not used.
- **Not exhaustive.** If the user's sector is not covered here (for example the health sector or the Insurance Authority), or they are unsure which regulator applies, say that this skill has no verified sector rule for it and that the user should check with their regulator. Never guess a regulator, deadline, recipient or control number.
- This skill lists the duties and deadlines. It does not draft these regulators' reports, and it does not classify incident severity under their frameworks.

## Summary, ordered by deadline

| Regulator | Instrument | Applies to | First notice (as worded) | Follow-up | Media or public statements |
|---|---|---|---|---|---|
| SAMA | Cyber Security Framework 3.3.15 | SAMA Member Organisations | Immediately, for medium or high classified incidents | Formal report after resuming operations | "No objection" from SAMA before any media interaction |
| SAMA | IT Governance Framework 3.3.8 | SAMA Member Organisations | Immediately upon identification, medium or above with customer impact | Detailed report within five (5) days | Inform SAMA before disclosing information to the media |
| CMA and NCA | CMA Cybersecurity Guidelines 4.3.7 | Capital market institutions | Immediately on occurrence and identification of any security incident, to both | Official report to the CMA after resuming operations | Coordinate with the CMA before any media interaction |
| NCA | Violations schedule, violation no. 26 | Anyone subject to the NCA's powers | Immediately and directly | — | — |
| NCA | ECC-2:2024, 2-13-3 | Government entities; private owners or operators of critical national infrastructure | No deadline stated | Share incident reports with the NCA (no timing) | — |
| CST (ICT-CSIRT) | RT13, 9.1 and 9.2 | All ICT sector service providers | Immediately | Status reports every 5 business days at least; final report 20 business days | Communicate only with the relevant entities; statement on CST direction |
| NCA and CST | CRF RT08, section 5, item 6 | ICT service providers classified as critical national infrastructure | Immediately (report to the NCA, notify CST) | Share incident reports with CST | — |
| CST and the user | Telecommunications and IT Act, Art. 23(3) | Service providers | Immediately, to the Commission and to the user | — | — |

## SAMA (Saudi Central Bank)

**Cyber Security Framework (CSF), version 1.0, May 2017, control 3.3.15 "Cyber Security Incident Management"** (in force per the SAMA Rulebook). https://rulebook.sama.gov.sa/node/3956; framework: https://rulebook.sama.gov.sa/node/3837
- Applies to SAMA Member Organisations: banks, insurance and reinsurance companies, financing companies and credit bureaus operating in Saudi Arabia, and the Financial Market Infrastructure (node 3837).
- Control 5: inform "SAMA IT Risk Supervision" "immediately when a medium or high classified security incident has occurred and identified".
- Control 6: obtain "no objection" from SAMA IT Risk Supervision "before any media interaction related to the incident".
- Control 7: a formal incident report "after resuming operations" (no day count), covering among other things classification, dates, root cause, corrective actions, impact (including data leakage and number of customers affected) and estimated cost.

**IT Governance Framework (ITGF), 4 November 2021, control 3.3.8 "IT Incident Management"** (in force). https://rulebook.sama.gov.sa/en/node/4199
- Scope is IT incidents, wider than cybersecurity or personal data.
- Controls 9–10: inform the General Department of Cyber Risk Control "immediately upon identification" of a "Medium" or above classified incident with impact on customers, and of customer-affecting disruption or slowness of critical systems.
- Control 11: inform SAMA "before disclosing any information about the incident" to the media.
- Control 12: a detailed incident report "within five (5) days". The page does not say from when the days run or whether they are business days.

## CMA (Capital Market Authority, «هيئة السوق المالية»)

**«الدليل الاسترشادي للأمن السيبراني لمؤسسات السوق المالية» (Cybersecurity Guidelines for Capital Market Institutions), section 4.3.7.** The Arabic text is official (file of December 2019): https://cma.gov.sa/RulesRegulations/Guides/Documents/Cyber_Security_Guidelines_for_Financial_Market_Institutions.pdf. English translation (file of September 2020): https://cma.gov.sa/en/RulesRegulations/Guides/Documents/Cyber_Security_en.pdf. The PDFs show no version number or issue date.
- Applies to capital market institutions under CMA supervision; the CMA may apply it to any entity it supervises. The document calls itself "guidelines" (section 2.3); whether it binds as a rule is an open point.
- Control 5: «التنسيق مع هيئة السوق المالية قبل أي تفاعل إعلامي» (coordinate with the CMA before any media interaction about the incident).
- Control 6: notify **both** the NCA and the CMA's Information Security Department «فور وقوع أي حادثة أمنية وتحديدها» (immediately on the occurrence and identification of any security incident). There is no severity filter. The English translation of this control is garbled; follow the Arabic.
- Control 7: an official report to the CMA «بعد استئناف العمليات» (after resuming operations), no day count, by email to Cyber.Incidents@cma.org.sa (Arabic text; the English translation spells it differently, and the Arabic prevails).

## NCA (National Cybersecurity Authority, «الهيئة الوطنية للأمن السيبراني»)

**Essential Cybersecurity Controls ECC-2:2024** (published by the NCA on 31 July 2025; replaces ECC-1:2018). https://nca.gov.sa/en/regulatory-documents/controls-list/ecc/
- Applies to government entities and their affiliated companies and entities, and to private sector entities owning, operating or hosting critical national infrastructure.
- 2-13-3: incident and threat management must include reporting cybersecurity incidents to the NCA (2.13.3.3) and sharing incident notifications and reports with the NCA (2.13.3.4). **No deadline and no severity threshold are stated** (PDF p. 30).

**«جدول تصنيف مخالفات الأمن السيبراني وما يقابلها من العقوبات» (Cybersecurity Violations Classification and Corresponding Penalties schedule), published 30 October 2026.** https://nca.gov.sa/ar/news/cybersecurity-violations/
- Violation no. 26 (PDF p. 13): failing to notify the NCA «بشكل فوري ومباشر» (immediately and directly) of any actual or potential cybersecurity risk, threat or breach, through the Haseen portal («حصين») or any other means the NCA sets. Classified as a medium violation.
- The schedule implements the Legal Powers of the NCA (Royal Decree M/117). Public entities and their employees are excluded from these penalties and face disciplinary procedures instead. Do not estimate a fine.

## CST (Communications, Space and Technology Commission)

**Regulations for Cybersecurity Operations in the ICT Sector (RT13), second version, October 2023.** https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-516
- Applies to all service providers in the ICT sector (3.1.1); cybersecurity incidents generally.
- 9.1.1: start incident response on discovery and "inform ICT-CSIRT immediately", through CST's channels, followed by the incident reporting form.
- 9.1.4, 9.1.5 and the 9.2 table: status reports "Every 5 Business Days, at least"; final report "20 Business Days" (the start point is not stated).
- 9.1.7: communicate about the incident "with the relevant entities only". 9.1.9: issue a clarification statement on CST's direction. 9.1.10: notify affected entities such as clients.

**Cybersecurity Regulatory Framework (CRF) for Service Providers in the ICT Sector (RT08), second version, October 2023.** https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-413
- Section 5 (service providers classified as critical national infrastructure), item 6: "immediately report to the NCA and notify CST" when a cybersecurity incident occurs; item 7: share incident reports with CST (PDF p. 14).
- For service providers not classified as critical national infrastructure, no reporting duty was found in the pages checked; the detailed controls were not all read. Treat this as an open point, not as "no duty".

**«نظام الاتصالات وتقنية المعلومات» (Telecommunications and Information Technology Act), Art. 23(3).** https://www.mcit.gov.sa/sites/default/files/2023-12/نظام الاتصالات وتقنية المعلومات.pdf
- When a user's information or documents are exposed to a violation by any means, the service provider must protect them and «إشعار الهيئة والمستخدم فوراً بتفاصيل الواقعة» (notify the Commission and the user immediately of the details). "The Commission" is now CST.
- This is the one verified sector rule that is about user data, and it requires telling **the user** as well as the regulator.

## Media and public statements

Where the SAMA or CMA rule applies, flag that SAMA's "no objection" or coordination with the CMA is needed before any press, media or public statement. The rule is flagged for those statements only.

Plan the notice to data subjects on its own PDPL timing (without undue delay, LAW.20(2), IR.24(5)); never schedule it after, or make it conditional on, a sector media rule or a regulator's clearance. Do not put the data-subject notice after the media step in any suggested order of actions, and do not say it waits for the regulator. If it is unclear whether a particular notice to data subjects (for example a broad public channel) counts as a media interaction, state it as an open question for the qualified reviewer, for example: "Does notice through <channel> count as a media interaction under <rule>?"; do not resolve it by sequencing.

## Open points

- SAMA's recipient name "SAMA IT Risk Supervision" dates from 2017; the 2021 ITGF names the General Department of Cyber Risk Control. The current unit or channel was not confirmed.
- Supervision of insurers moved from SAMA to the Insurance Authority. Whether insurers still report under the SAMA CSF, and any Insurance Authority deadline, were not verified.
- No health sector reporting rule was verified.
- The NCA's 2025 controls for private entities that are not critical national infrastructure were not read.
- The CMA document's legal force (it calls itself guidelines) and its edition date are unconfirmed.
- The royal decree number of the Telecommunications and IT Act was not verified from the copy used.
