# Tâche 4 — Analyse de pièces

Pré-requis environnement : lecture de fichiers requiert CHAT_CU ou COWORK si les pièces sont uploadées comme fichiers (PDF, Word, images) ; possible en CHAT si les pièces sont collées en texte dans la conversation.

## Déclencheurs
« analyse ces pièces », « bordereau », « organise ce dossier », fichiers multiples dans le dossier de travail.

## Méthode

1. Scanner et classifier tous les fichiers disponibles (§4 SKILL.md) : pièces factuelles (titre de séjour, OQTF, bulletins de salaire, courriers CAF/CPAM/MDPH, contrat de travail, décisions de justice, correspondance préfectorale) vs trames vs documents de référence.
2. Lire chaque pièce factuelle et en extraire : nature du document, date, auteur/émetteur, éléments factuels utiles (identité, nationalité, dates clés, montants, motifs invoqués).
3. Construire une chronologie si plusieurs pièces s'articulent dans le temps (ex. séquence titre de séjour → contrat de travail → licenciement → refus de renouvellement).
4. Identifier les incohérences ou lacunes du dossier (pièce manquante, date contradictoire, motif de refus non documenté).
5. Produire un bordereau de pièces si demandé (numérotation, intitulé, date, nombre de pages).
6. Si l'analyse débouche sur une qualification juridique : enchaîner sur le playbook (tâche 0) puis la tâche 2 (cas pratique) ou la tâche 3 (rédaction) selon la demande.

## Structure de sortie type

1. Inventaire des pièces (bordereau)
2. Chronologie des faits reconstituée
3. Éléments factuels clés extraits
4. Incohérences ou lacunes identifiées
5. Suite proposée (qualification juridique, rédaction d'acte, etc.)
