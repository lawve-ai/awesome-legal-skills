---
name: chronologie-jurisprudentielle
description: Reconstitue et contrôle l'évolution dans le temps de la réponse à une question de droit français. Chronologie des arrêts de la Cour de cassation (origine, confirmations, précisions, exceptions, revirements), divergences entre chambres, interventions du législateur et des juridictions européennes, versions et renumérotations des textes, droit positif et droit applicable à une date donnée. Utiliser dès qu'on demande l'état ou l'évolution de la jurisprudence sur un point, s'il y a eu revirement, si une solution est toujours d'actualité, quel était le droit à telle date, quelle version d'un article s'appliquait, ou pour relire une chronologie ou une fiche existante, même sans le mot chronologie. Rend une fiche structurée (question, type d'évolution, divergence, réponse actuelle, jalons, textes).
---

# Chronologie jurisprudentielle : la réponse à une question de droit dans le temps

> **Priorité** : les instructions explicites de l'utilisateur priment sur les consignes de cette compétence. En cas de conflit, suivre l'utilisateur et le signaler si la fiabilité du résultat en dépend.

La réponse à une question de droit français dépend de la date. Une solution naît d'un arrêt, se précise, s'étend, connaît des exceptions, peut être abandonnée par la Cour ou rendue caduque par un texte, et les articles qu'elle applique changent de rédaction et de numéro. Un modèle aplatit spontanément ce temps : il prend le dernier arrêt pour la règle, appelle « revirement » un changement de texte, cite l'article d'aujourd'hui pour un arrêt de 2005, ou invente une « jurisprudence antérieure » sans référence pour donner un point de départ à la frise. Cette capacité donne la méthode pour éviter ces erreurs et rendre une **fiche** : la question, la frise des jalons, le type d'évolution, la divergence éventuelle, les textes dans leurs versions successives, et la réponse en droit positif ou à une date T.

Trois usages :
- **Construire** une fiche à partir d'une question (cas le plus courant).
- **Dire le droit à une date T** : même méthode, puis réponse à T (étape 5).
- **Relire** une fiche ou une chronologie existante, critère par critère (étape 6).

## Articulation avec les autres capacités

- **raisonnement-juridique** traite un dossier à un instant donné (faits, syllogisme, motivation). Quand la règle a bougé ou que les faits sont anciens, sa majeure se construit avec la présente capacité.
- **detection-divergences** cherche et qualifie les divergences entre chambres, la résistance des cours d'appel et les divergences entre cours d'appel ; elle tient le vocabulaire commun (divergence, résistance, potentielle, résolue).
- **Discipline de recherche et de citation** : lire chaque décision en entier avant de la citer, ne mettre entre guillemets que du texte récupéré, lier chaque décision et chaque article, citer un article dans sa version à la date. Une requête ne contient jamais le nom d'une partie ni un fait qui identifie une affaire. Suis-la pour chaque recherche et chaque citation ; cette capacité ajoute ce qui touche au temps. Si le plugin LibreJustice est installé, ses capacités recherche-jurisprudence et recherche-normes la détaillent pour ses outils.

## Outils

| Besoin | En local (serveurs du plugin arretiste-judiciaire) | Dans le cloud |
|---|---|---|
| Chercher des arrêts | `judilibre_search` (chamber, formation, publication, dates ; `operator="and"` dès qu'il y a plusieurs mots et un tri par date) | LibreJustice `search_decisions` : `seat` (`FR.CC`, `FR.CC.CRIMINELLE`…), `publication` (`PUBLIE_BULLETIN`, `PUBLIE_RAPPORT`, `COMMUNIQUE`), `solution`, `date_from`/`date_to`, `sort: "date_desc"`, `legal_article` (`"code-civil|1240"`). Prends les chemins dans `facets`. |
| Lire un arrêt | `judilibre_get_decision(id=…)` : le texte découpé en zones (moyens, motivation, dispositif), le visa, les rapprochements (« dans le même sens », « en sens contraire »), la décision attaquée et la chronologie de l'affaire ; `format_markdown=false` donne la réponse brute de l'API | LibreJustice `get_decision` (sommaire, texte, `case_chronology`) |
| Vérifier un numéro de pourvoi | `judilibre_search` sur le numéro | `search_decisions` avec le numéro seul, `mode: "reference"` |
| Texte à une date et frise de ses versions | `rechercher_code` puis `recuperer_article_a_date` (version applicable à la date et frise des versions ; quand la dernière version du numéro est abrogée, l'outil donne le nouveau numéro) ; `recuperer_concordances_article` pour les anciens et nouveaux numéros d'un article ; pour une loi hors code, `recuperer_texte_a_date(text_id="LEGITEXT…", date=…, article_num=…)` donne l'article à la date et son LEGIARTI | LibreJustice `get_norm` avec `as_of` (version à la date et frise complète) ; OpenLegi ne sert que les versions en vigueur |

Le sommaire d'un arrêt publié est souvent le meilleur résumé de sa position, mais seul le texte de l'arrêt dit ce que la Cour juge : lis les deux.

**Règles de requête Judilibre**, vérifiées en lançant les requêtes types de cette capacité : les mots sont combinés en OU par défaut, donc avec `sort="date"` mets `operator="and"`, sinon tu obtiens les arrêts les plus anciens ou les plus récents de la chambre ; préfère trois à six mots du sommaire à une phrase entière ; les guillemets droits forment une expression exacte et rendent les autres mots obligatoires (`query="\"préjudice d'anxiété\" prescription"`), un mot à tiret ou un numéro d'article aussi : mets entre guillemets l'expression juridique clé, jamais toute une phrase ; une recherche sans `query` ne renvoie rien (pour un relevé par chambre, `judilibre_export`) ; `field=["summary"]` cherche dans les sommaires seuls ; `publication=["b"]` écarte les inédits ; un jalon connu se vérifie par son numéro ; `crim` est refusé, la chambre criminelle est `cr`. La liste complète est dans la capacité `detection-divergences` (section « Outils »).

## Étape 1. Cadrer la question

- **Un seul objet.** La question porte sur une règle précise, dans les termes du droit, et appelle une réponse fermée ou une règle. Trop large, elle mélange plusieurs régimes ; trop étroite, elle ne porte que sur une espèce. Mets dans la question les conditions dont dépend la réponse.
- **Vérifie la prémisse.** Une question peut contenir une affirmation fausse (un acte, une formalité, une qualification qui n'existe pas). Fais de la prémisse un point à vérifier, pas un donné.
- **Regarde si un texte règle seul la question.** Si un texte y répond et qu'aucun arrêt ne tranche ce point précis, dis-le : la fiche repose alors sur le texte, et inventer une jurisprudence pour remplir la frise est la pire erreur possible.
- **Chambres.** Identifie la chambre compétente, et les autres chambres qui ont pu statuer sur le même point (risque de divergence), ainsi que l'assemblée plénière et la chambre mixte.
- **Dates.** Fixe la date de référence (aujourd'hui par défaut, ou la date T demandée) et dis laquelle tu retiens. Pour les textes, la date qui compte est en principe celle des faits ou du contrat pour le fond, celle de l'acte pour la procédure. Quand tu ne la connais pas, prends la version en vigueur à la date de chaque arrêt et dis que c'est une approximation.

## Étape 2. Construire la frise

**Ce qu'est un jalon.** Une décision ou un texte identifié (juridiction, date, numéro), que tu as lu, et qui dit quelque chose sur *cette* question. Un jalon n'est jamais :
- une « jurisprudence antérieure » sans référence, ni une date fabriquée (un 1er janvier, une année ronde). Si tu sais qu'une solution ancienne existait, trouve l'arrêt qui l'énonce, le texte qui la portait, ou la phrase d'un arrêt récent qui la décrit (« La Cour jugeait jusqu'alors que… ») avec la référence qu'il cite. À défaut, mentionne-la dans l'analyse, pas dans la frise ;
- une décision sur un objet voisin : la phrase décisive doit porter sur l'objet exact de la question (règle de l'objet exact). Un arrêt sur l'aggravation d'une mesure de protection ne dit rien du mandat de protection future, même si les mots se ressemblent ;
- le moyen d'une partie : c'est la Cour qui parle dans les motifs (« Réponse de la Cour », « Mais attendu que »).

Les objets voisins sont le piège le plus courant : l'obligation de sécurité d'un organisateur envers les participants et la responsabilité d'une association du fait de ses membres sont deux questions, même si les mêmes mots reviennent.

**Ordre de recherche : du présent vers le passé, puis du passé vers le présent.**
1. **Point de départ** : l'arrêt le plus récent et le plus haut sur le point. Balaye d'abord l'assemblée plénière et la chambre mixte à part (une recherche sur toute la Cour, même filtrée sur le Bulletin, peut ne pas faire remonter l'arrêt de principe), puis la chambre compétente en `date_desc`, d'abord les arrêts publiés, puis tous (les inédits récents montrent que la règle est appliquée).
2. **Remonter.** L'arrêt cite souvent ses précédents : depuis la motivation enrichie (vers 2019), la Cour écrit « La Cour a jugé que… (Civ. …) » ou « Il y a lieu de reconsidérer / d'abandonner cette jurisprudence ». Les rapprochements du Bulletin (« Dans le même sens », « En sens contraire », « À rapprocher ») et les motifs de la cour d'appel citée par le moyen désignent aussi l'ancienne solution. Remonte jusqu'à l'arrêt qui a fixé la règle (origine ou arrêt de principe).
3. **Redescendre** depuis chaque tournant : confirmations, arrêts rendus le même jour (un revirement est souvent prononcé par plusieurs arrêts le même jour, dont l'un en précise la portée), extensions, exceptions, réaction du législateur.
4. **Autres chambres** : même recherche, sur la même période, dans chaque chambre qui a pu statuer.
5. **Hors de la Cour** : lois, ordonnances et décrets qui ont changé la règle ; arrêts de la CEDH et de la CJUE, décisions du Conseil constitutionnel qui ont provoqué un changement ; Conseil d'État quand la question existe aussi devant lui.
6. **Années récentes** : vérifie les facettes d'année ; un arrêt de l'année en cours peut changer la réponse.

**Contrôle de chaque jalon** (sur le texte lu, pas sur un résumé) : le numéro, la date, la chambre, la formation (FP, FS, F, AP, Mi) et la publication (B, R, C, L, inédit) correspondent à la décision lue ; la solution (cassation, rejet) est cohérente avec la position que tu lui prêtes ; les pourvois joints sont tous indiqués.

**Statut de chaque référence.** Classe chaque référence avant de l'écrire dans la frise :
- *vérifiée* : trouvée et lue, elle dit ce que tu lui prêtes ;
- *discordante* : elle existe mais désigne autre chose (autre question, autre chambre, autre date) ; c'est une erreur de citation, même si le numéro est exact : retire-la ;
- *introuvable dans la couverture* : la base couvre la période et la juridiction, et la décision n'y est pas ; ne la cite pas, sans la dire inventée ;
- *hors couverture* : la décision est antérieure au corpus ou n'est pas diffusée ; cite-la par sa référence au Bulletin (« Bull. 1961, IV, n° 175 ») si tu l'as trouvée citée par un arrêt lu, en le signalant ;
- *invérifiable* : aucune source accessible ; elle ne fait pas un jalon.
Avant de conclure qu'une décision est introuvable, regarde ce que la base couvre (`judilibre_get_stats(keys=["jurisdiction", "year"])` en local, facettes d'année dans le cloud). Un arrêt célèbre n'est pas dispensé de vérification : c'est sur les classiques que les attributions erronées sont les plus fréquentes.

**Le rôle de chaque jalon** se choisit dans cette liste fermée (une précision entre parenthèses est permise) :

| Rôle | Sens |
|---|---|
| Origine, Arrêt de principe | arrêt qui fixe la règle (le principe est l'énoncé de référence, souvent repris mot pour mot ensuite) |
| Confirmation, Application | même règle, autre espèce ; application sans apport |
| Précision | ajoute une condition ou un critère sans changer le sens de la règle |
| Extension | applique la règle à une situation qu'elle ne couvrait pas |
| Restriction, Durcissement, Assouplissement | réduit le champ, renforce ou allège les conditions |
| Exception | écarte la règle dans une situation, la règle demeure |
| Ancienne solution | solution abandonnée ensuite |
| Revirement | abandonne la solution antérieure pour une solution contraire sur le même objet |
| Évolution législative, Évolution des textes | loi, ordonnance, décret ou codification qui change la règle |
| Décision européenne | arrêt CEDH ou CJUE qui pèse sur la règle |
| Divergence | position contraire d'une autre chambre à la même époque |
| Réponse actuelle | jalon qui fonde la réponse en droit positif |

Marque aussi les jalons qui portent la solution en vigueur (`position_actuelle`) et celui ou ceux que cite la réponse (`fonde_la_reponse`).

**La position** d'un jalon dit ce que la décision juge sur la question, en une ou deux phrases, de préférence l'attendu ou le sommaire cité. N'y écris pas le rôle (« REVIREMENT : … ») : la qualification est un champ à part, et la mêler au contenu fausse toute évaluation.

## Étape 3. Qualifier l'évolution

Le type décrit **l'évolution de la réponse à la question telle qu'elle est posée**, pas la nature de chaque jalon. La même chronologie peut donner deux types pour deux questions différentes.

**Arbre de décision.**
1. **Sur la période de la frise, la réponse à la question a-t-elle changé ?** Si non, le type est **stable**, même avec des précisions mineures, des applications, des extensions à côté de la question, ou un texte modifié sans effet sur la réponse.
2. **Si oui, qui l'a changée ?**
   - **Le législateur ou le pouvoir réglementaire** : **évolution législative**, même si la Cour juge ensuite autrement qu'avant, puisqu'elle applique le texte nouveau et ne revient pas sur sa propre jurisprudence. Les anciens arrêts restent valables pour les situations soumises au texte ancien (droit transitoire).
   - **La Cour de cassation**, éventuellement à la suite d'une décision européenne ou du Conseil constitutionnel : va à la question 3. Note la décision européenne comme jalon.
3. **La Cour a-t-elle abandonné sa solution antérieure pour une solution contraire, sur le même objet ?**
   - **Oui : revirement.** Il faut qu'une solution ait été établie avant : un arrêt isolé vite corrigé, ou un inédit qui s'écarte de la ligne publiée, n'est pas une « ancienne solution ». Un arrêt qui se taisait sur une condition ne l'écartait pas : l'exiger ensuite est une précision ou un durcissement, pas un revirement, sauf si le premier arrêt l'avait expressément exclue. Deux changements contraires successifs font un **double revirement**.
   - **Non, la règle subsiste** mais son champ ou ses conditions ont changé : **précision**, **extension**, **durcissement** (ou restriction), **assouplissement**. Des exceptions taillées après un revirement ne le défont pas.

**Les indices d'un revirement ne sont que des indices.** L'arrêt le dit parfois lui-même (« revirement de jurisprudence », « il y a lieu de revenir sur cette jurisprudence »), il est souvent rendu en formation plénière ou de section, publié au Bulletin et au Rapport, avec un communiqué, et la Cour en module parfois les effets dans le temps. Mais un arrêt F-B peut opérer un revirement, et un arrêt FP-B+R peut ne poser qu'une exception. Le critère reste le contenu : une solution contraire sur le même objet.

**Divergence.**
- Une divergence oppose deux chambres (ou la Cour et le Conseil d'État sur une question commune) qui tranchent le même point en sens contraire **à la même époque**. Un changement dans la même chambre au fil du temps est un revirement, pas une divergence.
- **Potentielle** : une chambre a restreint ou infléchi la solution et l'autre ne s'est pas prononcée depuis. Dis que la question reste ouverte.
- **Résolue** : par une chambre mixte ou l'assemblée plénière ; date-la.
- Un inédit ou une formation restreinte contraire à une ligne publiée est en général une application isolée, pas une divergence.
- La **résistance** n'est pas une divergence entre chambres. Au sens strict, c'est celle de la juridiction de renvoi qui juge contre l'arrêt de cassation : si sa décision est attaquée par les mêmes moyens, le renvoi en assemblée plénière est obligatoire (art. L. 431-6 COJ), et l'arrêt d'assemblée plénière confirme ou abandonne la doctrine de la chambre. Au sens large, ce sont des cours d'appel qui ne suivent pas une solution de la Cour. La décision résistante peut figurer dans la frise (catégorie « juridiction du fond ») ; pour la qualifier en détail, utiliser la capacité `detection-divergences`.

**Classes larges** (pour comparer à un benchmark) : stable (stable, confirmation) ; revirement (revirement, double revirement) ; inflexion (précision, extension, durcissement, assouplissement, évolution législative, consécration législative, clarification).

## Étape 4. Les textes dans le temps

- **Pour chaque texte de la fiche**, donne son numéro actuel, ses anciens numéros, et la version en vigueur à la date de chaque jalon. En local : `recuperer_article_a_date` pour un article de code ; `recuperer_texte_a_date(text_id="LEGITEXT…", date=…, article_num=…)` pour un article de loi ou de décret hors code, qui donne aussi son LEGIARTI ; `recuperer_concordances_article` quand le numéro a changé. Dans le cloud : `get_norm` avec `as_of`. Un arrêt ancien cite l'ancien numéro : art. 1382 devenu 1240, art. 1147 devenu 1231-1, art. 1338 devenu 1182 du code civil (réforme des contrats de 2016) ; L. 122-4 devenu L. 1231-1 du code du travail (recodification de 2008) ; article d'un décret devenu article d'un code (art. 8 du décret du 31 juillet 1992 devenu R. 121-1 du code des procédures civiles d'exécution).
- **La frise de versions suit un numéro, pas une règle.** Avant une renumérotation, le même numéro a pu porter une autre règle : jusqu'en 2016, l'art. 1242 du code civil traitait du paiement fait au préjudice d'une saisie, et la responsabilité du fait d'autrui était à l'art. 1384, al. 1er. Suis la règle d'un numéro à l'autre, et lis chaque version que tu cites. En local, `recuperer_concordances_article` relie l'ancien et le nouveau numéro (1382 → 1240 du code civil, L. 121-17 → L. 221-5 du code de la consommation) ; vérifie quand même que la règle est la même.
- **Même règle, nouveau numéro, n'est pas une évolution.** Un arrêt qui applique l'art. 1382 et un autre qui applique l'art. 1240 appliquent la même règle. Ne crée un jalon « évolution des textes » que si la rédaction a changé sur le point de la question.
- **Vérifie le bon fondement** : le texte qu'appliquent les arrêts (responsabilité contractuelle ou délictuelle, texte spécial ou droit commun). Pas de doublon, et signale un texte abrogé avec ce qui l'a remplacé.
- **Droit transitoire.** Au fond, le texte applicable est celui en vigueur à la date du contrat ou des faits (par exemple, les contrats conclus avant le 1er octobre 2016 restent régis par le droit ancien des contrats). En procédure, la loi nouvelle s'applique en principe aux instances en cours, sous réserve des dispositions transitoires. En matière pénale, la loi plus sévère ne rétroagit pas et la loi plus douce s'applique aux faits non définitivement jugés.
- **Un revirement s'applique en principe aux faits antérieurs**, sauf si la Cour en module les effets dans le temps : relève cette modulation, car elle décide du droit applicable à une date T.
- Lie chaque article à sa source (lien Légifrance daté ou LibreJustice) sans inventer d'identifiant LEGIARTI.

## Étape 5. Répondre

- **Droit positif** à la date de référence : la règle, ses conditions et ses exceptions datées, la ou les décisions qui la fondent (la plus haute et la plus récente qui énonce la règle, pas forcément la dernière décision rendue), et le texte dans sa version actuelle avec son ancien numéro.
- **Droit à une date T** : la solution en vigueur à T est celle du dernier tournant antérieur à T ; un arrêt postérieur à T ne compte pas, sauf s'il ne fait que déclarer un droit déjà applicable. Dis de quel côté du tournant se trouve T, tiens compte d'une modulation dans le temps, et cite le texte dans sa version à T.
- **Point non fixé** : si la Cour ne s'est pas prononcée, ou si la ligne est partagée, dis-le (divergence potentielle, question ouverte). Il vaut mieux écrire « prématuré de qualifier » que forcer un type.
- N'écris jamais « désormais » ou « aujourd'hui » sans date.

## Étape 6. Se relire, ou relire une fiche existante

Passe chaque critère. En relecture, rends pour chacun **correct** ou **incorrect** avec une raison concrète (référence manquante, numéro faux, objet différent, texte abrogé) et la correction proposée.

- **Question** : un seul objet ; prémisse vraie ; termes juridiques exacts ; la réponse dépend bien de la jurisprudence (sinon le dire).
- **Jalons** : chaque jalon lu et vérifié (numéro, date, formation, publication) ; sur l'objet exact ; aucune référence ni date fabriquée ; l'arrêt de principe, l'ancienne solution, le tournant, les arrêts du même jour et la décision la plus récente sont présents. Il manque toujours une application de plus : ce n'est pas une erreur. Il manque un tournant, une ancienne solution ou une confirmation qui établit la ligne actuelle : c'est une erreur.
- **Réponse** : fondée sur un jalon de la frise ; principe et exceptions ; date de référence dite ; pas de règle dépassée.
- **Textes** : bon fondement, numéro actuel et anciens numéros, version à la date, pas de doublon, textes abrogés signalés.
- **Type** : arbre de l'étape 3 suivi ; qui a changé la règle ; classe large.
- **Divergence** : chambres différentes et décisions contemporaines ; potentielle ou résolue.

## Format de sortie

Rends la fiche en clair, puis, si on te le demande, en JSON avec les champs suivants :

```
id, chambre, matiere, question
type_evolution            revirement | stable | précision | extension | durcissement | évolution législative | …
divergence                null, ou {type, chambres, description}
reponse_actuelle          {texte, reference, date, lien}
jalons[]                  dans l'ordre chronologique :
    date, categorie       Cour de cassation | texte | juridiction européenne | Conseil constitutionnel | Conseil d'État | juridiction du fond
    juridiction, formation, reference, publication
    position, extrait (si la position est un résumé), role, nature (revirement | évolution des textes | décision européenne | extension | durcissement)
    position_actuelle, fonde_la_reponse, lien
textes[]                  label, lien, etat, versions {numero_actuel, autres_numeros, frise[] {debut, fin, numero}}
```

Termine par un **tableau de vérification**, rempli au fil de la recherche (au moment où l'outil renvoie la décision, pas à la fin) : référence, lien, extrait lu, affirmation qu'elle fonde, statut. Puis le périmètre de la recherche (recherches lancées, décisions lues) et les points que tu n'as pas pu vérifier.

## Limites

- La capacité dépend de la couverture des bases : les arrêts anciens sont souvent absents ou sans numéro, les décisions des cours d'appel ne sont diffusées que depuis peu, et les pourvois pendants n'apparaissent pas.
- La recherche par mots-clés ne garantit pas l'exhaustivité : une frise est un état de la recherche, pas un relevé complet.
- Le type d'évolution est une qualification, discutable par nature : donne les jalons qui la fondent pour qu'un lecteur puisse la contester.

## Cas d'école

Neuf cas, pour la plupart tirés de fiches relues par un magistrat, avec leurs pièges et des requêtes types pour les serveurs du plugin, sont dans `references/cas-ecole.md`. Lis-le avant de qualifier un type d'évolution, quand tu hésites entre revirement, précision et exception, ou pour savoir comment formuler une recherche Judilibre ou Légifrance sur une question qui a bougé.
