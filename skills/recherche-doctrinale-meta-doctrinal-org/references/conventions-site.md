# Conventions de nommage — meta-doctrinal.org

## Construction des slugs d'URL

Les slugs des fiches sont dérivés du titre complet de l'ouvrage :

- Tous les mots du titre sont repris, y compris les mots courts ("de", "la", "des", "et", "du"...) — aucune troncature.
- Les apostrophes sont converties en tiret `-` (jamais supprimées).
- Le texte est mis en minuscules, les accents sont retirés, les espaces deviennent des tirets.

Exemples :
- "JurisClasseur Civil Code" → `jurisclasseur-civil-code`
- "Le Lamy Droit de l'IA" → `le-lamy-droit-de-l-ia`
- "Répertoire de droit commercial" → `repertoire-de-droit-commercial`
- "Bulletin de pratique et de droit de l'asile (BPDA)" → `bulletin-de-pratique-et-de-droit-de-lasile-bpda`

Cette règle permet de reconstruire une URL probable pour tester avec `web_fetch`, mais elle n'est pas garantie à 100 % (renommages possibles) — toujours privilégier la recherche `site:` en premier.

## Éditeurs couverts (Annuaire des encyclopédies)

- **LexisNexis** — JurisClasseurs (ex. JCl. Civil Code, JCl. Pénal Code, JCl. Sociétés Traité)
- **Lamy Liaisons** — collection "Le Lamy" (ex. Le Lamy Droit du dirigeant, Le Lamy Sociétés commerciales)
- **Lefebvre Dalloz / Éditions Francis Lefebvre (EFL)** — Répertoires Dalloz, Mémentos
- **Éditions Législatives** — Elnet
- **Lextenso** — dont Encyclopédie Bourse, Encyclopédie Sociétés (ex-Dictionnaire Joly)
- **Lexbase**
- **Berger-Levrault** — droit public/collectivités territoriales

## Éditeurs / maisons couverts (Annuaire des revues)

Les mêmes grands groupes (Dalloz, LexisNexis, Lamy Liaisons, Lextenso...) publient aussi des revues référencées dans l'Annuaire des revues, base séparée à l'URL `/annuaire-des-revues/`. Ne pas confondre les deux bases : une même maison d'édition peut avoir une fiche "encyclopédie" et une fiche "revue" pour des produits différents (ex. Dalloz : Répertoires en encyclopédies, Recueil Dalloz en revue).

## Pages d'index

- `https://meta-doctrinal.org/annuaire-des-encyclopedies` — vue Notion paginée, ~280 fiches actives
- `https://meta-doctrinal.org/annuaire-des-revues` — vue Notion paginée, 300+ fiches
- `https://meta-doctrinal.org` — page d'accueil, liens de navigation vers les deux annuaires et le Centre de ressources

## Ce qui n'est PAS couvert par ce skill

- Annuaire des codes (base distincte, structure différente : Résumé / Direction scientifique et auteurs / Sources, une fiche par combinaison code × éditeur)
- Centre de ressources (guides pratiques sur les bases de données et IA juridiques, pas des fiches de revues/encyclopédies)
- Blog (actualité éditoriale, entretiens)
