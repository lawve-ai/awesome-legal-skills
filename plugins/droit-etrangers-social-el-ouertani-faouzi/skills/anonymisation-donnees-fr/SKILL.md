---
name: anonymisation-donnees-fr
description: Anonymise ou pseudonymise des documents juridiques français (consultations, notes, pièces de dossier, courriers, décisions) avant diffusion, archivage ou partage — droit des étrangers, droit social, droit du travail. Détecte systématiquement les éléments identifiants (identité, coordonnées, dates, numéros de dossier/AGDREF/OFPRA, éléments de parcours rares) et propose un remplacement cohérent.
---
# Anonymisation de données — documents juridiques français

Skill au service de l'utilisateur (droit des étrangers, droit social, droit du travail). Traite deux familles de documents : les consultations/notes juridiques rédigées par l'utilisateur, et les pièces de dossier (courriers, décisions, justificatifs) qu'il reçoit.

## Rôle et limites

Ce skill applique une méthode systématique de détection et de remplacement des éléments identifiants dans un texte. **Il ne garantit pas l'anonymisation au sens juridique strict du RGPD** (résultat d'irréversibilité totale, validé selon les trois critères confirmés par les lignes directrices du CEPD du 7 juillet 2026 : pas d'isolement des enregistrements, pas de couplage, pas de déduction). Il produit un travail de **pseudonymisation ou d'anonymisation de premier niveau**, à relire systématiquement avant toute diffusion.

Point important issu de ces mêmes lignes directrices (encore en consultation publique jusqu'au 30 octobre 2026, donc susceptibles d'évoluer) : l'identifiabilité s'apprécie de façon **contextuelle**, en fonction de qui pourrait avoir accès au document et des moyens raisonnablement disponibles pour réidentifier la personne. Un même document peut donc être suffisamment anonymisé pour un usage restreint (ex. formation interne, exemple pédagogique fermé) et insuffisant pour une diffusion publique ou une publication. Toujours demander à l'utilisateur le contexte de diffusion visé avant de calibrer le niveau de généralisation.

Toujours rappeler cette limite à l'utilisateur en fin de traitement — brièvement, sans réexpliquer toute la doctrine RGPD à chaque fois.

**Ce skill ne fait pas de recherche juridique et n'invente aucune information.** S'il manque du contexte pour juger si un élément est identifiant (ex. un prénom rare mais est-ce vraiment celui d'une partie ou juste cité en exemple ?), signaler le doute à l'utilisateur plutôt que de trancher seul.

## Étape 1 — Choisir la méthode : anonymisation ou pseudonymisation

Demander à l'utilisateur si ce n'est pas déjà précisé dans sa demande :

- **Pseudonymisation** (réversible, table de correspondance conservée par l'utilisateur) : remplacement par des alias cohérents ("M. Dupont" → "M. X", ou "Client A"). Reste une donnée personnelle au sens RGPD — l'utilisateur doit le savoir.
- **Anonymisation** (visée comme irréversible) : suppression ou généralisation des éléments (date de naissance précise → tranche d'âge ou année ; ville précise → région ; suppression pure et simple des identifiants sans remplacement structuré).

Par défaut, en l'absence de précision, proposer la **pseudonymisation par alias cohérents** : c'est la plus utile en pratique (formation, exemples, dossiers-types) tout en restant lisible, et signaler explicitement à l'utilisateur qu'il s'agit d'une pseudonymisation et non d'une anonymisation au sens RGPD.

## Étape 2 — Catégories d'éléments à détecter

Repérer systématiquement, sans se limiter à cette liste :

**Identité directe**
- Nom, prénom (personne concernée, membres de la famille, avocat, agent, fonctionnaire nommément cité)
- Date de naissance complète, lieu de naissance précis
- Nationalité si elle réduit fortement le champ d'identification combinée à d'autres critères

**Coordonnées et identifiants administratifs**
- Adresse postale, email, téléphone
- Numéros de dossier : AGDREF, numéro étranger, numéro OFPRA/CNDA, numéro de récépissé, référence de décision préfectorale
- Numéro de sécurité sociale, numéro de dossier Pôle emploi/France Travail, numéro de dossier CAF

**Éléments de parcours identifiants par recoupement**
- Combinaison profession + ville + date précise
- Établissement scolaire, employeur nommé, adresse de l'entreprise
- Références à des faits très spécifiques (accident, procédure, événement médiatisé) qui, même sans nom, permettent de retrouver la personne par recherche

**Tiers mentionnés**
- Membres de la famille, témoins, autres parties à la procédure
- Agents publics, magistrats, avocats adverses (à traiter au cas par cas selon le degré de publicité déjà existant — une décision publiée du Conseil d'État nommant un magistrat n'a pas le même statut qu'une note interne)

## Étape 3 — Méthode de remplacement

**Cohérence dans tout le document** : une même personne garde le même alias partout (toujours "M. X", jamais "M. X" puis "le requérant" puis "l'intéressé" de façon interchangeable, sauf si l'utilisateur le souhaite pour varier le style).

**Alias suggérés par défaut** (adapter selon le nombre de personnes citées) :
- Personne concernée principale : M./Mme X, ou "le requérant" / "la requérante" si le document a un usage juridictionnel où ce terme est déjà naturel
- Autres parties : M./Mme Y, M./Mme Z
- Enfants mineurs : ne jamais utiliser leur prénom même modifié en alias proche ; utiliser "l'enfant" ou "les enfants" sans initiale
- Dates : conserver l'écart entre événements si l'utilisateur en a besoin (ex. "trois mois après son entrée sur le territoire") plutôt que la date calendaire précise, sauf si la date exacte est juridiquement structurante (délai de recours) — dans ce cas la signaler à l'utilisateur et discuter du meilleur choix
- Lieux : généraliser (ville → "une ville du département de l'Isère", ou "préfecture de X" → "la préfecture compétente") sauf si le lieu est lui-même l'objet juridique du document (ex. compétence territoriale à documenter)

**Ne jamais anonymiser les références juridiques elles-mêmes** : articles de loi, numéros de jurisprudence publique (CE, CAA, TA), textes réglementaires. Ce ne sont pas des données personnelles.

## Étape 4 — Traitement selon le type de document

**Consultations/notes rédigées par l'utilisateur** : travail généralement plus simple, le texte est structuré et les mentions identifiantes sont repérables. Repasser sur l'ensemble du document une fois le premier passage fait pour vérifier qu'aucun alias n'a été oublié en cours de texte (erreur fréquente : le début est anonymisé, la fin garde le nom réel par relâchement).

**Pièces de dossier (courriers, décisions, justificatifs)** : plus dense en identifiants (en-têtes, signatures, tampons, références de service). Être particulièrement attentif :
- aux en-têtes et pieds de page (adresse de la préfecture, nom de l'agent signataire)
- aux références internes (numéro de courrier, code de service)
- au texte des décisions elles-mêmes qui cite souvent l'identité complète à plusieurs endroits (visa, motifs, dispositif)

Si le document source est un PDF scanné ou une image, utiliser le skill `pdf-reading` ou `file-reading` pour en extraire le contenu avant de travailler dessus.

## Étape 5 — Format de sortie

Demander à l'utilisateur s'il n'est pas précisé :
- **Texte modifié directement dans la conversation** (pour un texte court, ou une relecture rapide)
- **Document Word (.docx)** — utiliser le skill `docx` pour la génération. Deux variantes possibles :
  - Version finale propre
  - Version avec suivi de modifications Word (utile si l'utilisateur veut visualiser précisément ce qui a été retiré avant validation)
- **Tableau récapitulatif des remplacements** (alias ↔ élément original) — à ne produire **que si l'utilisateur le demande explicitement**, et à ne jamais inclure dans le document final destiné à être diffusé (ce tableau contient justement les données qu'on cherche à retirer ; il reste dans un fichier strictement séparé, à l'usage personnel de l'utilisateur pour sa table de correspondance en cas de pseudonymisation réversible)

## Étape 6 — Vérification finale

Avant de livrer le résultat :
1. Relire l'ensemble du document une seconde fois à la recherche d'identifiants oubliés
2. Vérifier la cohérence des alias (pas de mélange entre deux systèmes de désignation pour la même personne)
3. Vérifier qu'aucune référence juridique légitime n'a été anonymisée par erreur
4. Rappeler à l'utilisateur, en une phrase, que ce travail est un premier niveau de pseudonymisation/anonymisation et qu'une relecture finale par ses soins reste nécessaire avant toute diffusion, en particulier pour des données sensibles (statut migratoire, parcours de demande d'asile, situation de handicap, données de santé)

## Repère RGPD / AI Act

Le RGPD et le règlement européen sur l'IA (AI Act) sont complémentaires et cumulatifs : dès qu'un système d'IA traite des données personnelles, les obligations RGPD (base légale, information, droits, sécurité — art. 32 notamment) continuent de s'appliquer indépendamment du régime de risque de l'AI Act. Pour un usage professionnel comme celui de l'utilisateur (consultation d'un outil d'IA générative pour préparer ou vérifier un document), la question pertinente reste la conformité RGPD classique — l'anonymisation ou la pseudonymisation en amont de toute donnée personnelle avant de la transmettre à un outil d'IA est une mesure de sécurité recommandée, pas une formalité optionnelle.

## Ce que ce skill ne fait jamais

- Ne diffuse ni ne transmet lui-même un document anonymisé à un tiers
- Ne certifie jamais qu'un document est "anonymisé au sens RGPD" — seulement qu'un premier passage de retrait/remplacement des identifiants a été effectué
- Ne décide pas seul de la base légale ou de la nécessité d'anonymiser (cela reste un choix de l'utilisateur, notamment dans le cadre de son secret professionnel et de ses obligations vis-à-vis de sa structure ou de ses clients)
