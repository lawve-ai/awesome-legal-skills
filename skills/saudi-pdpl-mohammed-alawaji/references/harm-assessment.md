# Applying the harm test

Sources: Implementing Regulation of the PDPL (PDF of July 2025), Art. 24(1) and (5) (EN pp. 16–17, AR p. 14); Personal Data Protection Law, Art. 1(11) and Art. 20 (EN pp. 2 and 9, AR pp. 2 and 9); SDAIA Personal Data Breach Incidents Procedural Guide (G-BRE), Issue 1.0, October 2024, Stage Two (p. 6).
Paraphrased for this skill; not SDAIA's text. The screening questions and the decision table below are a suggested method written for this skill, not prescribed by the Law or SDAIA. In outputs call it a "suggested method".

## The two tests in current law

| Notice | Test in the text | Source |
|---|---|---|
| To SDAIA, within 72 hours of awareness | The incident may harm the personal data, or the data subject, or conflict with the data subject's rights or interests | IR.24(1) |
| To data subjects, without undue delay | The breach may cause damage to their data or conflict with their rights or interests | LAW.20(2), IR.24(5) |

Points to keep in mind:
- The Arabic «من شأن» means "is capable of" or "is likely to": a possibility of harm is enough; actual harm is not required.
- Harm to **the personal data itself** counts for the SDAIA notice (for example destruction or corruption without a backup), even if no person is yet affected.
- G-BRE p. 6 gives examples of harm to data subjects: harm to exercising their rights, physical harm (stalking, assault), economic harm (fraud, identity theft).

## Screening questions (suggested method, not prescribed by the Law or SDAIA)

Ask, and record each answer with its evidence:

1. **What happened?** Disclosure, destruction or unlawful access (IR.1(3))? Confirmed or suspected?
2. **Whose data, how many?** Categories of data subjects; actual or approximate number.
3. **What data?** Any sensitive data (LAW.1(11)), credit data, national ID or iqama numbers, financial account or card data, passwords or credentials, location, data on minors?
4. **Who got it?** Unknown external party, public internet, a known and trusted recipient, an internal staff member without need to know?
5. **Is it recoverable or contained?** Was data retrieved, deleted by the recipient with confirmation, or still exposed? Was it encrypted with the key not exposed?
6. **Is the data still intact and available?** Any loss or corruption without a usable backup?
7. **What could follow?** Fraud, identity theft, discrimination, reputational or psychological harm, physical risk, loss of access to services, inability to exercise rights.

## Decision table (suggested method, not prescribed by the Law or SDAIA)

| Situation | Suggested reading under current law | What to recommend |
|---|---|---|
| Any of: sensitive or credit data; identity or financial data; credentials; data on minors; unknown recipient; public exposure; data lost or corrupted with no backup | Threshold likely met | Notify SDAIA within 72 hours of awareness; notify data subjects without undue delay where harm to them is likely |
| Limited data, trusted recipient, quickly contained with written confirmation of deletion, no sensitive data | Threshold may not be met | Show the reasoning for each question; recommend qualified review; document the decision in the incident record; if any doubt remains, recommend notifying |
| Facts unknown (scope, data types, recipient) | Cannot be determined | Say so; do not conclude "no notice". Treat the 72-hour clock as running; prepare the SDAIA notice with known facts and use IR.24(2) for later information |

## Rules for any "not notifiable" conclusion

Never tell the user that no notice is needed without all of the following:
1. The answers to every screening question, with the evidence relied on.
2. The specific reason the IR.24(1) and IR.24(5) tests are not met.
3. A recommendation that a qualified person (legal or DPO) reviews the conclusion before the 72-hour deadline.
4. A recommendation to record the incident and the decision in the incident record (IR.24(3) requires documentation of reports and corrective measures; documenting a no-notice decision is recommended good practice, not a stated requirement).
5. The note that LAW.20(1) itself is unqualified and that the pending draft amendments would require SDAIA notice for any breach (see `pending-draft-2026.md`).
6. A reminder that other reporting duties (for example to the National Cybersecurity Authority) are separate (IR.24(4)).
