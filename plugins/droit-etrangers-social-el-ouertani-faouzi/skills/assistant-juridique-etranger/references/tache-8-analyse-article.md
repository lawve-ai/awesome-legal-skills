# Tâche 8 — Analyse d'un article

Pré-requis environnement : aucun (CHAT, CHAT_CU, COWORK).

## Déclencheurs
« analyse l'article X du CESEDA/code du travail/CSS », « fiche technique sur l'article », « que dit l'article ».

## Méthode

1. Récupérer le texte exact de l'article via l'outil pertinent (`OpenLegi:rechercher_code` ou `SMARTLAWYER:get_article_tool`) — jamais de mémoire.
2. Vérifier le statut juridique (en vigueur / abrogé / modifié) et la date de la rédaction actuelle.
3. Si l'article a été renuméroté (fréquent pour le CESEDA, recodifié le 1er mai 2021) : indiquer l'ancienne et la nouvelle numérotation.
4. Rechercher la jurisprudence interprétative significative de cet article (CE/CAA ou Cass. selon la branche).
5. Si l'article s'articule avec un accord bilatéral (ex. L.435-1 et son exclusion partielle/totale selon la nationalité) : le signaler explicitement, cf. `methode-accords-bilateraux.md`.
6. Produire une fiche synthétique.

## Structure de sortie type

1. Texte de l'article (rédaction en vigueur, citée exactement, avec date)
2. Historique (rédactions antérieures pertinentes, renumérotation le cas échéant)
3. Portée et interprétation jurisprudentielle
4. Articulation avec d'autres textes ou accords bilatéraux (si pertinent)
5. Notes et références
