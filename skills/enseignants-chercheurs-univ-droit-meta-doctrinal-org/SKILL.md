---
name: univ-droit-enseignants-chercheurs
description: Recherche de fiches individuelles dans l'annuaire "Enseignants-chercheurs" du Portail Universitaire du Droit (univ-droit.fr/universitaires). Utiliser ce skill dès que l'utilisateur demande de chercher, vérifier ou retrouver un enseignant-chercheur — professeur, professeur junior, maître de conférences, PRAG, directeur/chargé de recherche, professeur associé — sur univ-droit.fr, que ce soit pour trouver sa fonction, son université de rattachement, sa bibliographie, son laboratoire, ou pour vérifier l'orthographe d'un nom, même si l'URL exacte de la fiche n'est pas connue à l'avance.
---

# Recherche dans l'annuaire des enseignants-chercheurs (univ-droit.fr)

## Ce qu'il faut savoir avant de commencer

Le moteur de recherche interne de la page `/universitaires` (le champ "Nom / Prénom" et les filtres à facettes : sections CNU, statut, établissement, spécialités, fonctions) fonctionne **en JavaScript côté client** : il n'existe pas de paramètre d'URL du type `?q=nom` qui fonctionne pour interroger la liste, `web_fetch` renvoie systématiquement la page de filtres vide. **Ne jamais essayer de deviner ou de fabriquer une URL de recherche filtrée** — cela ne marche pas et fait perdre du temps.

En revanche, **chaque fiche individuelle est une page statique indexée par Google**, et très riche : fonction, statut, université/faculté de rattachement, laboratoire, identifiants externes (IdRef, HAL, theses.fr, ScanR), bibliographie complète classée par type de publication (thèse, ouvrages, direction d'ouvrage, chapitres, articles...), encadrement doctoral, responsabilités. C'est cette fiche qu'il faut atteindre.

## Méthode

1. **Chercher la fiche via `web_search`**, jamais via le formulaire du site. Requête efficace :
   `site:univ-droit.fr/universitaires <Prénom Nom>`
   Ajouter un mot-clé de discipline si le nom est courant (ex. `site:univ-droit.fr/universitaires Jean Martin droit civil`).

2. **Repérer la bonne URL dans les résultats.** Le motif est :
   `https://univ-droit.fr/universitaires/{id}-{slug-du-nom}`
   Le slug final n'est pas toujours présent (certaines fiches anciennes n'ont que l'ID numérique, ex. `universitaires/11114`) : peu importe, prendre l'URL exacte renvoyée par la recherche, ne pas la reconstruire à la main.

3. **Récupérer la fiche avec `web_fetch`** sur cette URL exacte.

4. **Si le premier essai ne trouve rien ou est ambigu** (homonymes, plusieurs universitaires du même nom) :
   - Relancer `web_search` en ajoutant l'université, la discipline ou la spécialité connue (ex. "droit international privé", "Paris 1", "professeur émérite").
   - Si la personne est peut-être un docteur en droit non enseignant-chercheur plutôt qu'un enseignant-chercheur en poste, le signaler — cette fiche relève alors de l'annuaire des docteurs en droit, distinct de celui-ci.
   - Si toujours infructueux, l'indiquer clairement plutôt que de proposer une fiche incertaine : le site ne peut pas être interrogé directement, donc l'absence de résultat Google ne garantit pas l'absence de fiche, mais aucune fiche n'a pu être localisée par ce biais.

## Ce qu'on peut extraire d'une fiche individuelle

Une fiche `/universitaires/...` type contient, dans cet ordre :
- Nom, statut/fonction (Professeur, Professeur honoraire, MCF...) et section CNU / discipline
- Université et faculté de rattachement, éventuellement laboratoire de recherche avec lien
- Identifiants externes : IdRef, ScanR, Thèses.fr, HAL
- Actualités scientifiques récentes (parutions, colloques)
- Responsabilités administratives, scientifiques et pédagogiques
- **Publications scientifiques**, classées par sous-catégories : Thèse, Ouvrages, Direction d'ouvrage, Contributions à un ouvrage, Chapitres d'ouvrage, Préfaces/Postfaces, Articles, Codes annotés, Communications
- Encadrement doctoral : thèses dirigées (en cours / soutenues), et le cas échéant participations à des jurys (rapporteur, président, membre)

C'est une source fiable pour confirmer l'orthographe exacte d'un nom, la fonction actuelle d'une personne, son université de rattachement, ou pour retrouver sa bibliographie complète.

## Limites à signaler si pertinent

- Impossible de lister exhaustivement "tous les MCF en droit des sociétés à Lyon 3" par ex. — la recherche à facettes n'est pas accessible en dehors du navigateur. Seule la recherche par nom (via Google) fonctionne de façon fiable.
- Les fiches ne sont pas forcément à jour (ex. statut "Professeur honoraire" pour quelqu'un qui vient de partir à la retraite, ou fiche d'un chercheur décédé encore en ligne).
- Certains enseignants-chercheurs n'ont pas de fiche du tout sur le portail (absence de résultat ≠ preuve que la personne n'existe pas ou n'est pas universitaire).
- Cet annuaire ne couvre pas les docteurs en droit non enseignants-chercheurs, qui relèvent d'un autre annuaire (univ-droit.fr/annuaire-des-docteurs-en-droit).
