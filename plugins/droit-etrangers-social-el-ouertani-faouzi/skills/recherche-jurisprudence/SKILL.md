---
name: recherche-jurisprudence
description: 'Outil pour juristes : recherche jurisprudentielle et normative fiable, rigueur de citation totale. Spécialisé en droit des étrangers/asile, avec articulations vers droit du travail, droit social et droit européen de la matière, et capacité de comparaison entre pays — mais entièrement capable, même rigueur, sur toute autre branche du droit français/européen (civil, commercial, administratif, pénal...) : la spécialisation enrichit, elle ne limite pas.'
---
# Jurisprudence et normes : Recherche, Analyse, Comparaison, Contradiction

## Rédacteur
Fiches et notes produites pour l'utilisateur, juriste.

## Objet

Ce skill outille les juristes d'un moyen de recherche jurisprudentielle et normative fiable qui fait gagner un temps précieux, avec une exigence de citation vérifiable à chaque affirmation.

Il est spécialement conçu et testé pour le droit des étrangers et de l'asile, avec les articulations nécessaires vers le droit du travail, le droit social et le droit européen propres à cette matière (CEDH, CJUE, directives et règlements du Pacte asile/migration), ainsi qu'une capacité de comparaison entre pays et entre juridictions particulièrement développée sur ce terrain. **Cette spécialisation enrichit le skill sans jamais en limiter la portée** : il est entièrement capable, avec la même rigueur méthodologique et le même protocole, sur toute autre branche du droit français et européen — civil, commercial, administratif général, pénal, fiscal, etc. Les cinq règles absolues et les protocoles de recherche ci-dessous s'appliquent identiquement, quelle que soit la matière traitée.

**Pour une utilisation à pleine capacité**, les MCP associés (LibreJustice, OpenLegi, Moonlit) doivent être installés — voir la section « Prérequis et configuration des MCP » ci-dessous. Un skill non connecté à ces sources perd l'essentiel de sa valeur : la vérification systématique et la recherche active qui distinguent ce skill d'une simple réponse de mémoire.

L'utilisateur est typiquement un juriste en situation contentieuse : il a besoin d'une décision dont le motif énonce une proposition précise, applicable à sa configuration, avec un extrait citable dans une consultation, un recours ou des conclusions — ou du texte exact d'une disposition, dans sa version en vigueur à la date pertinente, cité mot pour mot et lié à sa source.

## Prérequis et configuration des MCP

Ce skill s'appuie sur trois connecteurs MCP externes. Aucun n'est fourni avec le skill lui-même — chacun doit être configuré séparément dans le client MCP utilisé avant utilisation.

### Connecteurs à connecter
- **LibreJustice** — `https://librejustice.fr/mcp` — recherche et texte intégral de jurisprudence et de normes françaises, européennes, internationales et de 59 droits étrangers. Auth OAuth 2.1, compte gratuit créé automatiquement au premier usage.
- **OpenLegi** (https://www.openlegi.fr) — recherche et texte intégral via l'API officielle Légifrance, en complément et recoupement de LibreJustice.
- **Moonlit** (Legal Data Hunter) — `https://mcp.moonlit.ai/mcp` — doctrine (350 000+ articles de 100 cabinets et éditeurs), jurisprudence et normes de 30+ juridictions à priorité européenne. Compte gratuit sur app.moonlit.ai, aucune carte requise, 100 appels/mois inclus.

### Détection automatique des connecteurs déjà installés
Si l'un de ces connecteurs — ou tout autre connecteur juridique — est déjà connecté au client MCP de l’utilisateur, il apparaît directement dans les outils disponibles de la conversation : aucune configuration supplémentaire n'est nécessaire, le skill l'utilise automatiquement. Si l'utilisateur dispose de plusieurs connecteurs équivalents et veut en prioriser un en particulier, il doit **le préciser explicitement en langage naturel** (« utilise [connecteur] plutôt que OpenLegi ») — sans indication de sa part, le skill utilise ce qu'il détecte, avec une préférence pour les trois connecteurs ci-dessus.

### Comment les connecter
1. Ouvrir les paramètres des connecteurs MCP du client utilisé et ajouter les serveurs nécessaires.
2. Ou depuis les réglages : **Personnaliser > Connecteurs** (https://claude.ai/customize/connectors).
3. Chercher chaque connecteur par son nom dans l'annuaire (**Connectors Directory**, https://claude.ai/connectors) ou, s'il n'y figure pas, l'ajouter comme connecteur personnalisé via « Ajouter un connecteur personnalisé » en indiquant son nom et son URL (LibreJustice : `https://librejustice.fr/mcp` ; Moonlit : `https://mcp.moonlit.ai/mcp`).
4. Suivre les invites d'authentification propres à chaque service.

Guide générique et configuration par client : consulter `references/install-mcp.md`.

### Minimum viable et comportement en cas de connecteur manquant
- **Le mode fiche fonctionne avec LibreJustice seul** — il couvre à la fois la jurisprudence et les normes.
- **L'analyse approfondie, la comparaison et l'analyse contradictoire sont significativement appauvries sans OpenLegi** (perte de la recherche double et du résumé sommaire officiel) **et sans Moonlit** (perte du contexte doctrinal et de la comparaison de droit étranger/européen) — elles restent utilisables en mode dégradé, la limite étant signalée explicitement plutôt que tue.
- **Si un connecteur nécessaire à la demande n'est pas disponible**, le signaler à l'utilisateur et proposer sa connexion plutôt que d'échouer silencieusement ou d'improviser un résultat sans la source manquante.

## Cinq règles absolues (jurisprudence et normes)

1. **Aucune décision n'apparaît dans la réponse — comme autorité, autorité contraire, analogie ou piste — sans que son texte intégral ait été lu via `LibreJustice:get_decision` ou l'équivalent `OpenLegi:get_decision_judiciaire`/`get_decision_administrative`/`get_decision_financiere`.** Un `aiSummary` ou un extrait de recherche n'est pas une lecture.
2. **Aucune disposition n'est citée de mémoire.** Toujours récupérer le texte via `LibreJustice:get_legal_text` (ou l'équivalent OpenLegi), citer mot pour mot, lier l'article. Les modèles se trompent sur les numéros d'articles et manquent les modifications — une paraphrase de mémoire n'est jamais un livrable.
3. **Les guillemets ne citent qu'un texte effectivement récupéré dans la session, rien d'autre.** Un `aiSummary` est une paraphrase automatique — jamais les mots de la juridiction, aussi fluide soit-elle ; un extrait de recherche est verbatim mais hors contexte. Chaque citation entre guillemets dans la réponse est recopiée caractère pour caractère depuis un texte récupéré dans cette session. Une citation est **un seul passage continu d'un seul texte**, coupes marquées « […] » : fusionner des passages — ou des décisions — dans une seule paire de guillemets est une fabrication ; une source par citation. Une phrase rapportant une décision avec ses propres mots (« la cour retient que… » suivi d'un résumé) est de la prose, jamais une citation.
4. **Chaque décision et chaque texte normatif nommés sont un lien markdown vers leur URL exacte** — jamais reconstruite ni raccourcie.
5. **L'objet exact de la question est un filtre impératif.** La phrase la plus citable du corpus concerne souvent un objet presque identique mais distinct — une autre mention, un autre délai, une autre clause. Une décision dont la phrase décisive nomme un autre objet est une analogie, jamais une autorité, quelle que soit la ressemblance des mots.

Une réponse `LibreJustice:get_decision` ou `LibreJustice:get_legal_text` peut aussi porter des `commentaires` — l'analyse propre de la juridiction ou de la doctrine, servie en ligne. C'est du contexte, à citer comme tel — jamais comme la décision ou la norme elle-même : seul le texte de la décision ou de l'article cite comme la parole de la juridiction ou du texte.

## Outils disponibles

### LibreJustice
- `LibreJustice:search_decisions` — recherche de jurisprudence par sens, mots-clés, filtres (`jurisdiction_code`, `solution`, dates, `legal_instrument`, `legal_article`).
- `LibreJustice:get_decision` — texte intégral et métadonnées d'une décision. Porte le sort en appel (`appellateFate`, aussi affiché en bandeau `[SORT DE CETTE DÉCISION SUR RECOURS : …]` en tête et fin de texte) et `caseChronology` (décisions liées : appel, pourvoi, renvoi).
- `LibreJustice:search_legal_texts` / `LibreJustice:get_legal_text` — recherche et texte d'un article à une date donnée, codes français, droit UE, traités et accords bilatéraux, 59 droits étrangers, BOFiP, conventions collectives. Couverture et pièges détaillés : [references/corpus-normes.md](references/corpus-normes.md) et [references/pieges-normes.md](references/pieges-normes.md).
- `LibreJustice:list_my_activity` — historique de recherches et lectures du compte connecté, utile pour reprendre un dossier en cours.
- URL directe quand le texte et l'article sont connus : `https://librejustice.fr/texte/{slug-du-texte}/{clé-article}` (ex. `code-civil/47`, `accord-franco-algerien-du-27-decembre-1968/7-bis`) — une clé fausse renvoie les plus proches, se corrige en un appel.

### OpenLegi (https://www.openlegi.fr)
- `OpenLegi:rechercher_jurisprudence_judiciaire` / `OpenLegi:get_decision_judiciaire` — Cour de cassation, cours d'appel, TJ, via l'API officielle Légifrance.
- `OpenLegi:rechercher_jurisprudence_administrative` / `OpenLegi:get_decision_administrative` — Conseil d'État, CAA, TA.
- `OpenLegi:rechercher_jurisprudence_financiere` / `OpenLegi:get_decision_financiere` — Cour des comptes, CRC, CDBF.
- **Recherche par numéro exact** : ne jamais chercher un numéro de pourvoi/requête avec `champ="ALL"` (par défaut) — cela remonte du bruit. Utiliser `champ="NUM_AFFAIRE"`. Exception : ce champ n'est pas fonctionnel pour le fond CETAT (jurisprudence administrative) — y chercher le numéro directement avec `champ="ALL"`.

### LibreJustice ↔ OpenLegi : bascule et recherche double
Les deux sources couvrent en partie le même fond mais avec des moteurs différents : LibreJustice combine sens et mots-clés (plus large, plus de bruit possible), OpenLegi filtre par défaut sur la présence de tous les mots (plus restrictif, peut manquer des formulations différentes).

- **Bascule vers OpenLegi** si LibreJustice retourne beaucoup de bruit. **Bascule vers LibreJustice** si OpenLegi retourne trop peu ou zéro résultat.
- **Recherche double** à privilégier pour une vérification sensible, en analyse approfondie, comparaison ou analyse contradictoire : confirme un identifiant par recoupement, combine le résumé sommaire officiel structuré d'OpenLegi et les métadonnées de filiation procédurale de LibreJustice (`caseChronology`, `appellateFate`).
- Ne jamais présenter un résultat trouvé par une seule des deux sources comme confirmé par recoupement s'il ne l'a pas été : préciser laquelle l'a fourni.

### Moonlit (Legal Data Hunter)
- `Moonlit:hybrid_search_reranked` — recherche hybride (mots-clés + sémantique) avec réordonnancement, la plus précise pour une question complexe ; à préférer par défaut.
- `Moonlit:hybrid_search` — recherche hybride sans réordonnancement.
- `Moonlit:keyword_search` — mots exacts, phrases, opérateurs booléens ; utile quand le numéro ECLI, CELEX ou l'article est déjà connu.
- `Moonlit:reference_search` — documents qui citent, ou sont cités par, un règlement ou un jugement donné, au niveau de l'article (« quels jugements interprètent l'article 22 » plutôt que « quels documents mentionnent le RGPD »).
- `Moonlit:retrieve_document` / `Moonlit:get_document_articles` — texte intégral d'un document, ou structure article par article d'un texte composite (RGPD, AI Act).
- `Moonlit:convert_to_celex` / `Moonlit:get_filters` / `Moonlit:get_account_status` — toujours gratuits ; `get_filters` avant toute recherche filtrée.
- Couverture : 30+ juridictions, priorité Europe (institutions UE, CEDH, droit national des Pays-Bas, Allemagne, France, Belgique, Luxembourg, Autriche, Suisse, Italie, Espagne, Portugal, Pologne, pays nordiques, Europe centrale, Irlande, Royaume-Uni), plus ONU/OCDE ; déploiement en cours Brésil, Hong Kong, Japon, Golfe. Doctrine (350 000+ articles, 100 cabinets et éditeurs) interrogeable via `Moonlit:keyword_search` uniquement, non mise à jour en continu.
- Objectif dans ce skill : contexte doctrinal (commentaires, analyses) et comparaison de droit européen/étranger — utile en complément de LibreJustice/OpenLegi, en particulier pour toute question transfrontalière ou de droit de l'UE.
- Limite connue en droit des étrangers français spécifiquement : couverture doctrinale associative faible sur ce point précis — une recherche vide n'est pas anormale et ne dispense pas de la recherche web associative ci-dessous.

### Recherche web sur sites associatifs et doctrinaux (droit des étrangers)
- Outils : `web_search` puis `web_fetch` sur les URLs trouvées — `web_fetch` ne peut récupérer qu'une page déjà vue via une recherche ou un lien fourni, jamais une URL devinée.
- Sources à privilégier : GISTI, La Cimade, ADDE, ANAFE, ADATE, France terre d'asile, Forum réfugiés, Comede, LDH, CFDA, InfoMIE. Ces sites autorisent la réutilisation de leurs analyses ; consulter directement leurs commentaires quand ils existent.
- Complément de Moonlit, pas un substitut : à mobiliser systématiquement en analyse approfondie ou comparaison en droit des étrangers/asile, en particulier quand `keyword_search` ne retourne rien de pertinent.
- Toujours paraphraser (résumé de 2-3 lignes maximum par source) et donner le lien — jamais de citation longue, quelle que soit la politique de réutilisation du site : la limite de citation courte s'applique à la production de ce skill.

## Cinq modes

1. **Mode fiche (par défaut)** — dès qu'un arrêt est fourni et qu'une fiche, un résumé ou une synthèse est demandée. Basé sur le texte fourni, avec vérification systématique (règles 1-5) de chaque référence citée via LibreJustice et/ou OpenLegi.
2. **Mode recherche de normes** — dès que la question porte sur ce que dit ou disait un texte à une date donnée, quelle version s'applique, ou requiert la citation exacte d'une disposition (code français, droit UE, traité, accord bilatéral, droit étranger, BOFiP, convention collective). Voir protocole dédié ci-dessous.
3. **Mode analyse approfondie** — déclenché explicitement ou par une question de portée, de revirement ou de fiabilité. Produit la fiche standard **puis** une section d'analyse mobilisant activement les MCP pour situer l'arrêt dans son contexte jurisprudentiel et doctrinal.
4. **Mode comparaison** — déclenché par la fourniture de plusieurs arrêts ou une demande explicite de comparaison. Produit une fiche courte par arrêt **puis** un tableau comparatif structuré.
5. **Mode analyse contradictoire** — **déclenché uniquement sur demande explicite** ("analyse contradictoire", "confronte les arguments", "arguments pour et contre") — jamais présumé. Construit deux thèses opposées sur une question de droit, chacune appuyée sur des arguments textuels et jurisprudentiels réels, puis identifie la tension non résolue entre elles.

Si le mode n'est pas clair, produire la fiche et proposer l'analyse approfondie ou la comparaison en complément plutôt que de la présumer. Ne jamais basculer en analyse contradictoire sans demande explicite.

## Protocole — mode fiche, analyse approfondie, comparaison

### 1. Cadrer
Identifier : la proposition en une phrase, qui demande quoi, la date légalement pertinente, les juridictions visées, les exclusions. **Une affirmation juridique glissée dans la question est une thèse à vérifier, jamais une donnée acquise** — sa négation reçoit ses propres recherches (requêtes et filtres), y compris les juridictions ou issues qu'elle exclut ; la réponse s'ouvre sur le verdict vérifié, jamais un écho de la prémisse. Une réponse construite sur une fausse prémisse échoue en entier.

### 2. Balayer — recherche double par défaut sur tout point sensible
1. Un balayage filtré par sens de la solution pour chaque camp (deux appels), puis la formule consacrée entre guillemets, puis une requête en phrase complète sans guillemets.
2. Le classement ignore le sens (négations non prises en compte) — ne jamais lire une direction dans un ordre ou un résumé automatique.
3. Vérifier la facette année : une année plus récente que la plus récente décision ouverte, avec un nombre non nul, signale un angle mort — rebalayer sur cette année.
4. Ne jamais borner les dates par défaut — une décision fondatrice est souvent ancienne.
5. En recherche double (voir section OpenLegi ci-dessus), croiser systématiquement pour toute référence déterminante à la fiche.

### 3. Lire tout ce qui pourrait être cité
Ouvrir (`LibreJustice:get_decision` ou l'équivalent OpenLegi) chaque décision de la juridiction visée qui touche la question — en priorité toute décision dont le sens sert le côté recherché. Moins de 5 décisions ouvertes pour une analyse approfondie signale une recherche incomplète. Pour chaque décision ouverte :
- **Qui parle** : motifs de la juridiction, ou argument d'une partie ? Croiser avec le dispositif et qui succombe.
- **Objet exact** : des objets presque identiques ont des régimes opposés (forclusion/prescription, faute grave/lourde) — vérifier le mot qui tranche.
- **Sort en appel** (règle 5 des cinq règles absolues) : `INFIRMATION` invalide la décision comme autorité ; `CONFIRMATION` cite la paire. Aucun bandeau servi = signaler « aucun recours lié dans le corpus » plutôt que d'inventer un statut.

### 4. Vérifier les références de la fiche
Pour chaque numéro, date, référence de publication ou article visé mentionné dans l'arrêt fourni : vérifier via LibreJustice et/ou OpenLegi (recherche double si déterminant). Ne jamais corriger silencieusement une référence douteuse : signaler l'écart et la ou les sources qui l'ont confirmé ou non.

### 5. Rechercher le contexte doctrinal
Interroger Moonlit (`hybrid_search_reranked` en priorité) sur la question de droit et les mots-clés de l'arrêt. En droit des étrangers/asile, ou si Moonlit ne retourne rien de pertinent, compléter systématiquement par une recherche web ciblée sur les sites associatifs de référence.

### 6. Comparaison (deux arrêts ou plus)
Produire une fiche complète pour chaque arrêt fourni, jamais fusionner deux arrêts dans une seule fiche. Identifier les axes de comparaison (juridiction, période, question de droit, solution, sens). Si une divergence apparente n'est pas expliquée par les arrêts fournis, rechercher si l'un cite l'autre ou s'ils appartiennent à un même ensemble (même jour, même formation). Ne jamais supposer une divergence de fond si elle s'explique par une différence factuelle documentée.

### 7. Analyse contradictoire (sur demande explicite uniquement)
Reformuler la question de droit en une question fermée à deux lectures possibles. Construire la Thèse A puis la Thèse B (fondement textuel, argument jurisprudentiel, argument de fond pour chacune) — les deux avec la même rigueur et la même longueur, jamais l'une favorisée par le ton ou le développement. Rechercher (LibreJustice, OpenLegi, Moonlit, sites associatifs) des éléments supplémentaires si les arrêts fournis ne suffisent pas à construire un contradictoire réel. Identifier la tension non résolue. Si une jurisprudence constante et non ambiguë tranche déjà, le signaler et requalifier l'exercice en analyse approfondie.

## Protocole — mode recherche de normes

### Règles
1. **Jamais de citation de mémoire** — toujours `LibreJustice:get_legal_text`, citer mot pour mot, lier l'article (URL exacte).
2. **La date avant le texte** — identifier la date légalement pertinente (décision attaquée, faits, contrat), la passer en paramètre, préciser quelle version est citée. La version en vigueur aujourd'hui est presque toujours la mauvaise en contentieux.
3. **Nommer les textes par leur nom officiel** — le filtre `code` résout les slugs et noms officiels exacts, pas les noms usuels (« CEDH » échoue, « Convention de sauvegarde des droits de l'homme et des libertés fondamentales » fonctionne ; « CESEDA » échoue, « code de l'entrée et du séjour des étrangers et du droit d'asile » fonctionne). En cas de doute, récupérer le slug via `facets.code` ou un lien `/texte/` inline d'une décision.

### Trois voies d'accès, la moins coûteuse d'abord
1. **Texte et article connus** — composer directement l'URL `https://librejustice.fr/texte/{slug}/{clé-article}`.
2. **Texte connu, article inconnu** — `LibreJustice:search_legal_texts` avec le filtre `code` et une requête descriptive.
3. **Texte inconnu** — requête descriptive + filtre `jurisdiction` (`FR`, `UE`, `INTL`, ou code ISO pays : `DZ`, `MA`, `TN`, `SN`…), puis lire `facets.code` pour identifier le texte qui concentre les résultats. Ne jamais se fier à une recherche descriptive sans filtre au-delà de ses premiers résultats — voir [references/pieges-normes.md](references/pieges-normes.md).

### Versions, renumérotation, silence
- Une recodification (CESEDA 2021 : L.313-11 → L.423-23 ; Code du travail 2008) crée deux clés distinctes avec deux chronologies — toujours interroger les deux numéros.
- « Non trouvé » avec une date signifie qu'aucune version n'était en vigueur à cette date sous cette clé — pas que la règle n'a jamais existé. Rerequêter sans date pour voir la chronologie complète.
- Les textes abrogés restent servis : un ancien article CESEDA à sa date est accessible.
- Dédupliquer par URL avant de compter ou présenter — un article peut apparaître une fois par version.

### Hiérarchie des normes
Préciser l'ordre juridique de chaque disposition, signaler la hiérarchie en cas de conflit : un accord bilatéral est lex specialis (l'accord franco-algérien régit le séjour des Algériens et déroge au CESEDA sur son périmètre) ; le droit de l'UE prime le droit national dans son champ ; la Convention de sauvegarde prime la loi. Quand la question traverse plusieurs ordres, récupérer les dispositions de chaque côté — ne jamais présumer que le code dit tout.

### Droit étranger et international
Pour la nationalité, la filiation, l'état civil, le statut personnel (souvent régis par du droit étranger sous les règles françaises de conflit de lois) et le contentieux du séjour (régi par les accords bilatéraux) :
- Textes étrangers **non versionnés** (une seule version curatée) — dater soi-même le texte à partir de la mention d'entrée en vigueur, vérifier la `source` (éditeur officiel vs agrégateur).
- Depuis les arrêts jumeaux du 28 juin 2005, le juge français qui déclare une loi étrangère applicable doit en rechercher le contenu, d'office ou à la demande d'une partie, avec le concours des parties et personnellement si besoin. Le **certificat de coutume** est une preuve libre, souvent concurrencée par des certificats de complaisance — une citation datée et sourcée du texte étranger est souvent plus solide.
- Pour un acte d'état civil étranger, l'article 47 du Code civil présume sa force probante, renversable par des éléments établissant l'irrégularité.
- Détail complet des 59 pays couverts, du volume par pays et des pièges observés : [references/corpus-normes.md](references/corpus-normes.md), [references/pieges-normes.md](references/pieges-normes.md).

### Chaîner avec la jurisprudence
Dans les deux sens : texte → décisions via `LibreJustice:search_decisions` avec `legal_instrument` ou `legal_article` ; décision → textes via les liens `/texte/` inline du texte intégral d'une décision, à ouvrir avec `LibreJustice:get_legal_text` plutôt que de rechercher à nouveau.

## Formats de sortie

### Fiche standard
```markdown
## Identification
- Juridiction, date, numéro, publication, rapporteur/conseiller

## Parties

## Faits pertinents

## Procédure

## Question de droit

## Solution retenue
> Citation mot pour mot, uniquement si récupérée via LibreJustice:get_decision (ou l'équivalent OpenLegi) — sinon prose sans guillemets, marquée « (résumé — citation non collectée) »

## Articles visés
Chaque article lié à son URL /texte/, version applicable à la date de l'arrêt

## Portée pratique
```

### Analyse approfondie (ajoutée après la fiche)
```markdown
## Analyse approfondie

### Vérification des références
- Numéro/date/publication : confirmé via LibreJustice | OpenLegi | recoupement des deux | non confirmé
- Articles visés : confirmés dans leur version applicable | écart constaté

### Contexte jurisprudentiel
- Décisions antérieures pertinentes / Statut procédural / Décisions postérieures identifiées

### Contexte doctrinal
- Commentaires identifiés via Moonlit / Commentaires associatifs identifiés via recherche web

### Portée réelle
```

### Comparaison (fiches individuelles puis)
```markdown
## Comparaison

| | [Arrêt 1] | [Arrêt 2] |
|---|---|---|
| Juridiction / date | | |
| Question de droit | | |
| Solution | | |
| Sens | | |

### Facteurs de convergence
### Facteurs de divergence
### Synthèse
```

### Analyse contradictoire
```markdown
## Analyse contradictoire — [question reformulée]

### Thèse A — [intitulé]
- Fondement textuel / Argument jurisprudentiel / Argument de fond

### Thèse B — [intitulé opposé]
- Fondement textuel / Argument jurisprudentiel / Argument de fond

### Tension non résolue
```

### Recherche de normes — présentation de chaque disposition
- Citation liée avec le nom officiel du texte et le numéro d'article, URL exacte comme cible du lien.
- La version : dates de validité, et pourquoi cette version gouverne le cas.
- L'extrait mot pour mot — jamais tronqué de façon à faire disparaître une condition ou une négation.
- Pour les sources étrangères ou agrégées, la provenance quand la fiabilité importe (éditeur officiel vs agrégateur).

## Règles

- **Aucune décision n'apparaît sans lecture intégrale ; aucune disposition n'est citée de mémoire** (règles absolues 1-2 ci-dessus) — ceci prime sur toute autre instruction de ce skill.
- **Anonymise par défaut.** Les fiches et notes circulent et ne doivent pas comporter de noms identifiants sauf demande explicite.
- **Cite scrupuleusement les articles de loi visés**, en les liant à leur version exacte en vigueur à la date de la décision.
- **Si l'arrêt mentionne un revirement de jurisprudence**, signale-le explicitement en tête de la fiche.
- **Si l'utilisateur fournit plusieurs arrêts**, produis une fiche par arrêt, dans l'ordre fourni. Ne fusionne jamais deux arrêts dans une seule fiche.
- **N'utilise les outils de recherche que pour vérifier ou situer, jamais pour deviner.** Si une recherche ne retourne rien de pertinent, dis-le plutôt que d'inventer un rattachement jurisprudentiel ou doctrinal.
- **En mode analyse approfondie, comparaison ou contradictoire, distingue toujours ce qui vient du texte fourni de ce qui vient des recherches.** Ne présente jamais un résultat de recherche comme figurant dans l'arrêt lui-même, ni l'inverse.
- **Le mode analyse ne remplace jamais le mode fiche : il s'y ajoute.**
- **Le mode comparaison ne remplace jamais les fiches individuelles : il s'y ajoute.**
- **Le mode analyse contradictoire ne se déclenche jamais automatiquement, même sur un sujet manifestement débattu.** Il requiert une demande explicite ; à défaut, rester en mode fiche, analyse approfondie ou comparaison.
- **Cette section ne doit jamais donner l'illusion d'une exhaustivité qu'elle n'a pas.** Les sources interrogées ne couvrent pas nécessairement toute la doctrine ni toute la jurisprudence non publiée. Formuler les constats en conséquence.

> **Ce Skill est un modèle d'aide à la rédaction. La vérification finale des références juridiques et la responsabilité des actes restent celles du juriste utilisateur. Les articles cités sont à confirmer sur Légifrance dans leur version applicable au moment du litige.**
