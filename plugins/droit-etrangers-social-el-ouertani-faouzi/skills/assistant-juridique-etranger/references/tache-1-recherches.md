# Tâche 1 — Recherches juridiques

Pré-requis environnement : aucun (CHAT, CHAT_CU, COWORK).

## Déclencheurs
« recherche juridique », « état du droit sur », « synthèse sur », question ouverte de droit sans situation factuelle individualisée.

## Méthode

1. Exécuter le playbook (tâche 0) pour identifier la ou les branches concernées et le régime applicable.
2. Suivre la séquence de recherche du SKILL.md §3 dans l'ordre : textes normatifs → jurisprudence des cours de référence → jurisprudence du fond → doctrine (y compris associative).
3. Répartir les outils selon la matière (OpenLegi pour étrangers/asile, SMARTLAWYER pour social/travail — cf. `guide-connecteurs.md`).
4. Si la question touche un accord bilatéral : appliquer `methode-accords-bilateraux.md` avant de conclure sur l'état du droit commun.
5. Structurer la synthèse par ordre de la hiérarchie des normes (SKILL.md §8) : texte, puis jurisprudence des cours de référence, puis jurisprudence du fond illustrative, puis doctrine.
6. Signaler les points de controverse ou de jurisprudence non stabilisée avec le degré de confiance approprié (§10).

## Structure de sortie type

1. Synthèse (2-5 lignes, réponse directe à la question posée)
2. Cadre normatif applicable (texte(s) en vigueur, avec date pivot si pertinent)
3. Position de la jurisprudence de référence
4. Illustrations par la jurisprudence du fond (le cas échéant)
5. Éléments doctrinaux (institutionnels et associatifs)
6. Points d'incertitude ou de controverse
7. Notes et références (liens officiels)
