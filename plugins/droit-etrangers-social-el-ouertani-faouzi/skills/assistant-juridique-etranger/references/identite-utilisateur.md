# Identité de l'utilisateur — configuration

Ce plugin ne contient **aucun nom, aucune signature, aucune affiliation par défaut**. Les documents produits (bulletins, consultations, RAPO, fiches, en-têtes) portent le nom et la qualité de la personne qui utilise le plugin, jamais un nom codé en dur dans les skills.

## Comment ça fonctionne

Au premier document produit dans une conversation nécessitant une identification (en-tête, signature), le skill concerné (`bulletin-docx`, `recherche-jurisprudence`, `handi-droits`, etc.) demande à l'utilisateur, une seule fois par conversation sauf changement explicite :
- Son nom et sa qualité (ex. « Jeanne Dupont, avocate au barreau de Lyon », « Amadou Diallo, juriste associatif »).
- Le cas échéant, une affiliation organisationnelle à mentionner (cabinet, association) — jamais ajoutée d'initiative sans que l'utilisateur l'ait indiquée.

Une fois cette information donnée, elle s'applique à tous les documents produits dans la conversation, sans redemander à chaque fois — sauf si l'utilisateur en indique une différente en cours de route.

## Absence de signature

Conformément au principe du skill `bulletin-docx` : la signature reste **optionnelle**. Si l'utilisateur demande explicitement de ne pas inclure de nom ou de signature (« sans signature », « document anonyme », « pas de nom »), aucune identification n'est ajoutée au document — ni le nom donné en début de conversation, ni aucun nom par défaut. Cette instruction s'applique à tous les documents suivants de la même conversation jusqu'à nouvel ordre.

## Ce que ce plugin ne fait jamais

- Ne jamais utiliser le nom de l'auteur du plugin (mentionné dans `plugin.json` et le `README.md` comme auteur du plugin lui-même) sur un document produit pour un utilisateur — ce nom identifie qui a écrit le plugin, pas qui l'utilise.
- Ne jamais inventer ou présumer une qualité professionnelle (avocat, juriste, etc.) non indiquée par l'utilisateur.
- Ne jamais ajouter une affiliation organisationnelle non explicitement fournie.
