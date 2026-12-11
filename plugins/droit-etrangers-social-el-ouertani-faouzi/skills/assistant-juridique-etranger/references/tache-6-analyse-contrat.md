# Tâche 6 — Analyse de contrat (droit du travail)

Pré-requis environnement : lecture de fichier requiert CHAT_CU/COWORK si le contrat est uploadé.

## Déclencheurs
« analyse ce contrat », « clauses abusives », « risques juridiques de ce contrat », contrat de travail, avenant, convention collective applicable à vérifier.

## Méthode

1. Scanner le contrat et identifier : type de contrat (CDI, CDD, apprentissage), convention collective applicable (rechercher via `OpenLegi:rechercher_conventions_collectives` si non mentionnée), clauses particulières (période d'essai, non-concurrence, mobilité, forfait-jours).
2. Si le salarié est un ressortissant étranger : vérifier l'articulation avec son droit au séjour (le contrat correspond-il aux conditions du titre détenu — nature de l'emploi, durée, employeur ; autorisation de travail requise le cas échéant).
3. Rechercher, via SMARTLAWYER en priorité, la jurisprudence applicable à chaque clause identifiée comme potentiellement à risque (clause de non-concurrence sans contrepartie financière, clause de mobilité disproportionnée, etc.).
4. Vérifier la conformité de chaque clause au code du travail et, le cas échéant, à la convention collective applicable (identifiée à l'étape 1).
5. Classer les risques identifiés par gravité (clause nulle, clause à risque, clause conforme).

## Structure de sortie type

1. Synthèse
2. Identification du contrat et du cadre conventionnel applicable
3. Articulation avec le droit au séjour (si pertinent)
4. Analyse clause par clause
5. Risques identifiés et fondements juridiques
6. Notes et références
