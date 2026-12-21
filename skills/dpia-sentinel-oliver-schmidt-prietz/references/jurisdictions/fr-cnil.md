# 🇫🇷 France — CNIL DPIA List (Art. 35(4)) and DPIA Methodology

**Authority:** Commission Nationale de l'Informatique et des Libertés (CNIL).
**Document:** "Liste des types d'opérations de traitement pour lesquelles une analyse d'impact relative à la protection des données est requise" (annex to CNIL délibération n° 2018-327 of 11 October 2018, which adopted the list; guidelines: délibération n° 2018-326 of the same date).
**Version:** adopted 11 October 2018 after EDPB Opinion of 25 September 2018. The CNIL's page (https://www.cnil.fr/fr/liste-traitements-aipd-requise, read 2026-12-04, carrying 2026 news items) still presents this list and says it "comporte quatorze types d'opérations de traitement". No amendment found. The PDF exists in two byte-different builds (metadata ModDate 5 Feb 2019 and 7 Feb 2019 — the latter also served as `liste-traitements-avec-aipd-requise-v2.pdf`); their extracted text is **identical**.
**Official sources (read in full, 2026-12-04):**
- PDF linked from the CNIL page: https://www.cnil.fr/sites/cnil/files/atoms/files/liste-traitements-aipd-requise.pdf (SHA-256 `d74f3ff4…6eb2dbd`); "v2" build https://www.cnil.fr/sites/default/files/atoms/files/liste-traitements-avec-aipd-requise-v2.pdf (SHA-256 `cf3130c4…51ff`).
- The French wording below is quoted from the PDF. The English glosses are this skill's own unofficial renderings (the CNIL list was read in French only).
- Not obtained: the JORF/Légifrance text of délibération 2018-327 (Légifrance returned 403 to automated fetching); the CNIL page and PDF were used as the primary source instead. The press-reported JORF publication date (6 November 2018) is **unverified**.
**Legal character:** non-exhaustive; processing not listed may still need a DPIA if it is likely to result in high risk under the nine WP 248 criteria (CNIL page). The table gives, for each type, the WP 248 criteria it fulfils and examples.
**Exemption list:** the CNIL also publishes a separate Art. 35(5) list of processing for which no assessment is required. This skill does not reproduce it; read it at the CNIL's site (https://www.cnil.fr/sites/cnil/files/atoms/files/liste-traitements-aipd-non-requise.pdf). Where the user relies on it, write "exemption list not checked here".

> Correction notice: an earlier copy of this file carried a 10-entry list that did not match the official 14-entry list. Three of its entries are not on the CNIL list at all (large-scale systematic monitoring of publicly accessible areas; "anti-fraud processing through systematic profiling and scoring" as a stand-alone type; "large-scale processing of data concerning vulnerable persons" as a generic type). Its genetic and biometric entries lacked the official "vulnerable persons" limits, and its employee-monitoring entry lacked the CNIL's "constant" qualifier. Official entries it omitted: health processing by health / medico-social establishments (no. 1), social and health alerts (no. 5), professional alerts / whistleblowing (no. 6), profiling leading to contract exclusion (no. 8), profiling using external sources (no. 10), social / medico-social support (no. 13), and large-scale location data (no. 14). See CHANGELOG.md. Cite entries as "CNIL list (délibération 2018-327), no. N".

---

## Contents
- The official list (14 entries; numbering is the order of the table — the CNIL table is unnumbered)
- Reading the list
- CNIL PIA Methodology (not part of the list; not re-verified in this pass)
- Not verified by this pass

## The official list (14 entries; numbering is the order of the table — the CNIL table is unnumbered)

Criteria are the WP 248 criteria the CNIL attaches to each type ("Critères issus des lignes directrices du CEPD qu'ils remplissent").

### No. 1 — Health processing by health / medico-social establishments
**FR:** Traitements de données de santé mis en œuvre par les établissements de santé ou les établissements médico-sociaux pour la prise en charge des personnes.
**EN:** Health-data processing by health or medico-social establishments for the care of persons.
**Criteria:** sensitive data; "vulnerable" persons.
**Examples (FR):** traitements « de santé » mis en œuvre par les établissements de santé (hôpital, CHU, cliniques, etc.) : dossier « patients » ; algorithmes de prise de décision médicale ; dispositifs de vigilances sanitaires et de gestion du risque ; dispositifs de télémédecine ; gestion du laboratoire de biologie médicale et de la pharmacie à usage intérieur, etc. ; traitement portant sur les dossiers des résidents pris en charge par un centre communal d'action sociale (CCAS) ou par un établissement d'hébergement pour personnes âgées dépendantes (EHPAD) [sic "EPHAD" in the PDF].

### No. 2 — Genetic data of "vulnerable" persons
**FR:** Traitements portant sur des données génétiques de personnes dites « vulnérables » (patients, employés, enfants, etc.).
**EN:** Processing of genetic data of so-called "vulnerable" persons (patients, employees, children, etc.).
**Criteria:** sensitive data; vulnerable persons.
**Examples (FR):** mise en œuvre d'une recherche médicale portant sur des patients et incluant le traitement de leurs données génétiques ; traitement utilisé pour la gestion d'une consultation de génétique dans un établissement de santé.

### No. 3 — Profiling for HR management
**FR:** Traitements établissant des profils de personnes physiques à des fins de gestion des ressources humaines.
**EN:** Processing building profiles of natural persons for human-resources management.
**Criteria:** evaluation or scoring; vulnerable persons.
**Examples (FR):** traitement de détection et de gestion de « hauts potentiels » ; traitement visant à faciliter le recrutement, notamment grâce à un algorithme de sélection ; traitement visant à proposer des actions de formations personnalisées grâce à un algorithme ; traitement visant à détecter et à prévenir les départs de salariés sur la base de corrélations établies entre divers facteurs.

### No. 4 — Constant monitoring of employee activity
**FR:** Traitements ayant pour finalité de surveiller de manière constante l'activité des employés concernés.
**EN:** Processing whose purpose is to monitor the activity of the employees concerned on a constant basis.
**Criteria:** vulnerable persons; systematic monitoring.
**Examples (FR):** dispositif de cyber surveillance tels que ceux procédant à une analyse des flux de courriels sortants afin de détecter d'éventuelles fuites d'information (dispositifs dits de Data Loss Prevention) ; vidéosurveillance portant sur les employés manipulant de l'argent ; vidéosurveillance d'un entrepôt stockant des biens de valeur au sein duquel travaillent des manutentionnaires ; chronotachygraphe des véhicules de transport routier.
*Note:* the qualifier is "de manière constante" (constant). Data-loss-prevention e-mail analysis is named as an example of this entry.

### No. 5 — Alerts and reports in the social and health field
**FR:** Traitements ayant pour finalité la gestion des alertes et des signalements en matière sociale et sanitaire.
**EN:** Processing whose purpose is the management of alerts and reports in social and health matters.
**Criteria:** vulnerable persons; evaluation or scoring; sensitive data.
**Examples (FR):** dispositif de signalement de mineurs en danger ; traitement utilisé par une agence sanitaire pour la gestion d'une crise sanitaire ou d'une alerte sanitaire ; dispositif de signalement de situations de maltraitance sur des personnes vulnérables (personnes âgées, en situation de handicap, etc.).

### No. 6 — Alerts and reports in the professional field (whistleblowing)
**FR:** Traitements ayant pour finalité la gestion des alertes et des signalements en matière professionnelle.
**EN:** Processing whose purpose is the management of alerts and reports in professional matters.
**Criteria:** vulnerable persons; evaluation or scoring; sensitive data.
**Examples (FR):** dispositif de recueil d'alertes professionnelles pour les organismes privés ou publics concernés ; dispositif de recueil de signalements concernant des faits de trafic d'influence ou de corruption commis au sein de l'organisme ; dispositif d'alerte mis en œuvre dans le cadre du devoir de vigilance.

### No. 7 — Health-data warehouses and registers
**FR:** Traitements des données de santé nécessaires à la constitution d'un entrepôt de données ou d'un registre.
**EN:** Processing of health data necessary to set up a data warehouse or a register.
**Criteria:** sensitive data; vulnerable persons.
**Example (FR):** entrepôt de données de santé mis en œuvre par un établissement de santé ou une personne privée, pour servir des finalités de recherche.

### No. 8 — Profiling that may lead to exclusion from, or termination of, a contract
**FR:** Traitements impliquant le profilage des personnes pouvant aboutir à leur exclusion du bénéfice d'un contrat ou à la suspension voire à la rupture de celui-ci.
**EN:** Processing involving profiling of persons that may lead to their exclusion from the benefit of a contract, or its suspension or even termination.
**Criteria:** evaluation or scoring; matching or combining datasets.
**Examples (FR):** traitement établissant un score pour l'octroi de crédit ; traitement reposant sur une analyse comportementale visant à détecter des comportements « interdits » sur un réseau social ; traitement de lutte contre la fraude aux moyens de paiement.

### No. 9 — Pooled records of contractual breaches
**FR:** Traitements mutualisés de manquements contractuels constatés, susceptibles d'aboutir à une décision d'exclusion ou de suspension du bénéfice d'un contrat.
**EN:** Pooled (shared) processing of established contractual breaches, likely to lead to a decision to exclude from or suspend the benefit of a contract.
**Criteria:** matching or combining datasets; automated decision-making with legal or similarly significant effect.
**Examples (FR):** traitement recensant les impayés et souscriptions irrégulières partagé par un secteur d'activité ; traitement des résiliations automobiles qui permet aux sociétés d'assurances de vérifier les antécédents d'un futur assuré lors de la demande de souscription d'un contrat d'assurance automobile.

### No. 10 — Profiling using data from external sources
**FR:** Traitements de profilage faisant appel à des données provenant de sources externes.
**EN:** Profiling processing that uses data from external sources.
**Criteria:** evaluation or scoring; matching or combining datasets; innovative use or application of new technological solutions.
**Examples (FR):** combinaison de données opérée par des courtiers en données (data brokers) ; traitement visant à personnaliser les publicités en ligne.

### No. 11 — Biometric data where vulnerable persons are among those identified
**FR:** Traitements de données biométriques aux fins d'identifier une personne physique de manière unique parmi lesquelles figurent des personnes dites « vulnérables » (élèves, personnes âgées, patients, demandeurs d'asile, etc.).
**EN:** Processing of biometric data for the unique identification of a natural person, among whom are so-called "vulnerable" persons (pupils, elderly persons, patients, asylum seekers, etc.).
**Criteria:** sensitive data; vulnerable persons.
**Examples (FR):** traitement basé sur la reconnaissance de l'empreinte digitale ayant pour finalité le contrôle de l'identité des patients ; contrôle d'accès à la cantine scolaire par reconnaissance du contour de la main.
*Note:* the entry is limited to populations that include vulnerable persons; it is not a general biometric entry.

### No. 12 — Social-housing applications and management
**FR:** Instruction des demandes et gestion des logements sociaux.
**EN:** Processing of applications for, and management of, social housing.
**Criteria:** sensitive data; evaluation or scoring.
**Example (FR):** traitement visant à permettre l'instruction des demandes de logement social en location ou en accession à la propriété.

### No. 13 — Social or medico-social support of persons
**FR:** Traitements ayant pour finalité l'accompagnement social ou médico-social des personnes.
**EN:** Processing whose purpose is the social or medico-social support of persons.
**Criteria:** sensitive data; evaluation or scoring; vulnerable persons.
**Examples (FR):** traitement mis en œuvre par un établissement ou une association dans le cadre de la prise en charge de personnes en insertion ou réinsertion sociale et professionnelle ; traitement mis en œuvre par les maisons départementales des personnes handicapées dans le cadre de l'accueil, l'hébergement, l'accompagnement et le suivi de ces personnes ; traitement mis en œuvre par un centre communal d'action sociale dans le cadre du suivi de personnes atteintes de pathologies chroniques invalidantes en situation de fragilité sociale.

### No. 14 — Large-scale location data
**FR:** Traitements de données de localisation à large échelle.
**EN:** Large-scale processing of location data.
**Criteria:** sensitive data; large scale; systematic monitoring; vulnerable persons; innovative use or application of new technological solutions.
**Examples (FR):** application mobile permettant de collecter les données de géolocalisation des utilisateurs ; fourniture d'un service de géolocalisation de mobilité urbaine utilisé par un grand nombre de personnes ; base de données « clients » des opérateurs de communication électronique ; mise en œuvre d'un système de billettique par des opérateurs de transport.

---

## Reading the list

- **There is no stand-alone CNIL entry** for: large-scale video surveillance of public areas, generic "anti-fraud scoring", generic biometric identification (no. 11 is limited to vulnerable populations), or generic "large-scale processing of vulnerable persons' data". Those fall to Art. 35(1)/(3) and the nine WP 248 criteria; do not cite a CNIL entry number for them.
- **Employee monitoring:** nos. 3 (HR profiling), 4 (constant monitoring; DLP and employee video named), 6 (professional alerts) and 14 (location).
- **Credit scoring / fraud:** no. 8; shared blacklists: no. 9; data brokers / ad personalisation: no. 10.

## CNIL PIA Methodology (not part of the list; not re-verified in this pass)

CNIL's PIA toolkit is public (PIA 1 methodology, PIA 2 knowledge bases, PIA 3 case studies; PIA software, github.com/LINCnil/pia). The description of its severity scale and "feared events" in earlier copies of this file was not re-checked against the toolkit in this pass; confirm on cnil.fr before relying on it for mapping to this skill's 5×5 scoring.

## Not verified by this pass

- The Légifrance/JORF text of délibération 2018-327 and its publication date.
- The EDPB Opinion number for the French list (the EDPB's opinion of 25 September 2018 is referenced by the CNIL page; its number was not checked).
