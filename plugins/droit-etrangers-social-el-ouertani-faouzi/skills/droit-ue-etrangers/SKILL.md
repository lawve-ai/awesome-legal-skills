---
name: droit-ue-etrangers
description: Méthode de recherche, de vérification et de recoupement du droit de l'Union européenne applicable au droit des étrangers — libre circulation des citoyens UE et de leurs familles (directive 2004/38/CE, règlement 492/2011/UE), droit d'asile européen (règlement Dublin, directives qualification/procédures/accueil), éloignement (directive retour 2008/115/CE), jurisprudence CJUE.
---
# Droit de l'Union européenne applicable au droit des étrangers

> **Attribution.** Ce skill reprend et adapte, sous licence AGPL-3.0, la méthode de recherche EUR-Lex du skill `EU-Legislation` (auteur original : Malik Taiar, version 2026-04-15) — recentrée sur le périmètre du droit des étrangers/asile/libre circulation, avec retrait des volets hors périmètre (RGPD, DSA, NIS2, whistleblowing) et ajout d'une section spécifique sur les textes UE les plus mobilisés dans ce plugin. Voir `references/notice-attribution.md`.

## Périmètre — textes UE centraux pour ce plugin

| Texte | CELEX | Usage dans le plugin |
|---|---|---|
| Directive 2004/38/CE (libre circulation citoyens UE et familles) | `32004L0038` | Conservation de la qualité de travailleur (art. 7), droit de séjour, éloignement d'un citoyen UE |
| Règlement 492/2011/UE (libre circulation des travailleurs) | `32011R0492` | Non-discrimination des travailleurs UE, avantages sociaux |
| Directive 2008/115/CE (directive retour) | `32008L0115` | Cadre commun de l'éloignement, articulé au régime OQTF du CESEDA (cf. skill `sejour-contentieux`) |
| Règlement 604/2013/UE (Dublin III) | `32013R0604` | Détermination de l'État responsable d'une demande d'asile |
| Directive 2011/95/UE (qualification) | `32011L0095` | Conditions d'octroi du statut de réfugié/protection subsidiaire |
| Directive 2013/32/UE (procédures d'asile) | `32013L0032` | Garanties procédurales devant l'OFPRA/la CNDA |
| Directive 2013/33/UE (accueil) | `32013L0033` | Conditions matérielles d'accueil des demandeurs d'asile |
| Charte des droits fondamentaux de l'UE | — (pas de CELEX legislation classique, citer directement l'article) | Fondement transversal, notamment art. 24 (droits de l'enfant), art. 47 (droit à un recours) |

Cette liste n'est pas exhaustive — pour tout autre texte UE pertinent, appliquer la même méthode CELEX ci-dessous.

## Méthode 1 — recherche par concept (recherche EUR-Lex)

```
https://eur-lex.europa.eu/search.html?scope=EURLEX&text=REQUETE&lang=fr&type=quick&locale=fr
```

Passer par `web_search` puis `web_fetch` sur le lien retourné (restriction outil : une URL EUR-Lex non issue d'une recherche préalable dans la session est rejetée). Préférer une recherche large sans filtre de type de document, puis identifier le type a posteriori dans les résultats (Judgment/Directive/Regulation/Decision).

## Méthode 2 — pages document EUR-Lex par CELEX (recherche ciblée)

Une fois le CELEX identifié (cf. tableau ci-dessus ou trouvé par la méthode 1) :

| Page | Pattern | Contenu |
|---|---|---|
| Texte intégral | `/legal-content/{LANG}/TXT/?uri=CELEX:{CELEX}` | Le texte lui-même |
| Fiche complète | `/legal-content/{LANG}/ALL/?uri=CELEX:{CELEX}` | Statut, modifications, actes liés, actes d'exécution/délégués, arrêts CJUE l'ayant interprété |
| Historique de procédure | `/legal-content/{LANG}/HIS/?uri=CELEX:{CELEX}` | Procédure législative complète |
| Transposition nationale (directives uniquement) | `/legal-content/{LANG}/NIM/?uri=CELEX:{CELEX}` | État de transposition par État membre |

`{LANG}` = FR par défaut pour ce plugin ; EN en complément si le texte français semble incomplet ou pour confronter les versions linguistiques sur un point disputé (les versions font également foi, une divergence entre elles peut avoir une valeur interprétative — cf. jurisprudence CJUE constante sur ce point).

### Format CELEX

- **Législation** : `3{ANNÉE}{TYPE}{NUMÉRO}` — L=directive, R=règlement, D=décision. Ex. `32004L0038`, `32011R0492`.
- **Jurisprudence CJUE** : `6{ANNÉE}{JURIDICTION}{NUMÉRO}` — CJ=Cour de justice, TJ=Tribunal, CC=conclusions d'avocat général. Ex. `62017CJ0483` (arrêt Tarola).

## Méthode 3 — vérification systématique des références croisées

**Principe impératif, hérité du §2 anti-hallucination du plugin** : un texte UE renvoie constamment à d'autres textes (article interne, acte externe, annexe, acte d'exécution/délégué, jurisprudence CJUE l'ayant interprété). Ne jamais s'arrêter au premier article lu sans vérifier ce à quoi il renvoie.

| Type de référence trouvée | Action |
|---|---|
| "Article X" (même texte) | Relire l'intégralité du texte pour extraire l'article X |
| "Règlement/Directive (UE) n° .../..." (texte externe) | Identifier son CELEX, `/TXT/` ou recherche méthode 1 |
| "Annexe" | Page `/ALL/` du même texte, section annexes |
| Acte d'exécution/délégué (art. 290/291 TFUE) | Page `/ALL/`, section "Actes d'exécution internes fondés sur cet acte de base" |
| Jurisprudence CJUE | Page `/ALL/`, section "Concerné par l'affaire" — **ou** recherche directe sur LibreJustice/Legal Data Hunter (connecteurs déjà disponibles dans ce plugin, souvent plus rapides pour la jurisprudence que EUR-Lex) |

Pour toute réponse substantielle citant un texte UE, documenter la chaîne de vérification : article central cité, références internes vérifiées, références externes vérifiées, actes d'exécution/délégués identifiés le cas échéant.

## Méthode 4 — transposition en droit français quand EUR-Lex /NIM/ échoue

La page `/NIM/` d'EUR-Lex liste les mesures de transposition mais **le lien vers le texte français est souvent inopérant** ("Texte non disponible"). Procédure de repli, directement utile pour ce plugin (la plupart des directives concernées sont transposées au CESEDA ou au code du travail) :

1. Consulter `/NIM/?uri=CELEX:{CELEX}` — relever le nom de la mesure française et sa référence au Journal officiel.
2. Essayer le lien EUR-Lex fourni.
3. Si "Texte non disponible" : basculer directement sur les connecteurs juridiques français déjà disponibles dans ce plugin (LibreJustice, OpenLegi/CARTHAGOLEX, caius — cf. §3 du skill `assistant-juridique-etranger`) pour retrouver l'article de transposition exact, plutôt que Légifrance en recherche web brute — c'est plus rapide et déjà recoupé par construction.
4. En dernier recours seulement : `web_search` sur Légifrance avec la référence JO relevée à l'étape 1.

**Exemple déjà vérifié dans ce plugin** : l'art. 7§3c de la directive 2004/38/CE (conservation de la qualité de travailleur après moins d'un an d'activité) est transposé à l'art. R.233-7, dernier alinéa, du CESEDA — vérifié directement via les connecteurs juridiques du plugin, sans passer par EUR-Lex /NIM/.

## Application de la loi dans le temps — rappel

Comme pour tout texte de droit interne (cf. §7 du skill `assistant-juridique-etranger`), un texte UE et sa transposition doivent être vérifiés à la date pertinente pour le dossier, pas dans leur version actuelle. Une directive peut avoir été modifiée par un acte d'amendement postérieur aux faits du dossier — vérifier la section "Modifié par" de la page `/ALL/` et la date de la version consultée.

## Jurisprudence CJUE de référence pour ce périmètre

Liste non exhaustive, à recouper systématiquement sur un connecteur de jurisprudence (LibreJustice, Legal Data Hunter, caius) avant citation — ne jamais citer de mémoire sans vérification dans la session, conformément au §2 du skill `assistant-juridique-etranger`.

| Affaire | CELEX | Sujet |
|---|---|---|
| Tarola, C-483/17 | `62017CJ0483` | Conservation de la qualité de travailleur après une activité de courte durée |
| Saint Prix, C-507/12 | `62012CJ0507` (vérifiée lors d'un test antérieur de ce plugin) | Conservation de la qualité de travailleur en cas de grossesse |
| Dano, C-333/13 | `62013CJ0333` (vérifié) | Exclusion des prestations sociales pour les citoyens UE économiquement inactifs |
| Zambrano, C-34/09 | `62009CJ0034` (vérifié) | Droit de séjour dérivé fondé sur la citoyenneté d'un enfant |
| N.S. et M.E. (affaires jointes C-411/10 et C-493/10) | `62010CJ0411` (vérifié — un seul CELEX pour l'affaire jointe, sous le numéro de la première affaire) | Limites au principe de confiance mutuelle en matière Dublin |

## Sortie attendue

Toute réponse s'appuyant sur ce skill doit :
- Citer le texte par son intitulé complet et son CELEX.
- Mentionner explicitement la chaîne de vérification effectuée (méthode 3) pour les points substantiels.
- Signaler la transposition française correspondante quand elle existe, avec sa référence exacte (méthode 4).
- Respecter le format de sortie standard du plugin (cf. §6 du skill `assistant-juridique-etranger`).
