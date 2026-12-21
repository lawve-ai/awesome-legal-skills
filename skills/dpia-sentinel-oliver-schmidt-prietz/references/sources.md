# Official Sources and References

Authoritative documents underpinning this skill. Use for citations in DPIA reports and when users need to verify guidance against primary sources. Corrected on 2026-12-20 against the official pages named in each entry.

## Contents
- Core legal framework
- Central EDPB/WP29 guidance
- EDPB opinions on national lists
- EDPB subject-specific guidance
- EDPS material
- European Commission
- National lists: official sources
- CNIL PIA methodology toolkit
- EU AI Act interplay
- Regulatory horizon: Digital Omnibus

---

## Core Legal Framework

- **Article 35 GDPR** — EUR-Lex (https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). Use the official text only; not commentary sites.
- **Recitals 84, 89–96 GDPR** — Rationale for DPIA, high-risk factors, connection to DPbD/DPbDf, prior consultation
- **Article 36 GDPR** — Prior consultation where DPIA indicates high residual risk
- **Articles 24, 25, 32 GDPR** — Accountability, DPbD/DPbDf, security (DPIA demonstrates compliance)
- **Article 83(4)(a) GDPR** — Fines for infringements of Arts. 25 to 39 (including Art. 35): up to 10 000 000 EUR or, for an undertaking, up to 2 % of total worldwide annual turnover, whichever is higher (read 2026-12-20).

## Central EDPB/WP29 Guidance

- **EDPB DPIA Template v1.0** — "Template for Data Protection Impact Assessment ('DPIA')", adopted 10 March 2026 for public consultation. First harmonised EU-wide DPIA document structure (Sections 0–6). Introduces explicit modulating factors, two risk tracks (inherent-by-design + operational), implementation status tiers, and four-outcome verdict. Source: edpb.europa.eu/news/news/2026/enhancing-compliance-and-consistency-edpb-adopts-dpia-template_en
- **EDPB DPIA Template Explainer v1.0** — Accompanying guidance on completing the DPIA template. Methodology-agnostic — controllers may use any DPIA methodology; the template records the minimum required information. Adopted 10 March 2026.
- **WP 248 rev.01** — "Guidelines on DPIA and determining whether processing is 'likely to result in a high risk'" (4 April 2017, revised 4 October 2017). EC Newsroom doc_id=47711. The central EU-level DPIA guidance establishing the 9 criteria, two-criteria rule, and Annex 2 (criteria for acceptable DPIA). Remains authoritative; the 2026 template builds on it without replacing it.
- **WP 251 rev.01** — Guidelines on automated individual decision-making and profiling (Article 29 Working Party; file https://ec.europa.eu/newsroom/article29/redirection/document/49826, read 2026-12-20). Section VI, p. 29: Art. 35(3)(a) also applies to decision-making that is not wholly automated.
- **EDPB Guidelines 3/2018** — Territorial scope of the GDPR (Art. 3); section 2(c), p. 20: online collection alone is not "monitoring". File https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf, read 2026-12-20.
- **EDPB Guidelines 8/2022** — Identifying a controller or processor's lead supervisory authority (v2.1); paras. 19 and 21. File https://www.edpb.europa.eu/system/files/documents/2023-04/edpb_guidelines_202208_identifying_lsa_targeted_update_v2_en.pdf, read 2026-12-20.
- **German labour and data protection law** — s. 87 BetrVG (https://www.gesetze-im-internet.de/betrvg/__87.html); s. 38 BDSG (https://www.gesetze-im-internet.de/bdsg_2018/__38.html); BAG, 16 July 2024, 1 ABR 16/23, para. 25 (https://www.bundesarbeitsgericht.de/entscheidung/1-abr-16-23/). All read 2026-12-20.
- **EDPB Endorsement 1/2018** — Confirms WP29 documents remain valid as EDPB Guidelines.

## EDPB Opinions on National Lists (Art. 64(1)(a))

Opinions on the draft Art. 35(4) lists of national authorities. Checked on 2026-12-20 at the EDPB: **Opinion 21/2018** on the draft list of Slovakia (adopted 25 September 2018) and **Opinion 6/2019** on the draft list of Spain (12 March 2019). The Garante's page lists **Opinion 12/2018** for Italy. The other opinion numbers and the total count ("22 opinions") previously given here were not verified and are removed; use the EDPB register of decisions.

Exemption lists under Art. 35(5): opinions on draft exemption lists also exist in the register; their numbers were not verified here, and no Spanish Art. 35(5) opinion was found. This skill reproduces no exemption list.

Key principles from the Opinions:
- National lists further specify Art. 35(1); they are **not exhaustive**
- Lists must acknowledge WP 248 rev.01
- EDPB identified "core" processing types that should appear on all blacklists for consistency

EDPB Register of Decisions (consistency mechanism) indexes all Opinions and national lists: edpb.europa.eu/our-work-tools/consistency-findings/register-decisions

## EDPB Subject-Specific Guidance

- **EDPB Opinion 28/2024** (December 2024) — AI models and GDPR. Dual-phase DPIA (training + deployment), anonymization challenge, legitimate interest for scraping.
- **EDPB Guidelines 1/2024** — Legitimate interest (Art. 6(1)(f)). Relevant for LIA integration in DPIA, especially data scraping for AI training.
- **EDPB Guidelines 3/2019** — Video surveillance. Biometric threshold (CCTV vs. FRT), Art. 9 implications. Version 2.0, adopted 29 January 2020; official file https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_201903_video_devices_en_0.pdf (read 2026-12-20; its version history also lists a version 2.1 of 26 February 2020, "amending material mistake"). Used: section 8 "Storage periods and obligation to erasure", paras. 120-121 (pp. 27-28): storage "in most cases" erased "ideally automatically, after a few days"; beyond 72 hours more argument for the necessity of storage is needed; the controller defines and demonstrates the period. See `risk-catalog.md` (video surveillance).
- **EDPB Guidelines 1/2020** — Connected vehicles. Privacy by design, edge computing recommendation, data categories in vehicles.
- **EDPB 2025 Guidelines on Pseudonymisation** — Pseudonymization as risk reducer, technical requirements for effectiveness.
- **EDPB 2023 Coordinated Enforcement Action Report** — Cloud computing in public sector, Schrems II transfer risks in DPIAs.

## EDPS Material (EU Institutions — Reg. 2018/1725)

- **EDPS Decision on DPIA list** — Processing operations subject to DPIA for EU institutions (Art. 39 of Reg. 2018/1725). Annex 1 contains criteria aligned with WP 248.
- **EDPS report structure for a DPIA** — "Accountability on the ground, Part II, Annex 3" (a template structure for a DPIA report), as cited in the EDPS DPIA survey report (https://www.edps.europa.eu/system/files/2025-09/2025-09-08_dpia_survey_report_en.pdf, read 2026-12-20). The same report says the EDPS decision of 16 July 2019 on the lists is reproduced in "Annex 5 to Part 1". An "Annex 6" named here earlier was not found.
- Source: edps.europa.eu/data-protection-impact-assessment-dpia_en

## European Commission

- **"When is a DPIA required?"** — Plain-language guidance. commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/obligations/when-data-protection-impact-assessment-dpia-required_en

## National SA Lists — Official Sources

### Blacklists (Art. 35(4))
| Jurisdiction | Authority | Official Source |
|-------------|-----------|-----------------|
| 🇩🇪 Germany | DSK | datenschutzkonferenz-online.de — DSFA Muss-Liste v1.1 of 17.10.2018 (17 entries): media/ah/20181017_ah_DSK_DSFA_Muss-Liste_Version_1.1_Deutsch.pdf; English: media/ah/20181017_ah_DPIA_list_1_1__Germany_EN.pdf |
| 🇫🇷 France | CNIL | délibération 2018-327 of 11.10.2018 (14 types): cnil.fr/sites/cnil/files/atoms/files/liste-traitements-aipd-requise.pdf (JORF/Légifrance text not obtained) |
| 🇮🇪 Ireland | DPC | rev. 15.11.2018 (10 entries): dataprotection.ie/sites/default/files/uploads/2018-11/Data-Protection-Impact-Assessment.pdf |
| 🇧🇪 Belgium | APD/GBA | décision SG 01/2019 of 16.01.2019 (8 entries, in force 1.4.2019): autoriteprotectiondonnees.be/publications/decision-n-01-2019-du-16-janvier-2019.pdf |
| 🇵🇱 Poland | UODO | Komunikat of 17.06.2019, Monitor Polski 2019 poz. 666 (12 types): monitorpolski.gov.pl/M2019000066601.pdf |
| 🇳🇱 Netherlands | AP | Staatscourant 2019, 64418 of 27.11.2019 (17 entries): zoek.officielebekendmakingen.nl/stcrt-2019-64418.pdf |
| 🇮🇹 Italy | Garante | provv. n. 467 of 11.10.2018 [doc. web 9058979], Allegato 1 [doc. web 9059358] (12 entries) — garanteprivacy.it |
| 🇪🇸 Spain | AEPD | aepd.es/documento/listas-dpia-es-35-4.pdf (ES), listas-dpia-en-35-4.pdf (EN) |
| 🇫🇮 Finland | Tietosuojavaltuutettu | tietosuoja.fi/en/list-of-processing-operations-which-require-dpia |
| 🇭🇺 Hungary | NAIH | naih.hu/data-protection/gdpr-35-4-mandatory-dpia-list |
| 🇬🇷 Greece | HDPA | dpa.gr — article_35_dpia_list_en.pdf |
| 🇱🇹 Lithuania | VDAI | EDPB Register of Decisions |
| 🇬🇧 UK (comparative) | ICO | ico.org.uk — DPIA guidance (UK GDPR, based on WP 248) |

### Exemption lists (Art. 35(5))

Art. 35(5) lets an authority publish a list of processing for which no assessment is required. They exist (for example the CNIL's, https://www.cnil.fr/sites/cnil/files/atoms/files/liste-traitements-aipd-non-requise.pdf). **This skill reproduces none**; the four tables it carried earlier (France, Czech Republic, Spain, Austria) were wrong and are removed. Read the authority's official list; say "exemption list not checked here".

**Coverage note:** The table above lists authorities and their pages; only seven states (DE, FR, IE, BE, NL, IT, PL) have a country file with a checked list. Which other authorities have adopted lists, and whether lists changed after the dates in the files, was not checked. For any other state check the authority's website or the EDPB register of decisions, and write "not reproduced here".

**UK note (not EU-GDPR law):** the UK left the EU on 31 January 2020 and is not an EEA state; it has no EU Art. 35(4) blacklist and is not counted in the 22 above. The ICO's own high-risk-processing list (see the table above) operates under the UK's separate domestic **UK GDPR** regime, not the EU GDPR this skill covers, and is actively maintained as current UK law — it is not a frozen "pre-Brexit" EU-era artefact. It is included here only as a comparative reference. See SKILL.md's Art. 3 territorial-scope gate before treating any UK-only processing as covered by this skill.

## CNIL PIA Methodology Toolkit

- **PIA 1 — Methodology:** cnil.fr/sites/cnil/files/atoms/files/cnil-pia-1-en-methodology.pdf
- **PIA 2 — Template** and **PIA 3 — Knowledge bases** (as named on the CNIL page, https://www.cnil.fr/en/privacy-impact-assessment-pia, read 2026-12-20)
- **PIA Software Tool:** Open-source, github.com/LINCnil/pia

## EU AI Act Interplay

- **EU AI Act** (Regulation (EU) 2024/1689), consolidated text of 27 July 2026 including Regulation (EU) 2026/1744 (EUR-Lex ELI https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng, read 2026-12-20; the page says it has no legal effect, the Official Journal text governs). Used: Art. 6(3), 26(7), (9), (11), 27(1), (4), 113(c). Dates: Chapter III sections 1 to 3 apply from 2 December 2027 (Annex III systems) and 2 August 2028 (Annex I systems). See `threshold-steps.md` step 9.
- A joint opinion of the EDPB and EDPS on DPIA and FRIA, named here in an earlier version without a number, was **not verified**: do not cite it. Art. 27(4) AI Act itself allows a FRIA to cross-refer to the DPIA.

## Regulatory horizon — Digital Omnibus (PROPOSED, not in force)

The Commission's Digital Omnibus Regulation (**COM(2025) 837 final**, 19 November 2025, procedure **2025/0360(COD)**; the GDPR amendments are in **Article 3** of that proposal) would change Art. 35. Art. 3 point 9 of the proposal replaces Art. 35(4), (5) and (6): the Board would prepare proposals for one EU list of processing that requires an assessment, one EU list of processing that does not, and a common template and methodology; the Commission could adopt them by implementing act (new Art. 35(6a) to (6c)); national lists would remain valid until then (Art. 35(6c)). Art. 3 point 8 amends Art. 33 (breach notification). The text read contains no amendment of Art. 30 (an earlier version of this file said it did; that was wrong).

**Status:** on 2026-12-20 the European Parliament's Legislative Observatory (https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)) showed the procedure at "Awaiting committee decision" (Parliament, first reading; draft report 22 June 2026). It is a **proposal, not law**: apply current Art. 35. Check the Observatory again before you cite its status.

*Instrument note:* the Digital Omnibus package of 19 November 2025 is COM(2025) 836 (Digital Omnibus on AI, 2025/0359(COD)), COM(2025) 837 (Digital Omnibus Regulation, data, privacy and cybersecurity, GDPR amendments in Art. 3) and COM(2025) 838 (European Business Wallets). There is no COM(2025) 833. Primary source: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex:52025PC0837
