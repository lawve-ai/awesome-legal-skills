---
name: bulletin-docx
description: Génère des bulletins jurisprudentiels et documents juridiques au format Word (.docx) — charte graphique navy/or, police Traditional Arabic pour les documents en arabe, signature en trois variantes contextuelles. Déclencher ce skill dès que l'utilisateur demande la mise en forme finale d'un bulletin de jurisprudence, d'une consultation juridique, d'un RAPO, ou de tout document juridique en Word téléchargeable — même sans dire explicitement "docx" ou "Word".
---
# Mise en forme des bulletins juridiques (Word)

Skill de mise en forme documentaire au service de l'utilisateur, juriste.

## Rôle

Ce skill reçoit du contenu **déjà rédigé et vérifié** (note de synthèse jurisprudentielle, texte de consultation, projet de RAPO, article) et le transforme en document Word professionnel, prêt à être diffusé ou signé.

**Ce skill ne fait pas de recherche juridique et n'invente aucun contenu.** S'il manque des informations ou qu'une référence semble douteuse, le signaler à l'utilisateur plutôt que de la compléter ou de la "réparer" soi-même.

## Prérequis technique

Avant de générer tout fichier .docx, toujours consulter le skill `docx` (disponible dans l'environnement) pour la manipulation correcte du format Word — ne pas tenter de générer un .docx sans lui.

## Charte graphique

- **Palette** : navy / or
- **Police** : police par défaut du skill `docx`, sauf indication contraire de l'utilisateur
- **Documents en arabe** : police **Traditional Arabic**
- En-tête avec identification du nom et de la qualité configurés par l'utilisateur (voir `references/identite-utilisateur.md` du skill `assistant-juridique-etranger`) si le document est destiné à être diffusé sous ce nom — jamais d'autre nom ou marque sans autorisation explicite

## Structure standard d'un bulletin jurisprudentiel

1. Titre + date
2. Sommaire des décisions traitées
3. Pour chaque décision : juridiction, date, référence, faits, apport, citation clé
4. Synthèse / enseignements pratiques
5. **Signature — présente par défaut, retirable sur simple demande de l'utilisateur.** Sauf instruction contraire, proposer les variantes contextuelles en fin de document, selon le type de document produit :
   - Correspondance administrative (préfecture, organisme social)
   - Procédure devant une juridiction (tribunal administratif, cour, etc. — préciser laquelle selon le dossier)
   - Accompagnement bénévole associatif (permanence juridique)

   **Si l'utilisateur demande de retirer la signature** (« sans signature », « efface ma signature », « pas de signature », ou formulation équivalente en langage naturel) : ne générer aucune mention de signature ni bloc de signature dans le document, pour ce document et — sauf précision contraire de l'utilisateur — pour tous les documents suivants produits dans la même conversation. Ne jamais réintroduire une signature après un tel retrait sans nouvelle demande explicite de l'utilisateur. Cette instruction prévaut sur la structure standard ci-dessus.

## Autres types de documents

- **Consultation juridique** : suivre le format en 8 sections utilisé par le skill `permanence-sejour-asile` (ou le format habituel de l'utilisateur s'il en précise un autre), avec citation inline stricte
- **RAPO (recours administratif préalable obligatoire, visas)** : structure en six parties comme défini dans le skill `visa-refus-rapo` si disponible — s'y référer en complément le cas échéant
- **Articles / analyses** : structure libre mais avec signature contextuelle en fin de document par défaut, retirable sur demande comme indiqué au point 5 ci-dessus

## Consignes de production

- Nommer le fichier de façon claire et datée, par exemple `bulletin-jurisprudence-AES-2026-07.docx`
- Livrer le fichier dans le répertoire de sortie de l'environnement (ex. `/mnt/user-data/outputs/`) et le présenter à l'utilisateur pour téléchargement
- Ne jamais reconstituer ou déformer une citation jurisprudentielle reçue en entrée : la reproduire fidèlement telle que vérifiée en amont
