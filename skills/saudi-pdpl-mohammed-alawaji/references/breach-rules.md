# Breach notification rules

Sources: Personal Data Protection Law, Art. 8 (EN p. 5, AR p. 5) and Art. 20 (EN p. 9, AR p. 9); Implementing Regulation of the PDPL (PDF of July 2025), Art. 1(3) (EN p. 2, AR p. 2), Art. 17 (EN pp. 11–12, AR p. 10), Art. 23 (EN p. 16, AR p. 13), Art. 24 (EN pp. 16–17, AR p. 14), Art. 32(3)(d) (EN p. 23, AR p. 19); Rules Governing the National Register of Controllers, Art. 2 (EN p. 3, AR p. 3) and Art. 12(1) (EN p. 7, AR p. 7); SDAIA Personal Data Breach Incidents Procedural Guide (G-BRE), Issue 1.0, October 2024, Stage One (pp. 5–6), Stage Two (pp. 6–7), Stage Three (p. 7).
Paraphrased for this skill; not SDAIA's text.

## What counts as a breach (IR.1(3))

Any incident that leads to disclosure or destruction of personal data, or unlawful access to it, whether intentional or accidental, automated or manual. Arabic term: «تسرب البيانات الشخصية». LAW.20 uses three words: breach, damage, or illegal access («تسرب ... أو تلفها أو وصول غير مشروع إليها»). Lost devices, misdirected emails, ransomware, wrongful internal access and accidental deletion can all fall within it.

## Notifying SDAIA (IR.24(1)–(3))

| Point | Rule | Source |
|---|---|---|
| Who | The controller. The processor agreement must oblige the processor to tell the controller of a breach without undue delay (IR.17(1)(d)); see "Processor duties" below. G-BRE p. 6 adds a note, in the context of subsequent contracts under LAW.8 (subcontracting), that the processor or other entity follows the notice requirements in coordination with the controller; do not read that note more widely | IR.24(1), IR.17(1)(d), G-BRE p. 6 |
| When | Within 72 hours of the controller **becoming aware** of the incident («من وقت علمها بالحادثة»). The clock runs from awareness, not from when the breach happened | IR.24(1) |
| Threshold (current law) | If the incident may harm the personal data, or the data subject, or conflict with the data subject's rights or interests («إذا كان من شأن تلك الحادثة الإضرار بالبيانات الشخصية أو صاحب البيانات الشخصية أو كانت تتعارض مع حقوقه أو مصالحه») | IR.24(1); repeated in G-BRE p. 5 and NRC.12(1) |
| Channel | SDAIA's personal data breach notification service on the national data governance platform (NRC.12(1)); G-BRE p. 5 says the controller must be registered on the platform to use it. The duty to notify does not depend on registration: IR.24(1) binds every controller, while registration is mandatory only in the NRC.2 cases | G-BRE p. 5, NRC.12(1), NRC.2, IR.24(1) |
| Contents | (a) description: time, date and circumstances of the incident and when the controller became aware; (b) data categories, actual or approximate number of data subjects, type of personal data; (c) risks and actual or potential impact, measures taken to prevent or limit it, and future measures to avoid recurrence; (d) whether data subjects have been notified under IR.24(5) (the Arabic text and G-BRE say "has been or will be"); (e) contact details of the controller, its DPO if any, or another official with information on the incident | IR.24(1)(a)–(e) |
| Missing information | If any item cannot be provided within 72 hours, provide it as soon as possible with reasons for the delay | IR.24(2) |
| Keep | A copy of reports submitted, the corrective measures taken and supporting documents | IR.24(3), G-BRE p. 7 |
| Other regimes | IR.24 does not affect reporting duties to the National Cybersecurity Authority or under other laws | IR.24(4), G-BRE p. 5 |
| DPO | Where appointed, the DPO's tasks include notifying SDAIA of breaches | IR.32(3)(d) |

Note on the Law's wording: LAW.20(1) says the controller notifies the Competent Authority on knowing of any breach, damage or illegal access, "in accordance with the Regulations", with no harm qualifier. The harm threshold is in IR.24(1). The current reading applied in this skill is that IR.24(1)'s threshold governs the SDAIA notice. Because the Law itself is unqualified and the 2026 draft would remove the threshold, recommend notifying when in doubt and always flag a "not notifiable" conclusion for qualified review.

## Notifying data subjects (LAW.20(2), IR.24(5))

| Point | Rule | Source |
|---|---|---|
| When | Without undue delay («دون تأخير غير مبرر») | IR.24(5) |
| Threshold | If the breach may cause damage to their data or conflict with their rights or interests | LAW.20(2), IR.24(5) |
| Examples of damage | Harm to exercising data subject rights; physical harm such as stalking or assault; economic harm such as fraud or identity theft | G-BRE p. 6 |
| Language | Simple and clear | IR.24(5) |
| Contents | (a) description of the breach; (b) potential risks and the measures taken to prevent or limit them; (c) name and contact details of the controller and DPO if any, or other suitable contact means; (d) recommendations or advice to help the data subject avoid or limit the risks | IR.24(5)(a)–(d) |
| Means | Any appropriate means, following the data subject's preferred contact method (for example text message or email); where the harm reaches a large group at national level, also other means such as the controller's website, official social media accounts or the media | G-BRE pp. 6–7 |

## Containment and documentation (guidance)

G-BRE Stage Two (pp. 6–7) expects response and containment in line with good practice, including: identify the type and quantity of personal data; identify data that can be changed (for example passwords, email addresses, card numbers) and change it; identify the affected individuals. Stage Three (p. 7): keep copies of what was sent to SDAIA, the corrective actions and related records, and apply lessons learned. The controller must also have security measures to limit breach risk and follow NCA controls where they apply (IR.23).

## Processor duties (LAW.8, IR.17)

Relevant when a processor (for example a hosting, call-centre, payroll or software provider) is involved in the breach.

| Duty | Source |
|---|---|
| The controller may only use processors that give sufficient guarantees, must monitor their compliance, and stays responsible towards data subjects and SDAIA | LAW.8, IR.17(1) |
| The processor agreement must cover purpose, data categories, duration, the processor's duty to notify the controller of a breach without undue delay, foreign laws the processor is subject to, mandatory disclosures under Saudi law (notified to the controller), and sub-processors or other recipients | IR.17(1)(a)–(g) |
| The controller gives clear instructions; the processor tells the controller in writing, without delay, if an instruction would break Saudi law | IR.17(2) |
| The controller checks the processor's compliance periodically, and may appoint an independent third party to do so | IR.17(3) |
| A processor that breaks the controller's instructions or the agreement is treated as a controller and is directly accountable | IR.17(4) |
| Before using sub-processors, the processor keeps the level of protection, chooses sub-processors with sufficient guarantees, and obtains the controller's prior acceptance with a chance to object | IR.17(5) |

In a breach involving a processor: record when the processor learned of it and when it told the controller; check the agreement for the IR.17(1)(d) term; document any delay; consider whether instructions were broken (IR.17(4)). The controller still owns the SDAIA and data-subject notices (IR.24).

## Not defined in the texts (flag, do not decide)

- When exactly a controller "becomes aware" (for example when a processor knows, when a staff member first sees an alert, or when management confirms). Neither IR.24 nor G-BRE defines it.
- What to do when 72 hours from awareness have already passed. IR.24(2) covers late information, not a late notice. Recommend notifying immediately, giving the reasons for the delay, and recording it; flag for qualified review.
- How a controller that is not registered on the platform notifies SDAIA within 72 hours. The texts used here name no other channel. Recommend starting registration at once and contacting SDAIA, recording each attempt and its time in the incident record, and flag the point for qualified review. Do not invent a channel, address or form.
- Whether a breach affecting only encrypted data meets the threshold. Not addressed; assess case by case using the harm questions.
