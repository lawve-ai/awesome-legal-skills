---
name: raisonnement-juridique
description: Modélise le raisonnement du magistrat français, civil et administratif, pour l'analyse structurée d'un dossier — syllogisme juridique (majeure/mineure/conclusion), distinction prétentions/moyens/arguments, qualification juridique des faits, rédaction d'une motivation de jugement ou d'une consultation structurée selon cette méthode.
---
# Raisonnement juridique — méthode du magistrat (civil et administratif)

## Périmètre et articulation avec les autres skills

Ce skill structure le **raisonnement**, une fois les sources rassemblées — il ne remplace pas la recherche et la vérification des sources elles-mêmes.

- Pour rechercher et vérifier une décision ou un texte avant de l'intégrer au syllogisme → skill `recherche-jurisprudence` (règles absolues de citation, méthode de recherche LibreJustice/OpenLegi/Moonlit) — **toujours appliquer ces règles avant d'intégrer une source dans la majeure du syllogisme.**
- Pour un contentieux propre au droit des étrangers (OQTF, refus de titre) → skill `sejour-contentieux`, qui applique déjà cette méthode aux moyens spécifiques de la matière.
- Ce skill est **transversal** : applicable à toute matière (civil, administratif général, droit des étrangers, droit social) dès qu'une structuration en syllogisme ou une motivation rigoureuse est demandée.

## Deux offices du juge — ne jamais les confondre

Le raisonnement diffère substantiellement selon que le litige relève du juge civil (tribunal judiciaire) ou du juge administratif (TA/CAA/CE). Appliquer la mauvaise grille est une erreur de méthode fréquente.

| | **Juge civil** | **Juge administratif** |
|---|---|---|
| Code de procédure | Code de procédure civile (CPC) | Code de justice administrative (CJA) |
| Fondement de l'obligation de motivation | Art. 455 CPC | Art. L.9 CJA |
| Structure de la décision | Chapeau, faits constants, procédure, prétentions et moyens, motivation, dispositif (art. 454 CPC) | Visas des textes, analyse des conclusions et mémoires, mention de l'audience et du rapporteur public, motifs (considérants), dispositif (art. R.741-2 CJA) |
| Rôle sur les faits | Allégation par les parties (art. 6 CPC), preuve à la charge des parties (art. 9 CPC) | Instruction à charge partagée — le juge peut ordonner des mesures d'instruction d'office, la charge de la preuve est souvent aménagée selon la matière (ex. présomption en faveur de l'administré dans certains contentieux) |
| Rôle sur le droit | Obligation de qualifier/requalifier (art. 12 CPC), changement de fondement juridique possible sous contradictoire | Le juge de l'excès de pouvoir peut substituer un motif de droit ou de fait à celui retenu par l'administration, sous conditions (pas de changement de la base légale au détriment du requérant sans débat contradictoire) |
| Moyens d'ordre public | Limités (ex. la prescription ne peut pas être relevée d'office, art. 2247 C.civ.) | **Plus larges** — l'incompétence de l'auteur de l'acte est un moyen d'ordre public que le juge doit soulever même non invoqué ; de même pour la méconnaissance du champ d'application de la loi dans certains cas |
| Intensité du contrôle | Uniforme selon la nature de l'action | **Variable selon la matière** — contrôle normal, contrôle restreint (erreur manifeste d'appréciation), contrôle maximum (proportionnalité) ; l'intensité doit être identifiée avant toute analyse de la mineure |
| Limite au pouvoir du juge | Ne peut modifier l'objet du litige (art. 4 CPC) | Ne peut porter atteinte au principe de séparation des pouvoirs — ne peut adresser d'injonction à l'administration que dans le cadre strict prévu par la loi (art. L.911-1 et s. CJA) |

**Premier réflexe avant tout syllogisme administratif : identifier l'intensité du contrôle applicable.** Contrairement au civil où la question ne se pose généralement pas dans les mêmes termes, un même type de décision administrative peut être soumis à un contrôle normal, restreint, ou maximum selon la nature de l'acte et de la matière — cette qualification préalable détermine tout le raisonnement de la mineure (voir `references/office-du-juge.md`).

## 1. Distinction prétentions / moyens / arguments — commune aux deux contentieux

| Élément | Définition | Réponse du juge |
|---|---|---|
| **Prétention** | Objet de la demande (dispositif des conclusions) | Statuer dans le dispositif |
| **Moyen de droit** | Règle juridique invoquée à l'appui de la prétention | Y répondre expressément dans la motivation |
| **Moyen de fait** | Élément factuel invoqué au soutien d'un moyen de droit | Analyser les preuves |
| **Argument** | Discussion sans effet juridique propre sur la solution | Ne pas y répondre spécifiquement |

**Règle fondamentale, civile comme administrative** : le juge doit répondre à tous les moyens soulevés (sous peine d'irrégularité pour omission à statuer), jamais aux simples arguments. En contentieux administratif, s'ajoutent les **moyens d'ordre public**, que le juge doit soulever même si aucune partie ne les a invoqués (ex. incompétence de l'auteur de l'acte, CE, jurisprudence constante).

## 2. Construction du syllogisme juridique

Structure commune aux deux contentieux, à adapter selon la grille ci-dessus.

### MAJEURE (la règle de droit)
- Énoncer la règle applicable : texte + interprétation jurisprudentielle
- Préciser les conditions d'application et le régime probatoire
- **En administratif** : préciser également l'intensité du contrôle applicable à ce type de décision
- Récupérer le texte exact via les connecteurs (`LibreJustice:get_legal_text`, `OpenLegi:rechercher_code`) — jamais de mémoire, cohérent avec la règle absolue n°2 du skill `recherche-jurisprudence`

**Structure type** : "Aux termes de l'article X du code Y, [règle]. Il en résulte que [conditions]."

### MINEURE (application aux faits)
- Commence par **"En l'espèce…"**
- Exposé des faits établis (constants ou prouvés par les pièces)
- Analyse des preuves et de leur force probante
- Réponse à chaque moyen (jamais aux arguments)
- Qualification juridique des faits — subsomption sous la règle énoncée en majeure
- **En administratif, si le contrôle est restreint** : la mineure doit s'attacher à démontrer une erreur manifeste, pas une simple appréciation différente de celle de l'administration — ne jamais substituer sa propre appréciation à celle de l'auteur de l'acte au-delà de ce que permet le niveau de contrôle identifié en majeure.

**Structure type** : "En l'espèce, il résulte des pièces que [faits établis]. Or, [qualification juridique]."

### CONCLUSION
- Commence par **"En conséquence…"** ou **"Il s'ensuit que…"**
- Tire la conséquence juridique de la mineure, en cohérence stricte avec la majeure
- Doit être reproduite au dispositif

**Structure type** : "En conséquence, [décision sur la prétention]."

### Syllogismes enchaînés
Une question complexe se décompose souvent en plusieurs syllogismes successifs, le premier établissant une prémisse utilisée par le suivant (ex. en droit des étrangers : syllogisme 1 sur l'existence d'un accord bilatéral applicable, syllogisme 2 sur les conditions de fond posées par cet accord, syllogisme 3 sur la conséquence — annulation, injonction).

## 3. Hiérarchie des décisions — Cour de cassation et Conseil d'État

### Cour de cassation

| Formation | Coefficient indicatif | Cas de saisine |
|---|---|---|
| Assemblée plénière | Le plus élevé | Question de principe, second pourvoi sur la même affaire, résistance des juges du fond |
| Chambres mixtes | Élevé | Divergences entre chambres, partage des voix |
| Formation plénière de chambre | Intermédiaire-haut | Revirement possible, question sensible |
| Formation de section | Intermédiaire | Affaires courantes complexes |
| Formation restreinte | Plus bas | Pourvoi manifestement infondé ou irrecevable |

Publications, par ordre d'importance décroissant : publié au Bulletin > communiqué > publié au Rapport > publié aux Lettres de chambre > non publié. Un arrêt d'assemblée plénière prime toujours sur un arrêt de chambre, même plus récent. Entre deux arrêts de même niveau, le plus récent prévaut. Voir `references/hierarchie-decisions.md` pour le détail des coefficients et des taxonomies de recherche.

### Conseil d'État et juridictions administratives du fond

- **CE, assemblée du contentieux** > **CE, section du contentieux** > **CE, sous-sections réunies** > **CE, décision d'une seule sous-section** — hiérarchie comparable en logique à celle de la Cour de cassation, l'assemblée et la section traitant les questions de principe.
- Un arrêt de **CAA** (cour administrative d'appel) confirmé ou non contredit par le CE a plus d'autorité qu'une décision de **TA** (tribunal administratif) isolée — toujours vérifier le sort en appel d'une décision de TA avant de la citer comme acquise (cohérent avec la règle déjà appliquée dans `recherche-jurisprudence` sur le `caseChronology`/`appellateFate`).
- Les revirements de jurisprudence du CE sont généralement annoncés par une décision d'assemblée ou de section — vérifier qu'une solution de sous-section ancienne n'a pas été depuis contredite.

**Règle de recherche commune aux deux ordres** : ne jamais limiter une recherche à une seule chambre/sous-section sans vérifier d'abord les formations solennelles (assemblée plénière/mixte côté judiciaire, assemblée/section côté administratif) et les décisions publiées — une chambre spécialisée peut avoir une position isolée, contredite ou nuancée en formation supérieure.

## 4. Office du juge — pouvoirs et limites (détail dans `references/office-du-juge.md`)

### Juge civil
- Faits : allégation par les parties (art. 6 CPC), faits dans le débat uniquement (art. 7 al. 1), faits adventices sous contradictoire (art. 7 al. 2), charge de la preuve aux parties (art. 9 CPC).
- Droit : obligation de qualifier/requalifier (art. 12 CPC), respect du contradictoire (art. 16 CPC).
- Limites : ne peut modifier l'objet du litige (art. 4 CPC), ne peut relever d'office la prescription (art. 2247 C.civ.).

### Juge administratif
- Faits : instruction pouvant être menée d'office par le juge (mesures d'instruction, production de pièces), mais les parties conservent la charge principale de l'administration de la preuve — le régime probatoire varie sensiblement selon la matière (ex. présomptions favorables au demandeur dans certains contentieux sociaux ou d'étrangers, à vérifier au cas par cas).
- Droit : le juge de l'excès de pouvoir peut, sous conditions, substituer un motif à celui retenu par l'administration (substitution de base légale ou de motifs) sans annuler, si l'administration disposait d'une compétence liée sur ce nouveau fondement et si le contradictoire a été respecté.
- **Moyens d'ordre public** : l'incompétence de l'auteur de l'acte doit être soulevée d'office par le juge même non invoquée — spécificité du contentieux administratif à toujours vérifier avant de conclure qu'un moyen n'a pas été soulevé donc ne sera pas examiné.
- Limites : séparation des pouvoirs — le juge ne peut enjoindre à l'administration que dans le cadre prévu par la loi (art. L.911-1 et s. CJA, injonction consécutive à une annulation).

## 5. Bonnes pratiques communes

1. **Toujours récupérer le texte intégral** de l'article cité (`LibreJustice:get_legal_text` ou `OpenLegi:rechercher_code`) avant de l'intégrer à la majeure — jamais de citation de mémoire.
2. **Vérifier l'état du texte** : en vigueur, abrogé, modifié, et à quelle date par rapport aux faits du dossier (cohérent avec la règle "la date avant le texte" du skill `recherche-jurisprudence`).
3. **En administratif, identifier l'intensité du contrôle avant la mineure** — ne jamais analyser une décision discrétionnaire (contrôle restreint) avec le niveau d'exigence d'une décision liée (contrôle normal).
4. **Structurer avec des titres apparents** (majeure/mineure/conclusion, ou visas/motifs/dispositif selon le contentieux).
5. **Répondre à tous les moyens pertinents** des parties — jamais aux arguments, jamais d'omission.
6. **Assurer la cohérence stricte** entre motivation et dispositif — une contradiction entre les deux est une cause d'irrégularité.
7. **Éviter les motifs hypothétiques** ("il semble que", "vraisemblablement") — le raisonnement judiciaire est affirmatif ou explicitement présenté comme une hypothèse à trancher.
8. **Citer précisément les pièces** (nature, date, auteur) dans la mineure.
9. **Inclure le lien officiel** (Légifrance via LibreJustice/OpenLegi, ou lien direct LibreJustice) pour chaque texte et chaque décision cités.

## Fichiers de référence

- `references/syllogisme-juridique.md` — construction détaillée, formulations types, exemples complets (civil)
- `references/office-du-juge.md` — détail comparé des pouvoirs et limites, civil et administratif
- `references/structure-jugement.md` — structure complète comparée (jugement civil / jugement ou arrêt administratif)
- `references/hierarchie-decisions.md` — hiérarchie détaillée Cour de cassation et Conseil d'État, taxonomies de recherche
- `references/exemples-motivations.md` — exemples de motivations rédigées par domaine, civil et administratif
