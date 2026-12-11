# Pièges observés — cas réels rencontrés

Chaque piège ci-dessous a été rencontré en testant les outils sur des questions réelles (accords bilatéraux, CEDH, historique du CESEDA, droit de la famille sénégalais). Le mécanisme est général ; les exemples sont les cas réels rencontrés.

## 1. La noyade dans le référentiel complet

« accord franco-algérien certificat de résidence », sans filtre : 111 917 résultats, les premiers étant des circulaires militaires sur les indemnités de « départ volontaire ». « certificat de résidence algérien dix ans » : 93 555 résultats, premier résultat un concours scolaire (« Dis-moi dix mots »). L'accord était pourtant bien dans le corpus depuis le début, avec ses 33 articles — accessible immédiatement avec `code: "Accord franco-algérien du 27 décembre 1968"` (23 résultats pertinents) ou `jurisdiction: "INTL"`.

**Règle** : une recherche descriptive sans filtre sur 2 millions d'articles classe les circulaires et arrêtés au-dessus de tout ; son `total` compte des correspondances OR et ne signifie rien. Nommer le texte (`code`) ou l'ordre juridique (`jurisdiction`) avant de lire un seul résultat — et traiter une liste de résultats qui change de sujet comme une requête non filtrée, jamais comme une absence.

## 2. Les noms usuels que le filtre `code` ne résout pas

`code: "Convention européenne des droits de l'homme"` échoue — et la suggestion la plus proche est une circulaire sans rapport. Le texte existe sous son nom officiel : « Convention de sauvegarde des droits de l'homme et des libertés fondamentales ». `ceseda` échoue sans suggestion utilisable ; le nom complet « code de l'entrée et du séjour des étrangers et du droit d'asile » fonctionne.

**Règle** : les filtres résolvent seulement les slugs et noms officiels. Les acronymes et noms usuels vont dans le texte de la requête (l'expansion d'alias les couvre là), jamais dans `code`. Pour trouver le slug : lire `facets.code` sur une requête censée toucher le texte, ou réutiliser un lien `/texte/` inline d'une décision qui le cite.

## 3. Les textes étrangers servis en un seul état non versionné

`code-de-la-famille-sen/40` retourne `etat: VIGUEUR` avec un `dateDebut` vide et aucune chronologie : le corpus ne détient qu'une version curatée de chaque texte étranger. Rien ne prévient si le pays a modifié le code après la curation.

**Règle** : pour le droit étranger, dater soi-même le texte (les références d'entrée en vigueur figurent généralement dans le texte ou le titre — « loi n° 61-55 du 23 juin 1961 »), vérifier la `source` (éditeur officiel vs agrégateur), et pour un point contesté préciser explicitement quelle version et quelle source ont été utilisées. Les textes français et UE, à l'inverse, portent leur chronologie complète — leur faire confiance sur `date`.

## 4. « Non trouvé » lu comme « n'a jamais existé »

Récupérer un article de traité à une date antérieure à l'avenant qui l'a introduit renvoie « law article or code not found ». La même forme d'erreur couvre un slug faux, une clé fausse, et une date hors de toute fenêtre de version.

**Règle** : sur un « non trouvé », rerequêter sans `date` (chronologie complète), puis envisager une renumérotation (piège suivant) ou une clé fausse, avant de conclure quoi que ce soit sur l'histoire de la règle.

## 5. L'angle mort de la renumérotation

CESEDA 2021 : L.313-11 (versions jusqu'à l'abrogation) et L.423-23 (en vigueur depuis le 26/08/2021) sont deux clés différentes avec deux chronologies différentes, toutes deux servies. Une recherche ou une récupération sur le seul numéro actuel manque toute version — et toute décision — vécue sous l'ancien numéro, et réciproquement.

**Règle** : à travers une recodification (CESEDA 2021, Code du travail 2008, Code de commerce 2000…), travailler systématiquement les deux numéros : récupérer les deux chronologies, et lancer les recherches de jurisprudence (`legal_article`) sous les deux clés.

## 6. Un article, plusieurs résultats

Les résultats classés peuvent lister le même article une fois par version (l'article 7 bis de l'accord franco-algérien est apparu deux fois). Compter les résultats surestime le corpus ; présenter les deux donne l'impression de deux dispositions distinctes.

**Règle** : dédupliquer par URL avant de compter ou de présenter.

## 7. La recherche par numéro exact sur OpenLegi

Chercher un numéro de pourvoi ou de requête avec `champ="ALL"` (paramètre par défaut) sur OpenLegi remonte du bruit — des numéros partageant seulement des chiffres proches avec le numéro visé.

**Règle** : utiliser `champ="NUM_AFFAIRE"` pour une recherche par numéro précise. Exception : ce filtrage n'est pas fonctionnel pour le fond CETAT (jurisprudence administrative) — y chercher le numéro directement dans `search` avec `champ="ALL"`.
