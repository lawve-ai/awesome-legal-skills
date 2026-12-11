---
name: univ-droit-docteurs
description: Recherche de fiches individuelles dans l'annuaire "Docteurs en droit" du Portail Universitaire du Droit (univ-droit.fr/annuaire-des-docteurs-en-droit). Utiliser ce skill dès que l'utilisateur demande de chercher, vérifier ou retrouver un docteur en droit (titulaire d'un doctorat, non enseignant-chercheur en poste) sur univ-droit.fr, que ce soit pour trouver le sujet et la date de sa thèse, son directeur de thèse, son établissement, sa bibliographie, ou pour vérifier l'orthographe d'un nom, même si l'URL exacte de la fiche n'est pas connue à l'avance.
---

# Recherche dans l'annuaire des docteurs en droit (univ-droit.fr)

## Ce qu'il faut savoir avant de commencer

Le moteur de recherche interne de la page `/annuaire-des-docteurs-en-droit` (le champ "Nom / Prénom" et ses filtres) fonctionne **en JavaScript côté client** : il n'existe pas de paramètre d'URL du type `?q=nom` qui fonctionne pour interroger la liste, `web_fetch` renvoie systématiquement la page de filtres vide. **Ne jamais essayer de deviner ou de fabriquer une URL de recherche filtrée** — cela ne marche pas et fait perdre du temps.

En revanche, **chaque fiche individuelle est une page statique indexée par Google**, et assez riche : établissement/faculté de rattachement, sujet et date de la thèse avec directeur de thèse, résumé de thèse, bibliographie (articles, ouvrages, contributions), et parfois participations à des colloques ou journées d'étude. C'est cette fiche qu'il faut atteindre.

## Méthode

1. **Chercher la fiche via `web_search`**, jamais via le formulaire du site. Requête efficace :
   `site:univ-droit.fr/annuaire-des-docteurs-en-droit <Prénom Nom>`
   Ajouter un mot-clé de discipline ou l'année de soutenance si le nom est courant.

2. **Repérer la bonne URL dans les résultats.** Le motif est :
   `https://univ-droit.fr/annuaire-des-docteurs-en-droit/{id}-{slug-du-nom}`
   Le slug final n'est pas toujours présent : peu importe, prendre l'URL exacte renvoyée par la recherche, ne pas la reconstruire à la main.

3. **Récupérer la fiche avec `web_fetch`** sur cette URL exacte.

4. **Si le premier essai ne trouve rien ou est ambigu** (homonymes, plusieurs docteurs du même nom) :
   - Relancer `web_search` en ajoutant l'université de soutenance, l'année de thèse ou la discipline connue.
   - Si la personne est peut-être un enseignant-chercheur en poste (professeur, MCF...) plutôt qu'un docteur non enseignant-chercheur, le signaler — cette fiche relève alors de l'annuaire des enseignants-chercheurs, distinct de celui-ci.
   - Si toujours infructueux, l'indiquer clairement plutôt que de proposer une fiche incertaine : le site ne peut pas être interrogé directement, donc l'absence de résultat Google ne garantit pas l'absence de fiche, mais aucune fiche n'a pu être localisée par ce biais.

## Ce qu'on peut extraire d'une fiche individuelle

Une fiche `/annuaire-des-docteurs-en-droit/...` type contient :
- Nom, statut, université et faculté de rattachement
- Thèse : intitulé, date et lieu de soutenance, directeur de thèse, résumé
- Bibliographie éventuelle : articles, ouvrages, contributions à des colloques
- Participations à des manifestations scientifiques (colloques, journées d'étude), le cas échéant

C'est une source fiable pour confirmer l'orthographe exacte d'un nom, le sujet et la date de sa thèse, son directeur de thèse, ou son université.

## Limites à signaler si pertinent

- Impossible de lister exhaustivement "tous les docteurs en droit public soutenus à Rennes en 2020" par ex. — la recherche à facettes n'est pas accessible en dehors du navigateur. Seule la recherche par nom (via Google) fonctionne de façon fiable.
- L'inscription à cet annuaire est volontaire et réservée dans un premier temps aux docteurs qualifiés aux fonctions de maître de conférences : beaucoup de docteurs en droit n'y figurent donc pas du tout (absence de résultat ≠ preuve que la personne n'a pas soutenu de doctorat en droit).
- Les fiches ne sont pas forcément à jour si la personne a depuis obtenu un poste d'enseignant-chercheur (elle peut alors avoir une fiche plus complète dans l'annuaire des enseignants-chercheurs).
