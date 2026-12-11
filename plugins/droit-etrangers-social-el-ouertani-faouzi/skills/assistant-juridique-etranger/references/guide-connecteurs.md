# Guide des connecteurs MCP — fiabilité constatée par matière

Ce guide consolide les tests empiriques réalisés sur les connecteurs disponibles. Il conditionne le choix d'outil à l'étape 3 (Séquence de recherche) du SKILL.md.

## Vue d'ensemble — quel outil pour quelle matière

| Matière | Outil prioritaire | Outil de secours | À éviter en priorité |
|---|---|---|---|
| Droit des étrangers / asile (CESEDA, jurisprudence CAA/CE) | OpenLegi (`rechercher_jurisprudence_administrative`, `rechercher_code`) | legifrance-mcpserver (CESEDA simple uniquement), service-public | `.goodlegal` seul (dérive vers rétention sur AES/étrangers) |
| Droit social (CSS, CAF, CPAM, AAH, RSA) | SMARTLAWYER | OpenLegi (codes), service-public (statistiques CAF) | `.goodlegal` seul si le sujet touche l'accès aux droits handicap (dérive vers AT/MP) |
| Droit du travail (licenciement, inaptitude, conventions collectives) | SMARTLAWYER | OpenLegi (KALI conventions collectives) | `.goodlegal` seul |
| Accords bilatéraux (texte consolidé) | Aucun outil fiable directement — voir `methode-accords-bilateraux.md` | OpenLegi jurisprudence CAA (reconstitution par convergence) | legifrance-mcpserver, Legal Data Hunter (échec confirmé sur résolution directe) |
| CEDH | Legal Data Hunter (`country: CoE`) | web_search hudoc.echr.coe.int | — |
| CJUE / droit UE | Legal Data Hunter (`country: EU`, 2015+) | web_search curia.europa.eu (avant 2015) | — |
| Défenseur des droits (pratiques préfectorales, accès aux droits) | Legal Data Hunter (`namespace: doctrine`, `source: FR/DefenseurDesDroits`) | — | — |
| Asile / CNDA | Legal Data Hunter (`source: FR/CNDA`) | — | non testé en profondeur |
| Fiches pratiques langage clair, statistiques CAF locales | service-public (`rechercher_fiche`, `consulter_aide_sociale`) | — | ne jamais l'utiliser comme seule source juridique de fond |

## OpenLegi / OpenLegi

Outils : `rechercher_code`, `rechercher_dans_texte_legal`, `recherche_journal_officiel`, `rechercher_conventions_collectives`, `rechercher_jurisprudence_judiciaire`, `rechercher_jurisprudence_administrative`, `rechercher_decisions_cnil`, `rechercher_decisions_constitutionnelles`.

- Fiabilité forte et confirmée sur le contentieux administratif des étrangers (CAA, CE) — couverture large, identifiants LEGIARTI/CETATEXT systématiques, statuts juridiques clairs (VIGUEUR/MODIFIE/ABROGE).
- Stratégie de recherche à deux paramètres : NUM_ARTICLE pour la précision, TABLE pour l'exploration.
- Sur les accords bilatéraux : ne contient généralement pas le texte consolidé lui-même, mais la jurisprudence CAA/CE qui les cite de façon répétée permet une reconstitution fiable (méthode validée sur deux cas réels, accord franco-algérien et franco-tunisien).

## SMARTLAWYER

Outils : `search_jurisprudences_tool`, `find_arrets_de_principe_tool`, `find_revirements_tool`, `get_article_tool`, `search_articles_tool`, `get_cited_by_tool`, `get_legal_graph_tool`, `search_cjue_tool`.

- Consigne impérative pour droit social et droit du travail : à utiliser en priorité sur `.goodlegal`.
- Tests comparatifs (inaptitude/reclassement, licenciement) : numéros de pourvoi, ECLI et dates cohérents à travers tous les résultats — contrairement à `.goodlegal`, qui a montré des incohérences de numéro de pourvoi au sein d'une même fiche.
- `get_article_tool` retourne un texte Légifrance vérifié avec identifiant LEGIARTI.
- `find_revirements_tool` utile pour signaler un revirement jurisprudentiel dans un dossier de licenciement ou d'inaptitude.

## Legal Data Hunter

Outils : `search`, `resolve_reference`, `get_document`, `discover_sources`, `get_filters`.

- Couverture CEDH (HUDOC, `country: CoE`) : 1960-2026.
- Couverture CJUE (`country: EU`) : 2015-2026 uniquement — compléter par web_search pour les arrêts antérieurs.
- Namespace `doctrine`, source `FR/DefenseurDesDroits` : 2834 documents (2011-2026), directement pertinents en droit des étrangers (pratiques préfectorales contestées) — aucune source associative (GISTI, La Cimade, ADDE) n'y est indexée, il faut les chercher par web_search ciblé.
- Source `FR/CNDA` : 423 décisions (2024-2026), asile.
- Échec confirmé sur `resolve_reference` pour un article d'accord bilatéral cité littéralement (ex. « article 6 accord franco-algérien 27 décembre 1968 ») — ne pas s'y fier pour ce type de requête, passer directement à la méthode de convergence jurisprudentielle.

## .goodlegal

Outils réels disponibles : `case_legislation`, `legislation_retrieve`, `article_citation_search`, `case_retrieve`, `eu_caselaw_search`, `eu_retrieve`, `single_text_legislation`.

- Fiabilité graduée au sein d'un même résultat : le haut du classement (articles les plus cités) est presque toujours pertinent ; la longue traîne accumule du bruit (souvent via art. 700/1014 CPC).
- Bons résultats constatés : licenciement pour inaptitude, AAH (haut du classement).
- Mauvais résultats confirmés : droit des étrangers/AES — dérive vers la rétention administrative même en haut de classement. **Ne pas utiliser seul sur cette matière.**
- Méthode recommandée si utilisé : lire uniquement le haut du classement `case_legislation` ; si hors sujet, basculer sur `legislation_retrieve` pour obtenir un LEGIARTI puis `article_citation_search`.

## Connecteurs de secours (fiabilité limitée, usage d'appoint uniquement)

### legifrance-mcpserver (instance Hugging Face)
- Outils : `search_legifrance`, `get_code_civil_article`, `get_jo_without_dates`.
- Défaut structurel : le paramètre `fond` ne filtre pas réellement les résultats.
- Fiable ponctuellement sur du CESEDA simple et ciblé (requêtes courtes, 2-4 mots-clés).
- Échec confirmé en droit social/travail (résultats abrogés ou hors sujet).
- Échec total sur requêtes longues mélangeant plusieurs concepts juridiques (matching par mots-clés bruts, pas de recherche sémantique).
- Aucun paramètre fonctionnel pour les accords bilatéraux (fond ACCO non disponible côté outil déployé).

### service-public (mcp-service-public)
- Outils pertinents : `rechercher_fiche` / `lire_fiche` (fiches DILA), `consulter_aide_sociale` (statistiques CAF), `rechercher_service_local`.
- Utile pour le langage clair et le contexte statistique local (ex. nombre de foyers AAH par département).
- Ne couvre pas le contentieux : aucun modèle de recours (AAH, MDPH) trouvé dans la base — c'est un site d'accès aux droits, pas de contentieux, limite de périmètre assumée.
- Même règle de requêtes courtes que legifrance-mcpserver (les requêtes longues échouent).

## Règle de repli en cascade

Si l'outil prioritaire pour une matière est indisponible ou échoue :
1. Basculer sur l'outil de secours indiqué dans le tableau ci-dessus.
2. Si aucun outil MCP ne fonctionne : web_search sur les sources officielles (legifrance.gouv.fr, conseil-etat.fr, courdecassation.fr) ou associatives identifiées (`sources-associatives.md`).
3. Toujours signaler explicitement la limitation à l'utilisateur — ne jamais laisser croire qu'une recherche complète a été menée si un outil a échoué silencieusement.
