# 🇩🇪 Germany — DSK DPIA List (Art. 35(4))

> **Non-public bodies only.** This file covers controllers and processors in the non-public sector. For a German **public body** write "not checked for public bodies", name the competent data protection supervisory authority (Datenschutzaufsichtsbehörde) as the body to ask, and give no answer on a national list. Ask "public or non-public?" before you use this file.
> **Two German checks** (see the end of this file): the duty to designate a data protection officer when an assessment is required (s. 38(1) sentence 2 BDSG), and works council co-determination (s. 87(1) no. 6 BetrVG), which is checked whether or not an assessment is required.

**Authority:** Datenschutzkonferenz (DSK) — Conference of the Independent Data Protection Supervisory Authorities of the Federation and the Länder.
**Document:** "Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist" (English: "List of processing activities for which a DPIA is to be carried out"). The Hamburg publication of the same list carries the title "Liste von Verarbeitungsvorgängen nach Art. 35 Abs. 4 DS-GVO für die gemäß Art. 35 Abs. 1 DS-GVO eine Datenschutz-Folgenabschätzung von Verantwortlichen im nicht-öffentlichen Bereich durchzuführen ist". Colloquially the "DSFA-Muss-Liste" (the official documents do not call it a blacklist).
**Version:** 1.1 of 17.10.2018 (replaces the list of 18.07.2018). No newer version was found on the DSK site on 2026-12-04 (checked the DSK homepage, *Orientierungshilfen* and *Kurzpapiere* pages; unverified beyond that — re-check before relying on it after a significant time gap).
**Official sources (read in full, 2026-12-04):**
- German PDF (5 pp.): https://www.datenschutzkonferenz-online.de/media/ah/20181017_ah_DSK_DSFA_Muss-Liste_Version_1.1_Deutsch.pdf — byte-identical to the LDA Bayern copy https://www.lda.bayern.de/media/dsfa_muss_liste_dsk_de.pdf (SHA-256 `c42fa3be…8ef8b027`). The Hamburg copy (9 pp., different layout, also "Version 1.1, Stand 17.10.2018") was cross-checked for entry 8.
- Official English translation (6 pp.): https://www.datenschutzkonferenz-online.de/media/ah/20181017_ah_DPIA_list_1_1__Germany_EN.pdf (SHA-256 `220ebd6d…b32e`). The English wording below is taken from this translation.
**Scope:** Controllers in the **non-public sector** (nicht-öffentlicher Bereich). Public bodies are not covered by this list (see "Not covered" below).
**Legal character:** The list is expressly **not exhaustive** and supplements Art. 35(1) and (3) GDPR (Note 1 of the list). It follows the WP 248 rev.01 approach and uses its nine criteria (a)–(i) (Note 2). An entry marked "if at least one further criterion applies" (entries 1 and 2) is conditional; entries 5 and 10 apply only if **all** listed conditions are met.
**Character:** 17 numbered entries, each with a "maßgebliche Beschreibung der Verarbeitungstätigkeit" (relevant description of the processing activity), "typische Einsatzfelder" (typical fields of application) and "Beispiele" (examples). Entry 8 is the only one aimed at employee behaviour. **There is no whistleblowing entry and no entry for telecommunications data, smart devices in general, or "AI-based evaluation of mood" as such** (entry 11 covers AI use to steer interaction or evaluate personal aspects; entry 13 covers automated audio/video evaluation of personality).

> Correction notice: an earlier copy of this file carried a 12-entry list that did not match the official list (different entries, order and qualifiers; data-loss prevention as an unqualified no. 5, whistleblowing as no. 12). The list below replaces it; see CHANGELOG.md. Cite entries as "DSK list v1.1, no. N" and never from earlier copies.

---

## Contents
- The official list (v1.1, 17.10.2018)
- Reading the list for common scenarios
- Two German checks (non-public bodies)
- Not covered by this list / separately stated, not verified by this pass

## The official list (v1.1, 17.10.2018)

Wording of the "maßgebliche Beschreibung": German original (DE) and official English translation (EN). Fields and examples: English from the official translation; the German original is in the German PDF.

### No. 1
**DE:** Verarbeitung von biometrischen Daten zur eindeutigen Identifizierung natürlicher Personen, wenn mindestens ein weiteres folgendes Kriterium aus WP 248 Rev. 01 zutrifft: Daten zu schutzbedürftigen Betroffenen; Systematische Überwachung; Innovative Nutzung oder Anwendung neuer technologischer oder organisatorischer Lösungen; Bewerten oder Einstufen (Scoring); Abgleichen oder Zusammenführen von Datensätzen; Automatisierte Entscheidungsfindung mit Rechtswirkung oder ähnlich bedeutsamer Wirkung; Betroffene werden an der Ausübung eines Rechts oder der Nutzung einer Dienstleistung bzw. Durchführung eines Vertrags gehindert.
**EN:** Processing of biometric data for the unique identification of natural persons if at least one of the following criteria from WP 248 Rev. 01 applies: data concerning vulnerable data subjects; systematic monitoring; innovative use or application of new technological or organisational solutions; evaluation or scoring; matching or combining datasets; automated decision making with legal or similar significant effect; when the processing in itself prevents data subjects from exercising a right or using a service or a contract.
**Fields:** Verwendung von biometrischen Systemen zur Zutrittskontrolle oder für Abrechnungszwecke / use of biometric systems for access control or billing purposes.
**Examples:** A company uses fingerprint sensors for access control in certain areas. A school canteen offers students "payment by fingerprint".
*Note:* the list does not state that biometric identification alone suffices — a further WP 248 criterion is required.

### No. 2
**DE:** Verarbeitung von genetischen Daten im Sinne von Artikel 4 Nr. 13 DSGVO, wenn mindestens ein weiteres folgendes Kriterium aus WP 248 Rev. 01 zutrifft: (same seven criteria as no. 1).
**EN:** Processing of genetic data within the meaning of Article 4 No. 13 GDPR, if at least one of the following criteria from WP 248 Rev. 01 applies: (same seven criteria as no. 1).
**Fields:** Früherkennung von Erbkrankheiten / early detection of hereditary diseases; Genetische Datenbanken zur Abstammungsforschung / genetic databases for genealogical research.
**Examples:** A clinic uses DNA tests for the early detection of hereditary diseases in newborns. A company offers an ancestry service and maintains a database of genetic data of a large number of persons.

### No. 3
**DE:** Umfangreiche Verarbeitung von Daten, die dem Sozial-, einem Berufs- oder besonderen Amtsgeheimnis unterliegen, auch wenn es sich nicht um Daten gemäß Art. 9 Abs. 1 und 10 DS-GVO handelt.
**EN:** Large-scale processing of data subject to social, professional or special official secrecy, even if it is not data in accordance with Art. 9 para. 1 and 10 GDPR.
**Fields:** Betrieb eines Insolvenzverzeichnisses / operation of an insolvency register; Träger von großen sozialen Einrichtungen / large providers of social services; Große Anwaltssozietät / large law firms.
**Examples:** A company offers a comprehensive directory of private insolvencies. A large law firm specialising in family law matters.

### No. 4
**DE:** Umfangreiche Verarbeitung von personenbezogenen Daten über den Aufenthalt von natürlichen Personen.
**EN:** Large-scale processing of personal data about the location of natural persons.
**Fields:** Fahrzeugdatenverarbeitung – Car Sharing / Mobilitätsdienste (vehicle data processing – car sharing / mobility services); Fahrzeugdatenverarbeitung – Zentralisierte Verarbeitung der Messwerte oder Bilderzeugnisse von Umgebungssensoren (centralised processing of measured values or images from vehicle sensors); Offline-Tracking von Kundenbewegungen in Warenhäusern, Einkaufszentren o. ä. (offline tracking of customer movements in department stores, shopping centres, etc.); Verkehrsstromanalyse auf der Grundlage von Standortdaten des öffentlichen Mobilfunknetzes (traffic flow analysis based on location data of the public mobile network).
**Examples:** A car-sharing or other mobility service processing extensive position and accounting data; a company collecting data that vehicles generate about their environment (e.g. to find free parking spaces or improve automated driving); a company processing GPS, Bluetooth and/or mobile phone signals of passers-by and customers to track routes and shopping behaviour.

### No. 5
**DE:** Zusammenführung von personenbezogenen Daten aus verschiedenen Quellen und Verarbeitung der so zusammengeführten Daten, sofern (a) die Zusammenführung oder Verarbeitung in großem Umfang vorgenommen werden, (b) für Zwecke erfolgen, für welche nicht alle der zu verarbeitenden Daten direkt bei den betroffenen Personen erhoben wurden, (c) die Anwendung von Algorithmen einschließen, die für die betroffenen Personen nicht nachvollziehbar sind, **und** (d) der Erzeugung von Datengrundlagen dienen, die dazu genutzt werden können, Entscheidungen zu treffen, die Rechtswirkung gegenüber den betroffenen Personen entfalten, oder diese in ähnlich erheblicher Weise beeinträchtigen können.
**EN:** Matching or combining of personal data from various sources and processing of the data thus aggregated, provided that the merging or processing is carried out on a large scale; for purposes for which not all of the data to be processed have been collected directly from the data subjects; include the use of algorithms that are incomprehensible to the persons concerned; and serve to produce data bases which can be used to take decisions which have legal effect concerning the data subjects or which may have a similarly significant impact on them. *(All four conditions cumulative; the (a)–(d) lettering is added here — the original uses bullets.)*
**Fields:** Fraud-Prevention-Systeme / fraud prevention systems; Scoring durch Auskunfteien, Banken oder Versicherungen / scoring by credit agencies, banks or insurance companies.
**Examples:** An online shop operator's fraud check yields a risk value deciding whether purchase on account is offered; a credit agency, bank or insurer scoring creditworthiness, default risk or insurance risk.

### No. 6
**DE:** Mobile optisch-elektronische Erfassung personenbezogener Daten in öffentlichen Bereichen, sofern die Daten aus ein oder mehreren Erfassungssystemen in großem Umfang zentral zusammengeführt werden.
**EN:** Mobile optical-electronic recording of personal data in public areas, provided that the data from one or more recording systems are centrally consolidated on a large scale.
**Fields:** Fahrzeugdatenverarbeitung – Umgebungssensoren / vehicle data processing – environmental sensors.
**Example:** A company collects personal data that vehicles generate about their environment and uses it, e.g., to determine free parking spaces or to improve algorithms for automated driving.

### No. 7
**DE:** Umfangreiche Erhebung und Veröffentlichung oder Übermittlung von personenbezogenen Daten, die zur Bewertung des Verhaltens und anderer persönlicher Aspekte von Personen dienen und von Dritten dazu genutzt werden können, Entscheidungen zu treffen, die Rechtswirkung gegenüber den bewerteten Personen entfalten, oder diese in ähnlich erheblicher Weise beeinträchtigen.
**EN:** Large-scale collection and publication or transfer of personal data used to evaluate the behaviour and other personal aspects of individuals and which may be used by third parties to make decisions that have legal effect concerning the individuals assessed or that have a similarly significant impact on them.
**Fields:** Betrieb von Bewertungsportalen / operation of rating portals; Inkassodienstleistungen – Forderungsmanagement / debt collection – receivables management; Inkassodienstleistungen – Factoring / debt collection – factoring.
**Examples:** An online portal for public fine-grained rating of services of the self-employed (doctors, teachers); a company processing debtors' contract, invoice and financial-circumstances data on a large scale for its customers, possibly transmitting data to credit agencies; a factoring company taking over a large number of claims.

### No. 8 — employee behaviour (data-loss prevention, geolocation)
**DE:** Umfangreiche Verarbeitung von personenbezogenen Daten über das Verhalten von Beschäftigten, die zur Bewertung ihrer Arbeitstätigkeit derart eingesetzt werden können, dass sich Rechtsfolgen für die Betroffenen ergeben oder diese Betroffenen in anderer Weise erheblich beeinträchtigt werden.
**EN:** Large-scale processing of personal data on the conduct of employees, which can be used to evaluate their work activities with legal or similar significant effect.
**Fields (verbatim):** "Einsatz von Data-Loss-Prevention Systemen, die systematische Profile der Mitarbeiter erzeugen" / "Use of data loss prevention systems that generate systematic profiles of employees"; "Geolokalisierung von Beschäftigten" / "Geolocalization of employees".
**Examples:** Central recording of activities (e.g. Internet traffic, mail traffic and use of removable media) at the workplace with the aim of detecting undesirable behaviour (e.g. sending internal documents); a company having movement profiles of employees created (RFID, mobile phone tracking or GPS) to secure personnel (security guards, firefighters), protect valuable property (truck with cargo, cash transport) or coordinate field assignments.
*Note:* DLP and geolocation are **typical fields of application** of this entry, not stand-alone entries. Apply the entry's own description (column 1) first: large-scale processing of data on the conduct of employees that "eingesetzt werden können" (can be used, so capacity is enough, not actual use) to evaluate their work activity with legal or similarly significant effect. A DLP tool or a geolocation system can meet that description even where the fields column does not name it; the fields are typical examples (read in DSK list v1.1, p. 3, 2026-12-20).

### No. 9
**DE:** Erstellung umfassender Profile über die Interessen, das Netz persönlicher Beziehungen oder die Persönlichkeit der Betroffenen.
**EN:** Creation of comprehensive profiles on the interests, the network of personal relationships or the personality of data subjects.
**Fields:** Betrieb von Dating- und Kontaktportalen / dating and contact portals; Betrieb von großen Sozialen Netzwerken / large social networks.
**Example:** A web portal creates user profiles to generate the most suitable contact suggestions.

### No. 10
**DE:** Zusammenführung von personenbezogenen Daten aus verschiedenen Quellen und der Verarbeitung der so zusammengeführten Daten, sofern (a) die Zusammenführung oder Verarbeitung in großem Umfang vorgenommen werden, (b) für Zwecke erfolgen, für welche nicht alle der zu verarbeitenden Daten direkt bei den betroffenen Personen erhoben wurden, (c) die Anwendung von Algorithmen einschließen, die für die betroffenen Personen nicht nachvollziehbar sind, und (d) der Entdeckung vorher unbekannter Zusammenhänge zwischen den Daten für nicht im Vorhinein bestimmte Zwecke dienen.
**EN:** Matching or combining of personal data from various sources and processing of the data thus aggregated, provided that the merging or processing is carried out on a large scale; for purposes for which not all of the data to be processed have been collected directly from the data subjects; include the use of algorithms that are incomprehensible to the persons concerned; and serve the discovery of previously unknown connections inside the data for purposes that are not predetermined. *(All four conditions cumulative.)*
**Fields:** Big-Data-Analyse von Kundendaten, die mit Angaben aus Drittquellen angereichert wurden / big-data analysis of customer data enriched with third-party information.
**Example:** A company with a large customer base links purchasing and web-shop behaviour with third-party creditworthiness data and social-media advertising data (incl. data on addressed members provided by the social media operator) to find information that can increase sales.

### No. 11
**DE:** Einsatz von künstlicher Intelligenz zur Verarbeitung personenbezogener Daten zur Steuerung der Interaktion mit den Betroffenen oder zur Bewertung persönlicher Aspekte der betroffenen Person.
**EN:** Use of artificial intelligence to process personal data to control interaction with the data subject or to evaluate personal aspects of the data subject.
**Fields:** Kundensupport mittels künstlicher Intelligenz / customer support through artificial intelligence.
**Examples:** A call centre automatically evaluates the mood of callers; a company uses a conversational system that processes personal data by AI to advise customers.

### No. 12
**DE:** Nicht bestimmungsgemäße Nutzung von Sensoren eines Mobilfunkgeräts im Besitz der betroffenen Personen oder von Funksignalen, die von solchen Geräten versandt werden, zur Bestimmung des Aufenthaltsorts oder der Bewegung von Personen über einen substantiellen Zeitraum.
**EN:** Unintended use of sensors of a mobile phone in the possession of the persons concerned or of radio signals transmitted by such devices to determine the whereabouts or movement of persons over a substantial period of time.
**Fields:** Offline-Tracking von Kundenbewegungen in Warenhäusern, Einkaufszentren o. ä. / offline tracking of customer movements in department stores, shopping centres, etc.; Verkehrsstromanalyse auf der Grundlage von Standortdaten des öffentlichen Mobilfunknetzes / traffic flow analysis based on location data of the public mobile network.
**Example:** A company processes WLAN, Bluetooth or mobile phone signals of passers-by and customers to track routes and shopping behaviour.

### No. 13
**DE:** Automatisierte Auswertung von Video- oder Audio-Aufnahmen zur Bewertung der Persönlichkeit der Betroffenen.
**EN:** Automated evaluation of video or audio recordings to evaluate the personality of those affected.
**Fields:** Telefongespräch-Auswertung mittels Algorithmen / telephone call evaluation using algorithms.
**Example:** A call centre automatically evaluates the mood of callers.

### No. 14
**DE:** Erstellung umfassender Profile über die Bewegung und das Kaufverhalten von Betroffenen.
**EN:** Creation of comprehensive profiles on the movement and purchasing behaviour of those affected.
**Fields:** Erfassung des Kaufverhaltens unterschiedlicher Personenkreise zur Profilbildung und Kundenbindung unter Zuhilfenahme von Preisen, Preisnachlässen und Rabatten / recording purchasing behaviour of different groups for profile building and customer retention with the aid of prices, discounts and rebates.
**Example:** A company uses loyalty cards recording purchasing behaviour (loyalty points as incentive) to create comprehensive customer profiles.

### No. 15
**DE:** Anonymisierung von besonderen personenbezogenen Daten nach Artikel 9 DS-GVO nicht nur in Einzelfällen (in Bezug auf die Zahl der betroffenen Personen und die Angaben je betroffener Person) zum Zweck der Übermittlung an Dritte.
**EN:** Anonymisation of personal data pursuant to Article 9 of the GDPR, not only in individual cases (in relation to the number of data subjects and the information per data subject) for the purpose of transmission to third parties.
**Fields:** Anonymisierung von besonderen Arten personenbezogener Daten nach Artikel 9 / anonymisation of special categories of personal data under Article 9 (the German PDF names no purpose in this field; the English translation adds "for research purposes" — a translation divergence in the official documents).
**Example:** Extensive special-category data anonymised by a pharmacy computing centre or an insurer, then processed for other purposes or passed on to third parties.

### No. 16
**DE:** Verarbeitung von personenbezogenen Daten gemäß Art. 9 Abs. 1 und Art. 10 DS-GVO – auch wenn sie nicht als „umfangreich" im Sinne des Art 35 Abs. 3 lit. b) anzusehen ist – sofern eine nicht einmalige Datenerhebung mittels der innovativen Nutzung von Sensoren oder mobilen Anwendungen stattfindet und diese Daten von einer zentralen Stelle empfangen und aufbereitet werden.
**EN:** Processing of personal data in accordance with Art. 9 para. 1 and Art. 10 GDPR — even if it is not to be regarded as "large scale" within the meaning of Art. 35 para. 3 lit. b) — provided that non-recurring data collection takes place by means of the innovative use of sensors or mobile applications and these data are received and processed by a central office. *(The official English renders "nicht einmalige" as "non-recurring"; it means collection that is not a one-off, i.e. repeated.)*
**Fields:** Einsatz von Telemedizin-Lösungen zur detaillierten Bearbeitung von Krankheitsdaten / telemedicine solutions for detailed remote processing of health data.
**Example:** A physician uses a web portal or app for video consultation and to collect and process health data systematically via sensors (e.g. blood sugar, oxygen mask).

### No. 17
**DE:** Verarbeitung von Daten gemäß Art. 9 Abs. 1 und Art. 10 DS-GVO – auch wenn sie nicht als „umfangreich" im Sinne des Art 35 Abs. 3 lit. b) anzusehen ist – sofern die Daten durch die Anbieter neuer Technologien dazu verwendet werden, die Leistungsfähigkeit der Personen zu bestimmen.
**EN:** Processing of data in accordance with Art. 9 para. 1 and Art. 10 GDPR — even if it is not to be regarded as "large scale" within the meaning of Art. 35 para. 3 lit. b) — provided that the data are used by the providers of new technologies to determine the performance of the persons.
**Fields:** Zentrale Speicherung der Messdaten von Sensoren, die in Fitnessarmbändern oder Smartphones verbaut sind / central storage of measurement data from sensors in fitness wristbands or smartphones.
**Example:** A company offers a service processing fitness-wristband data to improve training.

### Notes (Hinweise) of the list
1. The list is not exhaustive; it supplements Art. 35(1) and (3) GDPR. Any processing likely to result in high risk requires a DPIA.
2. The list follows WP 248 rev.01 and its nine criteria: (a) sensitive or highly personal data, (b) vulnerable data subjects, (c) large scale, (d) systematic monitoring, (e) innovative use of new technology or organisation, (f) evaluation or scoring, (g) matching or combining datasets, (h) automated decision-making with legal or similar significant effect, (i) data subjects prevented from exercising a right or using a service or contract.

---

## Reading the list for common scenarios

- **Employee monitoring (DLP, e-mail/internet logging, geolocation):** check no. 8; also no. 4/no. 12 for location tracking and, if AI evaluates behaviour or personality, no. 11/no. 13. Apply the description of no. 8 (column 1) first; DLP and geolocation are typical examples, not the only cases. A DLP tool without systematic profiles can still meet that description if the data can be used to evaluate work activity at scale; if the description is not met, fall back to Art. 35(1)/(3) and the WP 248 criteria (employees are vulnerable data subjects under WP 248 criterion 7).
- **Biometric access control:** no. 1 — only with at least one further WP 248 criterion (e.g. systematic monitoring, vulnerable data subjects such as pupils or employees, innovative technology).
- **Credit scoring / fraud prevention:** no. 5 (all four conditions) and, for publication/transfer of evaluating data, no. 7.
- **Whistleblowing channels, telecom metadata, smart-home/wearable data in general:** **not** DSK list entries. Assess under Art. 35(1)/(3) and the WP 248 criteria (wearables used to determine performance and processing Art. 9 data: no. 17).

## Two German checks (non-public bodies)

Both read in the official text on 2026-12-20 (gesetze-im-internet.de; bundesarbeitsgericht.de).

1. **Data protection officer, whatever the headcount.** Applies when the threshold result is "required", including when a DSK entry matches. s. 38(1) sentence 2 BDSG: "Nehmen der Verantwortliche oder der Auftragsverarbeiter Verarbeitungen vor, die einer Datenschutz-Folgenabschätzung nach Artikel 35 der Verordnung (EU) 2016/679 unterliegen, ... haben sie unabhängig von der Anzahl der mit der Verarbeitung beschäftigten Personen eine Datenschutzbeauftragte oder einen Datenschutzbeauftragten zu benennen." The duty falls on the controller or the processor. Tell the user: even a small employer needs an officer once the processing is subject to an assessment. (Exception where an Art. 35(10) law says so, for example s. 307(1) SGB V.) The general designation duties (Art. 37(1) GDPR; s. 38(1) sentence 1 BDSG, as a rule at least 20 persons constantly engaged in automated processing) exist apart from the assessment and are not examined here.
2. **Works council, whether or not an assessment is required.** s. 87(1) no. 6 BetrVG: the works council co-determines, where no law or collective agreement regulates the matter, the "Einführung und Anwendung von technischen Einrichtungen, die dazu bestimmt sind, das Verhalten oder die Leistung der Arbeitnehmer zu überwachen". Trigger: a works council exists, no statute or collective agreement regulates the matter, and the equipment is objectively suited to monitor behaviour or performance (BAG, 16 July 2024, 1 ABR 16/23, para. 25: "objektiv geeignet"; "Auf die subjektive Überwachungsabsicht des Arbeitgebers kommt es nicht an"). Then add a stop: co-determination before introduction and use, by agreement or by the conciliation board's award, which "ersetzt die Einigung" (s. 87(2) BetrVG), and document it in the assessment. Whether a particular system meets the trigger was not checked beyond this wording.

## Not covered by this list / separately stated, not verified by this pass

- **Public sector:** the DSK list is for the non-public sector. Whether and where Länder or federal authorities published separate lists for public bodies was **not verified**; controllers that are public bodies should consult their competent Datenschutzaufsichtsbehörde directly.
- **EDPB consistency review:** the DSK list was submitted to the EDPB under Art. 64(1)(a) (an EDPB Opinion exists for the German lists); the Opinion number and any resulting amendments were **not verified**.
- **§203 StGB (professional secrecy):** criminal liability for unauthorised disclosure of professionally privileged information (lawyers, doctors, tax advisors, auditors, etc.). A breach involving such data can carry criminal exposure in addition to GDPR duties; processors handling §203 data must meet §203 StGB requirements alongside Art. 28 GDPR; the 2017 reform of §203(3) StGB permits outsourcing to IT service providers under strict conditions. (German-law context, not part of the DSK list; **not checked against the statute**.) Relevant to list no. 3.
