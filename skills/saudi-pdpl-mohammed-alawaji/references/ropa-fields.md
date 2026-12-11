# Record of processing: required and guidance fields

Sources: Personal Data Protection Law, Art. 31 (EN p. 12, AR p. 13) and Art. 18 (EN p. 8, AR p. 9); Implementing Regulation of the PDPL (PDF of July 2025), Art. 33 (EN p. 24, AR p. 19), Art. 32(1) (EN p. 22, AR p. 19), Art. 21(d) (EN p. 14, AR p. 12); SDAIA Personal Data Processing Activities Records Guideline (G-ROPA), version 1.0, August 2024, sections "First" to "Fourth" (pp. 6–11).
Paraphrased for this skill; not SDAIA's text.

## Rules on the record itself (law)

| Rule | Source |
|---|---|
| Keep the record for as long as the processing continues and for five years after the processing activity ends | IR.33(1) |
| The record must be written | IR.33(2) |
| Keep it accurate and up to date | IR.33(3) |
| Make it available to SDAIA on request | IR.33(4), LAW.31 |
| The record's content depends on the nature of the controller's activity; keeping it does not override the duty to destroy data no longer needed | LAW.31, LAW.18 |
| A public entity that collects data indirectly, reuses it for another purpose or requests disclosure for a public interest must record those operations in its record | IR.21(d) |

The Data Protection Officer monitors and updates the record where one is appointed (IR.32(3)(f)).

## Minimum fields required by law

Every entry must have all of these. Mark each as **Required (law)** in the output.

| # | Field | What to capture | Source |
|---|---|---|---|
| R1 | Controller name and contact details | Legal name, address, contact channel | IR.33(5)(a), LAW.31(1) |
| R2 | Data protection officer details | Name or role and contact, where a DPO is required by IR.32(1) (public entity providing large-scale processing services; core activity needing regular and systematic monitoring; core activity based on sensitive data). If not required, say "Not required: reason" | IR.33(5)(b), IR.32(1) |
| R3 | Purposes of processing | Specific purpose(s), not "business operations" | IR.33(5)(c), LAW.31(2) |
| R4 | Categories of personal data | E.g. contact, identity, payroll, health; flag sensitive and credit data | IR.33(5)(d) |
| R5 | Categories of data subjects | E.g. employees, customers, dependants, minors | IR.33(5)(d), LAW.31(3) |
| R6 | Retention period | Expected period, and per data category where possible | IR.33(5)(e), LAW.31(6) |
| R7 | Recipients | Categories of recipients, and any entity to which data has been or will be disclosed | IR.33(5)(f), LAW.31(4) |
| R8 | Transfers outside the Kingdom | Whether data is or will be transferred or disclosed outside the Kingdom; if so, a description, the legal basis for the transfer and the recipients | IR.33(5)(g), LAW.31(5) |
| R9 | Security measures | Organisational, administrative and technical measures, where possible | IR.33(5)(h) |

Notes on the wording:
- LAW.31(6) asks for the expected retention period without qualification; IR.33(5)(e) adds "where possible" for the per-category periods. Treat an overall expected period as always required.
- LAW.31(4) speaks of "any other entity" to which data is disclosed; IR.33(5)(f) speaks of "categories of recipients". Record categories at least, and named recipients where known.
- A legal basis for the processing itself is not in the IR.33(5) list (only for transfers, R8). Processing still needs a lawful basis under LAW.5, LAW.6 and LAW.10; record it as a guidance field (G1 below) and check it with `legal-bases.md`.
- The Arabic IR.33(6) calls SDAIA's templates «نماذج استرشادية» (guidance templates). SDAIA's sample template is in G-ROPA section "Fourth".

## Guidance fields from G-ROPA (not law)

G-ROPA (pp. 8–11) lists further fields. The guideline states it is not binding. Mark these as **Guidance (G-ROPA)** in the output. The guideline marks some fields as mandatory, optional or mandatory where an impact assessment is needed, using colours that are not reproduced here; do not claim which colour a field carries.

| # | Field (paraphrased) | Use |
|---|---|---|
| G1 | Legal basis for the purpose | Check against LAW.5/LAW.6/LAW.10 and IR.11–IR.16 |
| G2 | Processing activity name and description | Enough detail to understand impact and risk |
| G3 | Activity start date and end date | End date drives the five-year retention of the entry (IR.33(1)) |
| G4 | Responsible business unit | |
| G5 | Personal dataset names, dataset owner, system or storage location | |
| G6 | Named recipients, with date, method and purpose of each disclosure | |
| G7 | Processor(s) and the obligations agreed with them | Check against IR.17 (see `processors.md`) |
| G8 | Countries of transfer | Part of R8 |
| G9 | How consent is obtained (if consent is the basis) | IR.11 |
| G10 | How data subject rights are handled | LAW.4, IR.3 |
| G11 | Record update: who last updated it and when | Update triggers: new activity, new purpose, changed basis, changed data or data subject categories |
| G12 | Impact-assessment indicators: sensitive data; linking datasets from different sources; data of people lacking legal capacity; number of data subjects; large-scale processing; frequency; novel technologies; automated decisions; product or service likely to cause serious harm; product or service offered to the public | These mirror IR.25(1) triggers; if any is "yes", recommend an impact assessment (impact assessment mode) |
| G13 | Breach reporting procedure for this record | |
| G14 | Impact assessment: reason, mandatory or optional, date, reference, summary of findings | |

## Retention of the record versus retention of the data

Two different periods. Do not confuse them:
- **Data retention** (R6): how long the personal data itself is kept; after the purpose ends it must be destroyed without undue delay unless a legal basis or court case requires keeping it (LAW.18).
- **Record retention**: the record entry itself is kept while processing continues and for five years after the activity ends (IR.33(1)).
