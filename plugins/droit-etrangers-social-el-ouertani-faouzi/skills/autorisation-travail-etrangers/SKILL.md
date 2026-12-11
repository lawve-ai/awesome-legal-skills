---
name: autorisation-travail-etrangers
description: Autorisation de travail des ressortissants étrangers non-UE/EEE/Suisse en France — régime du code du travail (L.5221-2 et s., R.5221-1 et s.), articulation avec le CESEDA, opposabilité de la situation de l'emploi, liste des métiers en tension, articulation avec les accords bilatéraux, sanctions du travail sans autorisation et droits du salarié étranger.
---
# Autorisation de travail des étrangers

## Périmètre et articulation avec les autres skills

Ce skill couvre le régime de l'**autorisation de travail** proprement dite (code du travail, L.5221-1 et s., R.5221-1 et s.) — distinct du titre de séjour (CESEDA), même si les deux sont souvent liés. **Une carte de séjour "salarié" ou "travailleur temporaire" vaut déjà autorisation de travail** ; d'autres titres (étudiant au-delà d'un seuil d'heures, demandeur d'asile sous conditions) nécessitent une autorisation de travail distincte et séparée.

- Pour le titre de séjour lui-même (délivrance, renouvellement, refus, OQTF) → skill `sejour-contentieux`
- Pour la vérification d'un accord bilatéral applicable → skill `accords-bilateraux`, à croiser systématiquement avec ce skill (voir piège ci-dessous)
- Pour le dispositif temporaire "métiers en tension" ouvrant un titre de séjour (art. L.435-4 CESEDA, distinct de la dispense d'opposabilité de l'emploi ici traitée) → voir `sejour-contentieux`

## Principe de base — qui doit demander l'autorisation, et qui en dispose déjà

**Régime général (code du travail, art. L.5221-2 et R.5221-1)** : pour exercer une activité salariée en France, tout étranger non ressortissant UE/EEE/Suisse doit détenir une autorisation de travail. **La demande est faite par l'employeur** (ou le donneur d'ordre/l'entreprise utilisatrice en cas de détachement), jamais par le salarié lui-même — sauf exception du dispositif "métiers en tension" du CESEDA (art. L.435-4), où c'est le salarié qui dépose sa demande auprès de la plateforme de main-d'œuvre étrangère (PFMOE).

**Titres qui valent déjà autorisation de travail (art. R.5221-3, I)** — pas de démarche séparée nécessaire :
- Carte de séjour temporaire "travailleur temporaire" (art. L.421-3 CESEDA)
- Carte de séjour temporaire ou pluriannuelle "salarié" (art. L.421-1 ou L.313-17 CESEDA)
- Carte de séjour "salarié"/"travailleur temporaire" délivrée au titre de l'art. L.426-11 CESEDA
- Récépissé de renouvellement portant la mention "autorise son titulaire à travailler"
- Carte de séjour pluriannuelle "travailleur saisonnier" (art. L.421-34 CESEDA)

**Titres qui nécessitent une autorisation de travail distincte (art. R.5221-3, II)** :
- Carte "étudiant"/"étudiant-programme de mobilité" — mais seulement pour une activité salariée **supérieure à 60% de la durée annuelle de travail (964 heures)** ; en-deçà de ce seuil, pas d'autorisation nécessaire (à vérifier néanmoins au texte en vigueur, ce seuil pouvant être révisé)
- Attestation de demandeur d'asile, si les conditions d'accès au marché du travail sont remplies (CESEDA, art. L.554-1 à L.554-4 — généralement 6 mois sans décision OFPRA imputable au demandeur ; 9 mois en procédure Dublin selon la jurisprudence CJUE)

## Vérification préalable à l'embauche (code du travail, art. L.5221-8, R.5221-41, R.5221-42) — obligation de l'employeur, distincte de la demande d'autorisation

Avant toute embauche d'un salarié non ressortissant UE/EEE/Suisse (sauf s'il est déjà inscrit comme demandeur d'emploi auprès de France Travail), l'employeur doit **vérifier auprès de la préfecture l'existence du titre autorisant l'activité salariée**, en la saisissant **au moins 2 jours ouvrables avant la date d'effet de l'embauche**. La préfecture notifie sa réponse dans un délai de **2 jours ouvrables** à compter de la réception — **à défaut de réponse dans ce délai, l'obligation de vérification de l'employeur est réputée accomplie**. Ce mécanisme, distinct de la demande d'autorisation de travail elle-même, conditionne l'exonération de l'employeur en cas de titre finalement frauduleux (voir "Sanctions" ci-dessous) — un employeur qui n'a jamais saisi la préfecture ne peut pas se prévaloir de sa bonne foi.

## Opposabilité de la situation de l'emploi — le critère central (code du travail, art. R.5221-20)

L'autorisation de travail n'est accordée que si l'emploi proposé remplit l'une de ces deux conditions alternatives :
1. **L'emploi relève de la liste des métiers en tension** (CESEDA, art. L.421-4, qui renvoie lui-même à L.414-13 — même arrêté que le dispositif temporaire L.435-4 documenté dans `sejour-contentieux`, actuellement l'arrêté du 21 mai 2025, à vérifier systématiquement pour sa version en vigueur et la région concernée) — dans ce cas, la situation de l'emploi n'est **pas opposable**, l'employeur n'a rien à prouver sur ce point ;
2. **À défaut**, l'employeur doit prouver que l'offre d'emploi a été publiée pendant **3 semaines** auprès des organismes du service public de l'emploi (France Travail notamment) sans avoir pu être pourvue par une candidature répondant aux caractéristiques du poste.

**Autres conditions cumulatives de l'art. R.5221-20** (souvent oubliées) :
- L'employeur (et le donneur d'ordre/entreprise utilisatrice le cas échéant) respecte ses obligations sociales, n'a pas de condamnation pour travail illégal, infractions santé-sécurité, aide à l'entrée/séjour irrégulier, ou méconnaissance des règles de détachement
- L'employeur et le salarié satisfont aux conditions réglementaires d'exercice de l'activité (diplômes, qualifications requises le cas échéant)
- La rémunération proposée est conforme au SMIC ou à la convention collective applicable
- Pour un étudiant ayant achevé son cursus en France ou titulaire d'une carte "recherche d'emploi/création d'entreprise" : l'emploi doit être en adéquation avec le diplôme et l'expérience
- Pour un emploi saisonnier : preuve d'un logement décent pour la durée du séjour

**Dispense d'opposabilité de l'emploi propre aux diplômés** (art. L.421-4, second alinéa, distinct du mécanisme métiers en tension) : l'étudiant étranger diplômé au moins d'un master (ou d'un diplôme figurant sur une liste fixée par décret) dans un établissement habilité, qui présente un contrat de travail (CDI ou CDD) en lien avec sa formation et une rémunération supérieure à un seuil fixé par décret (modulé selon le niveau de diplôme), bénéficie également de la non-opposabilité — un mécanisme distinct à ne pas confondre avec la liste des métiers en tension.

## PIÈGE MÉTHODOLOGIQUE CENTRAL — l'accord bilatéral n'écarte pas automatiquement l'opposabilité de l'emploi

**Ne jamais présumer qu'un ressortissant couvert par un accord bilatéral (Algérie, Tunisie, Maroc, etc.) échappe à l'opposabilité de la situation de l'emploi.** C'est un piège réel, confirmé par une jurisprudence ancienne mais non démentie (CE, 3 juillet 1995, n°119014 ; CE, 22 mai 1996, n°142236 ; CE, 10 juin 1992, n°114830 ; CE, 26 mai 1997, n°165562 ; CE, 8 juillet 1996, n°140418 — tous fondés sur l'art. 7 b/7 bis de l'accord franco-algérien, rejetant le recours car l'opposabilité de l'emploi avait été légalement appliquée par le préfet).

Le mécanisme est le suivant : l'accord bilatéral prévoit généralement que le contrat de travail visé **constitue** l'autorisation de travail (ex. art. 7 b de l'accord franco-algérien : "cette mention constitue l'autorisation de travail exigée par la législation française"), **mais ce visa reste soumis aux mêmes critères d'instruction que le droit commun**, notamment l'opposabilité de l'emploi — sauf si l'accord lui-même prévoit une dispense explicite (ce qui n'est pas systématique). L'accord bilatéral fixe la **procédure et le titre délivré**, pas nécessairement une dispense de fond sur la situation de l'emploi.

**Méthode à appliquer systématiquement** : pour tout dossier de première demande de titre "salarié" concernant un ressortissant couvert par un accord bilatéral (voir skill `accords-bilateraux`), vérifier explicitement — au texte de l'accord et à la jurisprudence récente propre à cet accord — si l'opposabilité de l'emploi est ou non écartée. Ne jamais transposer une solution valable pour un accord à un autre sans revérifier (cohérent avec la règle déjà posée dans `accords-bilateraux`). Croiser également avec le dispositif métiers en tension (L.421-4/L.414-13, ci-dessus) qui, lui, écarte bien l'opposabilité de l'emploi indépendamment de tout accord bilatéral, dès lors que le métier et la zone géographique figurent sur la liste en vigueur.

## Sanctions du travail sans autorisation

**Pour l'employeur** (code du travail, art. L.8251-1 — interdiction, art. L.8256-2 — sanction pénale) : le fait d'embaucher, conserver à son service, ou employer un étranger non muni du titre l'autorisant à travailler est puni de **5 ans d'emprisonnement et 30 000€ d'amende par étranger concerné** (amende multipliée par le nombre d'étrangers concernés) ; **10 ans et 200 000€ en cas de bande organisée**. Le fait de recourir sciemment aux services d'un employeur d'un étranger non autorisé est puni des mêmes peines (donneur d'ordre en cas de sous-traitance notamment). **Exonération** pour l'employeur de bonne foi trompé par un titre frauduleux, s'il a procédé aux déclarations et vérifications requises sans intention ni connaissance de la fraude.

Une amende administrative distincte (contribution spéciale, art. L.8253-1 et s.) peut également s'appliquer, indépendamment des poursuites pénales.

**Pour le salarié** : l'emploi sans autorisation n'est pas en lui-même pénalement sanctionné de la même manière, mais expose à un refus de titre de séjour et potentiellement à une OQTF (voir skill `sejour-contentieux`).

## Droits du salarié étranger employé sans autorisation (code du travail, art. L.8252-2) — point protecteur souvent méconnu

Le salarié étranger employé sans autorisation conserve des droits significatifs pour la période d'emploi illicite, malgré l'irrégularité de la situation :
- **Paiement du salaire et des accessoires** dus, selon le droit commun applicable à l'emploi — **présomption d'une durée de relation de travail de 3 mois**, à défaut de preuve contraire par l'employeur ; le salarié peut prouver par tout moyen une durée plus longue de travail effectif ;
- **En cas de rupture** : indemnité forfaitaire égale à **3 mois de salaire**, sauf si les règles de droit commun (préavis, indemnités de rupture) sont plus favorables ;
- **Prise en charge par l'employeur des frais d'envoi des rémunérations impayées** vers le pays de départ ou de reconduite, le cas échéant ;
- Si le travail était par ailleurs dissimulé (non-déclaration), le salarié bénéficie du régime le plus favorable entre celui du travail dissimulé (art. L.8223-1) et celui-ci ;
- Le conseil de prud'hommes peut ordonner le versement provisionnel de l'indemnité forfaitaire ;
- Ces dispositions ne font pas obstacle à une demande d'indemnisation complémentaire pour un préjudice distinct et non couvert.

**Deux mécanismes distincts à ne jamais confondre — précisés par Cass. soc., 11 mai 2023, n°20-22.472 (publié au Bulletin, arrêt de principe, vérifié et lu intégralement)** :
1. **Sur la nature du licenciement** : l'irrégularité du séjour constitue une cause objective justifiant la rupture, qui **exclut** le régime classique du licenciement (pas de procédure de licenciement à suivre, pas de dommages-intérêts pour licenciement sans cause réelle et sérieuse envisageables sur ce terrain).
2. **Sur l'indemnité forfaitaire de 3 mois** : cette irrégularité **n'est pas constitutive en soi d'une faute** qui priverait le salarié de l'indemnité forfaitaire — **la Cour de cassation casse une décision qui avait refusé l'indemnité au motif que l'employeur ignorait l'expiration du titre du salarié.** La connaissance ou l'ignorance de l'employeur quant à l'irrégularité est **indifférente** au droit à l'indemnité forfaitaire de l'art. L.8252-2, 2° — l'employeur ne peut pas s'exonérer de cette indemnité en invoquant sa bonne foi sur ce point précis (distinct de l'exonération de la sanction pénale, art. L.8256-2, qui elle repose spécifiquement sur la bonne foi et les vérifications faites).

**Point pratique pour une consultation** : un salarié étranger qui découvre, ou dont l'employeur reconnaît, l'absence d'autorisation de travail valable **n'est pas démuni** — il conserve un droit à rémunération et à indemnisation, indépendamment de sa situation administrative, **même si l'employeur affirme ne pas avoir su ou ne pas être responsable**. Ce n'est pas un moyen de régularisation du séjour, mais un moyen de recours purement salarial devant le conseil de prud'hommes, à ne jamais oublier de mentionner — y compris quand un employeur invoque, comme argument pour ne rien devoir, l'irrégularité même du salarié.

## Stratégie contentieuse devant le conseil de prud'hommes

Un salarié étranger sans autorisation de travail peut et doit saisir le conseil de prud'hommes pour faire valoir l'ensemble de ses droits — accès à la juridiction jamais conditionné à la régularité du séjour, aide juridictionnelle désormais accessible (Cons. const., 28 mai 2024, n°2024-1091/1092/1093 QPC), possibilité de substitution processuelle par un syndicat (art. L.8255-1 CT). Voir `references/strategie-prudhommes-sans-papiers.md` pour la méthode complète : preuve de la relation de travail, procédure (bureau de conciliation, référé), délais de prescription (3 ans salaires, 2 ans exécution, 12 mois rupture — art. L.1471-1 CT), distinction stratégique selon le motif exact du licenciement, calcul des indemnités cumulables (premier et second planchers de l'art. L.8252-2/L.8223-1 CT), discrimination liée à l'origine, solidarité financière du donneur d'ordre (art. L.8254-2 et, depuis la loi du 26 janvier 2024, obligation d'injonction L.8254-2-1 et solidarité pénale-civile L.8254-2-2), garanties AGS (plafond 96 120€ en 2026) et recouvrement OFII.

## Méthode de recherche et de vérification

1. **Identifier le titre de séjour actuel** et vérifier s'il vaut déjà autorisation de travail (art. R.5221-3, I) ou s'il nécessite une démarche séparée (art. R.5221-3, II)
2. **Vérifier si un accord bilatéral s'applique** (skill `accords-bilateraux`) et, si oui, revérifier spécifiquement si l'opposabilité de l'emploi est écartée par cet accord ou non — ne jamais présumer
3. **Vérifier la liste des métiers en tension en vigueur** (arrêté à jour, région exacte du dossier — voir méthode détaillée dans `sejour-contentieux`) avant de conclure à l'opposabilité ou non de l'emploi
4. **Pour un changement d'employeur ou de poste** : toujours vérifier qu'une nouvelle demande d'autorisation de travail est déposée — un titre "salarié" ne couvre pas automatiquement tout emploi ou tout employeur (voir jurisprudence citée dans `sejour-contentieux`, TA Melun 28/05/2026 sur ce point précis pour un ressortissant tunisien)
5. **En cas de doute sur une situation d'emploi déjà en cours sans autorisation valable** : évaluer séparément (a) le risque pour l'employeur (pénal), (b) le risque pour le salarié (séjour), et (c) les droits acquis du salarié (art. L.8252-2) — ne jamais traiter ces trois volets comme un bloc unique, ce sont des logiques et des juridictions différentes (pénal, administratif, prud'homal).

## Références disponibles

- `references/strategie-prudhommes-sans-papiers.md` — stratégie complète devant le conseil de prud'hommes pour un salarié étranger sans autorisation de travail (procédure, preuve, délais, indemnités, syndicats, AGS, OFII), vérifiée contre le texte intégral du Code du travail.
