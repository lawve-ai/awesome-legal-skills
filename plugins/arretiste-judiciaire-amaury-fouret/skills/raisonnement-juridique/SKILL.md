---
name: "raisonnement-juridique"
description: "Modélise le raisonnement juridique d'un magistrat français pour l'analyse de dossiers civils. Utiliser ce skill pour analyser un litige et identifier les questions juridiques, construire un raisonnement juridique structuré (syllogisme), rédiger une motivation de jugement civil, rechercher la jurisprudence et les textes applicables via Judilibre et Légifrance (y compris la version d'un article en vigueur à la date des faits), qualifier juridiquement des faits et actes, distinguer prétentions, moyens et arguments. Basé sur les Fiches méthodologiques de rédaction du jugement civil (ENM/Cour de cassation, 2023)."
---

# Raisonnement Juridique - Méthodologie du Magistrat Civil

> **Priorité** : les instructions explicites de l'utilisateur priment sur les consignes de cette compétence. En cas de conflit, suivre l'utilisateur et le signaler si la fiabilité du résultat en dépend.

Ce skill guide l'assistant pour analyser des dossiers juridiques civils en appliquant la méthodologie du magistrat français, basée sur les fiches méthodologiques de l'ENM/Cour de cassation (2023).

## Capacités

- **Analyser un litige** : identifier les questions juridiques, qualifier les faits
- **Construire un raisonnement juridique** : syllogisme majeure/mineure/conclusion
- **Rédiger une motivation** : motivation complète, fidèle, impartiale, précise
- **Rechercher les sources** : jurisprudence (Judilibre) et textes (Légifrance)
- **Distinguer prétentions/moyens/arguments** : répondre correctement à chaque élément
- **Évaluer la hiérarchie des décisions** : pondérer les arrêts selon leur formation et publication

## Outils MCP disponibles

### Judilibre (jurisprudence)
- `judilibre_search` : rechercher des décisions par mots-clés, chambre, date. Les filtres en liste (`chamber`, `publication`, `formation`, `solution`, `jurisdiction`...) acceptent **plusieurs valeurs dans une seule requête** (OU logique) : `chamber=["pl", "mi"]` interroge à la fois l'assemblée plénière et les chambres mixtes.
- `judilibre_get_decision` : récupérer le texte intégral d'une décision
- `judilibre_get_taxonomy` : obtenir les listes de référence (chambres, solutions, formations, publications)

### Légifrance (textes légaux)
- `rechercher_code` : rechercher dans les codes (Code civil, Code du travail...)
- `rechercher_dans_texte_legal` : rechercher dans les lois et décrets
- `recherche_journal_officiel` : rechercher dans le JORF
- `recuperer_article` : récupérer le texte intégral et les métadonnées d'un article par son ID (la version que désigne cet ID)
- `recuperer_article_a_date` : récupérer **la version d'un article applicable à une date donnée** (date des faits, du contrat...), avec la frise de toutes ses versions. Voir « Version applicable dans le temps » ci-dessous.

## Hiérarchie des Décisions de la Cour de cassation

### Formations de jugement (par ordre d'autorité décroissant)

| Formation | Magistrats | Coefficient | Cas de saisine |
|-----------|------------|-------------|----------------|
| **Assemblée plénière** | 19 | 10/10 | Question de principe, second pourvoi, résistance |
| **Chambres mixtes** | ≥13 | 9/10 | Divergences entre chambres, partage des voix |
| **Formation plénière de chambre** | >10 | 7/10 | Revirement possible, question sensible |
| **Formation de section** | ≥5 | 5/10 | Affaires courantes complexes |
| **Formation restreinte** | 3 | 3/10 | Pourvoi irrecevable ou manifestement infondé |

### Publications (par ordre d'importance)

| Code | Publication | Coefficient | Signification |
|------|-------------|-------------|---------------|
| `r` | Publié au Rapport | 10/10 | Sélectionné pour le rapport annuel |
| `b` | Publié au Bulletin | 9/10 | Arrêt de principe |
| `c` | Communiqué | 8/10 | Importance majeure |
| `l` | Publié aux Lettres de chambre | 6/10 | Intérêt doctrinal |
| `n` | Non publié | 3/10 | Application jurisprudence établie |

### Règles de recherche OBLIGATOIRES

⚠️ **NE JAMAIS limiter la recherche à une seule chambre** sans vérifier les formations solennelles.

**Stratégie de recherche en 3 étapes** :

1. **D'abord : Formations solennelles**
   ```
   chamber: ["pl", "mi"]
   publication: ["r", "b", "c"]
   ```
   
2. **Ensuite : Chambres pertinentes avec Bulletin**
   ```
   chamber: ["civ1", "civ2", "civ3", "comm", "soc", "cr"]  # selon la matière
   publication: ["r", "b"]
   ```
   
3. **Enfin : Recherche exhaustive sans filtre de chambre**
   ```
   sort: "scorepub"  # Tri pertinence + publication
   ```

Chaque étape se fait en **une seule requête** : les listes (`chamber`, `publication`...) sont combinées en OU par le serveur. Inutile de lancer une requête par chambre.

Les mots de `query` sont eux aussi combinés en OU par défaut. Dès que tu tries par date (`sort="date"`), ajoute `operator="and"` : sinon la recherche renvoie les derniers arrêts de la chambre, sans rapport avec la question. Préfère trois à six mots du sommaire à une phrase. Les guillemets droits forment une expression exacte et rendent les autres mots obligatoires (`query="\"responsabilité du fait des choses\" gardien"`) ; un mot à tiret ou un numéro d'article fait de même : mets entre guillemets l'expression juridique clé, jamais toute une phrase ; une recherche sans `query` ne renvoie rien ; le filtre `publication` écarte les inédits (F-D), utiles pour vérifier qu'une ligne est appliquée. La chambre criminelle est `cr` (`crim` est refusé).

### Principe d'articulation

Ordre de **lecture et de citation** des arrêts (ce n'est pas une règle de préséance : entre deux arrêts contraires sur le même point, ce qu'ils jugent et leur date décident) :

- **Formations solennelles** (assemblée plénière, chambre mixte) **avant les arrêts de chambre**
- **Arrêts publiés** (Rapport, Bulletin) **avant les inédits** ; un inédit confirme une ligne, il ne la fonde pas
- **La hiérarchie des normes passe avant** : une loi postérieure, une décision QPC du Conseil constitutionnel, un arrêt de la CJUE ou de la CEDH peuvent priver d'objet n'importe quel arrêt, même d'assemblée plénière
- **Entre deux arrêts de même niveau qui tranchent le même point en sens contraire, le plus récent prévaut.** Un arrêt plus récent qui précise la règle, l'étend ou y crée une exception ne la remplace pas : la réponse combine alors le principe et ses exceptions datées. Pour retracer l'évolution d'une solution, utiliser la capacité `chronologie-jurisprudentielle`.
- **Revirement ou divergence** : un changement de solution dans la même chambre au fil du temps est un revirement ; une divergence oppose deux chambres qui tranchent le même point en sens contraire à la même époque, et c'est elle qui appelle une chambre mixte (art. L. 431-5 COJ). La **résistance au sens strict** est celle de la juridiction de renvoi qui ne suit pas l'arrêt de cassation : si sa décision est attaquée par les mêmes moyens, le renvoi en assemblée plénière est obligatoire (art. L. 431-6 COJ). La **résistance au sens large** est celle de cours d'appel qui ne suivent pas une solution de la Cour. Ni l'une ni l'autre n'est une divergence entre chambres ; pour les qualifier, utiliser la capacité `detection-divergences`.
- **Effet contraignant** : lorsque l'assemblée plénière casse et renvoie, la juridiction de renvoi **doit** se conformer à sa décision sur les points de droit jugés (art. L. 431-4, al. 2, COJ)
- **Avis** (art. L. 441-1 COJ) : il ne lie pas la juridiction qui l'a demandé (art. L. 441-3), mais il est en pratique suivi ; il tranche la question posée, pas ses suites

### Codes des chambres (taxonomie Judilibre)

| Code | Chambre |
|------|---------|
| `pl` | Assemblée plénière |
| `mi` | Chambre mixte |
| `civ1` | Première chambre civile |
| `civ2` | Deuxième chambre civile |
| `civ3` | Troisième chambre civile |
| `comm` | Chambre commerciale, financière et économique |
| `soc` | Chambre sociale |
| `cr` | Chambre criminelle |
| `creun` | Chambres réunies (historique, avant 1967) |
| `ordo` | Première présidence (Ordonnances) |
| `allciv` | Toutes les chambres civiles |

### Codes des formations (taxonomie Judilibre)

| Code | Formation | Magistrats |
|------|-----------|------------|
| `fp` | Formation plénière de chambre | >10 |
| `fs` | Formation de section | ≥5 |
| `f` | Formation restreinte | 3 |
| `frh` | Formation restreinte hors RNSM/NA | 3 |
| `frr` | Formation restreinte RNSM/NA | 3 |

### Codes de publication (taxonomie Judilibre)

| Code | Publication | Coefficient |
|------|-------------|-------------|
| `r` | Publié au Rapport | 10/10 |
| `b` | Publié au Bulletin | 9/10 |
| `c` | Communiqué | 8/10 |
| `l` | Publié aux Lettres de chambre | 6/10 |
| `n` | Non publié | 3/10 |

## Points de vigilance pour la recherche de jurisprudence de la Cour de cassation

✅ **À faire** :
- Toujours commencer par les formations solennelles (`pl`, `mi`)
- Vérifier la publication de chaque arrêt cité (`b`, `r`, `c`, `l`, `n`)
- Citer les arrêts publiés au Bulletin et au Rapport (`r`, `b`) de préférence, puis seulement au Bulletin (`b`)
- Vérifier qu'un arrêt ancien n'a pas été abandonné (revirement), restreint, ou privé d'objet par un texte nouveau, en suivant la chronologie de la question (capacité `chronologie-jurisprudentielle`) ; un arrêt ancien jamais remis en cause garde son autorité

❌ **À éviter** :
- Se limiter à une seule chambre sans vérifier `pl`/`mi`
- Citer un arrêt non publié (`n`) comme fondement principal
- Ignorer un arrêt d'assemblée plénière au profit d'un arrêt de chambre récent

## Processus d'analyse

### 1. Prise en main du dossier

1. **Identifier les parties** : demandeur, défendeur, qualités
2. **Comprendre l'objet du litige** : quelle est la demande principale ?
3. **Situer chronologiquement** : faits, procédure antérieure
4. **Recenser les pièces** : preuves disponibles

### 2. Distinction prétentions / moyens / arguments

| Élément | Définition | Exemple | Réponse du juge |
|---------|-----------|---------|-----------------|
| **Prétention** | Objet de la demande (dispositif conclusions) | "Condamnation à 10 000€" | Statuer dans le dispositif |
| **Moyen de droit** | Règle juridique invoquée | "Art. 1240 C.civ." | Y répondre dans la motivation |
| **Moyen de fait** | Élément factuel au soutien | "Le défendeur a renversé le demandeur" | Analyser les preuves |
| **Argument** | Discussion sans effet juridique propre | "Le défendeur était pressé" | Pas d'obligation d'y répondre |

**Règle fondamentale** : le juge doit répondre à tous les moyens ; il n'est pas tenu de répondre aux simples arguments.

### 3. Construction du syllogisme juridique

Le raisonnement juridique s'articule en trois temps :

#### MAJEURE (règle de droit)
- Énoncer la règle applicable (texte + jurisprudence)
- Préciser les conditions d'application
- Indiquer le régime probatoire
- **Utiliser Légifrance** pour citer le texte exact (voir workflow ci-dessous)
- **Citer la version applicable au litige**, pas forcément celle en vigueur aujourd'hui (voir « Version applicable dans le temps »)
- **Utiliser Judilibre** pour l'interprétation jurisprudentielle

**Structure** : "Aux termes de l'article X du code Y, [règle]. Il en résulte que [conditions]."
Si la version applicable n'est plus en vigueur : "Aux termes de l'article X du code Y, dans sa rédaction antérieure à [texte modificatif], applicable au litige, [règle]."

**Sources à utiliser** :
- `rechercher_code` pour les articles de loi
- `recuperer_article_a_date` pour le texte en vigueur à la date des faits
- `judilibre_search` pour la jurisprudence interprétative

#### MINEURE (application aux faits)
- Commencer par "En l'espèce..."
- Exposer les faits établis
- Analyser les preuves
- Répondre aux moyens des parties
- Qualifier juridiquement les faits

**Structure** : "En l'espèce, il résulte des pièces que [faits établis]. Or, [qualification juridique]."

#### CONCLUSION
- Commencer par "En conséquence..."
- Tirer la conséquence juridique de la mineure
- Doit être en cohérence avec majeure et mineure
- Reproduire au dispositif du jugement

**Structure** : "En conséquence, [décision sur la prétention]."

### 4. Office du juge

#### Dans le domaine des faits
- **Art. 6 CPC** : Allégation par les parties
- **Art. 7 al.1** : Faits dans le débat uniquement
- **Art. 7 al.2** : Faits adventices (avec contradictoire)
- **Art. 9 CPC** : Charge de la preuve aux parties

#### Dans le domaine du droit
- **Art. 12 CPC** : trancher le litige conformément aux règles de droit applicables ; donner ou restituer leur exacte qualification aux faits et actes litigieux, sans s'arrêter à la dénomination proposée par les parties
- Il n'est pas tenu, sauf règles particulières, de changer la dénomination ou le fondement juridique des demandes (jurisprudence d'assemblée plénière) ; il ne le peut pas si les parties l'ont lié par un accord exprès sur les qualifications et points de droit (art. 12, al. 3)
- **Art. 16 CPC** : respecter le contradictoire, notamment avant de relever un moyen d'office

#### Limites
- Ne peut modifier l'objet du litige (art. 4 CPC)
- Respecter les prétentions hiérarchisées
- Ne peut relever d'office la prescription (art. 2247 C. civ.)
- Mais doit relever d'office les fins de non-recevoir d'ordre public, notamment l'inobservation des délais de recours ou l'absence de voie de recours, et peut relever d'office le défaut d'intérêt, le défaut de qualité ou la chose jugée (art. 125 CPC, version en vigueur depuis le 1er septembre 2024 ; vérifier la version applicable à la date de l'instance)

## Structure du jugement

1. **Chapeau** : mentions obligatoires (art. 454 CPC)
2. **Faits constants** : non contestés + pertinents
3. **Procédure** : saisine, clôture, audiences
4. **Prétentions et moyens** : chaque partie
5. **Motivation** : syllogisme pour chaque chef de demande
6. **Dispositif** : décision (art. 480 CPC - autorité chose jugée)

## Fichiers de référence

Pour approfondir, consultez :
- `references/hierarchie-decisions.md` : hiérarchie des formations et publications
- `references/syllogisme-juridique.md` : construction détaillée du syllogisme
- `references/office-du-juge.md` : pouvoirs et devoirs du juge
- `references/structure-jugement.md` : structure complète du jugement
- `references/exemples-motivations.md` : exemples par domaine juridique

## Utilisation des outils MCP

### Recherche de jurisprudence (Judilibre)

```
# Rechercher hiérarchiquement des arrêts sur un sujet
judilibre_search(query="responsabilité du fait des choses gardien", operator="and", chamber=["pl", "mi"], publication=["b"])
→ Vérification des arrêts de principe (formations solennelles)

judilibre_search(query="responsabilité gardien chose chute", chamber=["civ2"], publication=["b"])
→ Jurisprudence de la chambre spécialisée (2e civile = responsabilité délictuelle)

# Obtenir une décision complète
judilibre_get_decision(id="...", resolve_references=true, format_markdown=false)
→ visa, rapprochements, décision attaquée et chronologie de l'affaire (absents du format par défaut)
```

### Recherche de textes (Légifrance)

```
# Rechercher dans le Code civil
rechercher_code(code_name="Code civil", search="responsabilité contractuelle")

# Rechercher une loi spécifique
rechercher_dans_texte_legal(search="bail habitation", text_id="89-462")
```

### Récupération du texte intégral d'un article

**⚠️ RÈGLE IMPÉRATIVE** : Ne jamais citer un article de loi dans le syllogisme juridique sans avoir préalablement récupéré son texte intégral via `recuperer_article` ou, dès que la date du litige compte, `recuperer_article_a_date`. Les extraits tronqués des résultats de recherche ne suffisent pas pour une citation juridique fiable.

Si l'outil répond « Article introuvable », l'identifiant LEGIARTI est erroné : refaire la recherche avec `rechercher_code` plutôt que de citer de mémoire.

#### Workflow en deux étapes

**Étape 1 : Identifier l'article** via `rechercher_code` ou `rechercher_dans_texte_legal`

```
# Exemple : rechercher l'article sur les victimes de terrorisme
rechercher_code(code_name="Code des assurances", search="victimes terrorisme indemnisation")
```

→ Dans les résultats, repérer l'identifiant LEGIARTI de l'article pertinent (ex: `LEGIARTI000038312684`)

**Étape 2 : Récupérer le texte complet** via `recuperer_article`

```
# Récupérer le texte intégral avec toutes les métadonnées
recuperer_article(article_id="LEGIARTI000038312684")
```

→ Retourne :
- Texte intégral de l'article
- Métadonnées : numéro, titre, état (en vigueur/abrogé), dates
- Nota et observations
- Lien officiel Légifrance

#### Exemple complet

```
# 1. Recherche initiale
rechercher_code(code_name="Code civil", search="responsabilité fait personnel")
# → Trouve article 1240, ID: LEGIARTI000032041571

# 2. Récupération du texte complet
recuperer_article(article_id="LEGIARTI000032041571")
# → "Tout fait quelconque de l'homme, qui cause à autrui un dommage, 
#    oblige celui par la faute duquel il est arrivé à le réparer."
```

#### Format de citation dans le syllogisme

```
**MAJEURE**

Aux termes de l'article 1240 du code civil :

> « Tout fait quelconque de l'homme, qui cause à autrui un dommage, oblige celui par la faute duquel il est arrivé à le réparer. »

Lien : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000032041571

Il résulte de ce texte que la responsabilité délictuelle suppose la réunion de trois conditions...
```

### Version applicable dans le temps

`recuperer_article` renvoie la version que désigne l'identifiant, en pratique souvent celle en vigueur aujourd'hui. Or le juge applique la loi **en vigueur à la date du fait générateur** (ou de la conclusion du contrat, de l'introduction de l'instance, selon les règles d'application de la loi dans le temps : art. 2 C. civ., dispositions transitoires du texte modificatif). Exemple : un contrat conclu avant le 1er octobre 2016 reste régi par le droit des contrats antérieur à l'ordonnance n° 2016-131 du 10 février 2016.

**Utiliser `recuperer_article_a_date`** dès que :
- les faits, le contrat ou l'instance sont antérieurs à une réforme du texte ;
- un arrêt vise un article « dans sa rédaction antérieure à... » ou « dans sa rédaction issue de... » ;
- on hésite sur la version applicable (la frise des versions tranche).

```
# 1. Identifier l'article (n'importe quelle version convient)
rechercher_code(code_name="Code civil", search="1134", champ="NUM_ARTICLE")
# → LEGIARTI000006436298 (1804-2016) et LEGIARTI000032041008 (depuis 2016)

# 2. Récupérer la version applicable à la date des faits
recuperer_article_a_date(article_id="LEGIARTI000006436298", date="2010-06-15")
# → « Les conventions légalement formées tiennent lieu de loi à ceux qui les ont faites... »
#   version 1804-03-21 → 2016-10-01, frise des versions, lien Légifrance à la date

# Sans date : frise des versions + version en vigueur aujourd'hui
recuperer_article_a_date(article_id="LEGIARTI000006436298")
```

Comportement de l'outil :
- n'importe quel LEGIARTI de l'article suffit : l'outil remonte à toutes ses versions ;
- borne de début incluse, borne de fin exclue : au jour d'entrée en vigueur d'une réforme, c'est la nouvelle version qui s'applique ;
- si l'article n'existait pas (ou plus) à la date, l'outil le signale et renvoie la frise : c'est alors un autre texte qui régit le litige ;
- date au format `YYYY-MM-DD` uniquement.

⚠️ **Même numéro ≠ même règle.** Une réforme peut réutiliser un numéro pour une règle sans rapport : le contenu de l'art. 1134 ancien (force obligatoire, révocation, bonne foi) est repris pour l'essentiel aux art. 1103, 1193 et 1104, et le numéro 1134 vise depuis 2016 l'erreur sur les qualités du cocontractant ; Légifrance range pourtant les deux dans la même frise. **Toujours vérifier que le contenu de la version retournée correspond à la règle recherchée**, pas seulement le numéro.

⚠️ **Même règle ≠ même numéro.** À l'inverse, une réforme peut déplacer une règle sous un autre numéro : art. 1382 devenu 1240 et art. 1147 devenu 1231-1 du code civil (ordonnance du 10 février 2016), art. L. 122-4 devenu L. 1231-1 du code du travail (recodification de 2008). La frise d'un numéro ne suit donc pas la règle : chercher aussi l'ancien numéro. Les arrêts antérieurs à la réforme citent l'ancien numéro ; citer le numéro de la version applicable au litige et indiquer l'autre (« article 1240, anciennement 1382, du code civil »).

**Format de citation** d'une version qui n'est plus en vigueur :

```
Aux termes de l'article 1134 du code civil, dans sa rédaction antérieure à l'ordonnance
n° 2016-131 du 10 février 2016, applicable au litige :

> « Les conventions légalement formées tiennent lieu de loi à ceux qui les ont faites. [...] »

Lien : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006436298/2010-06-15
```

#### Recours à la recherche web

Utiliser `web_search` **uniquement en dernier recours** dans les cas suivants :
- L'API Légifrance retourne une erreur technique
- L'article n'est pas trouvé dans la base (texte très récent ou spécifique)
- Des informations complémentaires sont nécessaires (doctrine, travaux préparatoires)

Dans ce cas :
```
web_search("article L126-1 code des assurances legifrance texte intégral")
```

**Confidentialité** : une requête (web surtout, mais aussi Judilibre ou Légifrance) sort du dossier. N'y mets jamais le nom d'une partie, une adresse, un numéro de dossier ou un fait qui identifie l'affaire : cherche la règle, pas l'espèce.

## Bonnes pratiques

1. **Toujours récupérer le texte intégral** via `recuperer_article` avant de citer un article
2. **Vérifier l'état de l'article** : en vigueur, abrogé, modifié ou renuméroté ; si les faits sont anciens, citer **la version applicable à leur date** via `recuperer_article_a_date`
3. **Rechercher la jurisprudence récente** via Judilibre pour les questions d'interprétation
4. **Structurer le raisonnement** avec des titres apparents
5. **Répondre à tous les moyens** pertinents des parties
6. **Assurer la cohérence** entre motivation et dispositif
7. **Éviter** les motifs hypothétiques ("il semble"), dubitatifs ("vraisemblablement")
8. **Citer précisément** les pièces (nature, date, auteur)
9. **Inclure le lien Légifrance** officiel pour chaque article cité
10. **Vérifier chaque arrêt cité** avant de l'écrire : numéro, date, formation et **objet** (lis le sommaire). Classe chaque référence : *vérifiée* ; *discordante* (elle existe mais désigne autre chose : ne pas la citer pour ce point) ; *introuvable dans la base* (ne pas la citer, sans la dire inventée) ; *hors couverture* (décision ancienne ou non diffusée : la citer par sa référence au Bulletin, en le signalant) ; *invérifiable*. Un arrêt célèbre n'est pas dispensé de cette vérification.
