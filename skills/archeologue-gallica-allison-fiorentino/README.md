# L'archéologue Gallica

**Version 2026-12-07** · Allison Fiorentino, Maître de Conférences HDR en droit privé, Université de Rouen Normandie (CUREJ, UR 4703) · Licence AGPL-3.0

Skill Claude de recherche dans les fonds juridiques anciens numérisés par la BNF (API publiques de Gallica, sans clé) : débats parlementaires du JO depuis 1871, doctrine d'origine (Sirey, Dalloz, RTD civ., thèses et traités du XIXe et du début du XXe siècle), jurisprudence ancienne (Bulletins civil et criminel, Recueil Lebon, Gazette des tribunaux), JO Lois et décrets 1881-2015.

Chaque résultat est localisé à la page imprimée, avec l'extrait océrisé et un lien pérenne (ark) vers le fac-similé.

## Exemples de demandes

- « Retrouve les débats de la loi de 1884 sur les syndicats professionnels. »
- « Que disait la doctrine sur l'abus de droit vers 1900 ? »
- « Trouve la note de Josserand sous tel arrêt. »
- « Quand l'expression "contrat de travail" apparaît-elle dans le Sirey ? »

## Contenu

| Fichier | Rôle |
|---|---|
| `SKILL.md` | Instructions pour Claude : workflows, règles de citation, conduite en cas d'erreur |
| `scripts/gallica_client.py` | Client Gallica en Python (bibliothèque standard seulement, sortie JSON) |
| `scripts/gallica_navigateur.js` | Le même client, à exécuter dans le navigateur quand Gallica bloque le script |
| `references/periodiques.md` | Catalogue des périodiques juridiques déjà identifiés dans Gallica |
| `references/mode-navigateur.md` | Procédure du mode navigateur, pas à pas |

## Installation et réglages

1. Importer l'archive .zip dans Claude, depuis la page des skills des paramètres.
2. Autoriser les domaines `gallica.bnf.fr` et `api.bnf.fr` dans Paramètres > Capacités (sur une offre Équipe ou Entreprise, c'est l'administrateur qui le fait).
3. **Recommandé :** utiliser l'application Claude pour ordinateur (qui comporte un navigateur intégré) ou activer l'extension Claude in Chrome. C'est désormais indispensable dans de nombreux cas, voir ci-dessous.

## Si vous obtenez une erreur 403 (Cloudflare)

Gallica est protégé par Cloudflare, qui refuse de plus en plus souvent les requêtes venant des serveurs sur lesquels Claude exécute le script, **même quand les domaines sont bien autorisés**. Le message d'erreur mentionne alors Cloudflare.

Depuis la version 2026-12-07, le skill s'en charge seul : il reconnaît ce blocage et poursuit la recherche dans votre navigateur (navigateur intégré de l'application Claude pour ordinateur, ou Claude in Chrome), que Cloudflare laisse passer. Si aucun navigateur n'est disponible, Claude vous indique quoi ouvrir. Vous pouvez aussi le demander vous-même : « réessaie avec le navigateur intégré ».

Le skill ne cherche jamais à déjouer Cloudflare depuis le serveur, et ne répond jamais lui-même à une vérification « humaine » : si l'une d'elles s'affiche, c'est à vous de la valider.

## Limites

- **Débit.** Gallica renvoie une erreur 429 quand les requêtes s'enchaînent trop vite. Le skill espace ses requêtes et patiente seul ; si le blocage persiste, il faut attendre deux ou trois minutes.
- **OCR.** Le texte océrisé des documents anciens contient des coquilles : toute citation doit être vérifiée sur l'image du fac-similé, dont le skill donne le lien.
- **Couverture.** Tout n'est pas numérisé (par exemple, Gallica n'offre que deux années de la RTD civ., 1902 et 1944). Une absence dans Gallica signifie « non numérisé », pas « inexistant ».
- **Droits.** Les documents anciens sont dans le domaine public ; le skill signale les documents en accès restreint et ne contourne aucune restriction.

## Historique des versions

### 2026-12-07
- **Mode navigateur** : quand Gallica bloque le serveur (403 Cloudflare), la recherche se poursuit dans le navigateur de l'utilisateur, avec les mêmes commandes et le même format de réponse (`scripts/gallica_navigateur.js`, `references/mode-navigateur.md`).
- **Diagnostic des erreurs** : le script distingue le blocage Cloudflare, le domaine non autorisé et la limite de débit, et donne pour chacun la bonne marche à suivre. Il ne relance plus inutilement en cas de blocage Cloudflare.
- **Nouvelle commande `diagnostic`** : une seule requête pour savoir si Gallica répond.
- **Limite de débit** : requêtes espacées d'au moins 1,5 seconde, attente automatique après une erreur 429.
- **Recherche d'expression exacte** : l'option `--exact` cherche désormais les mots adjacents. Auparavant, elle trouvait tous les mots dans n'importe quel ordre (par exemple 34 511 résultats pour « abus du droit » au lieu de 445).

### 2026-08-19
- Première publication.

## Avertissement

Ce skill est un outil de recherche documentaire. Ses résultats sont un point de départ et doivent être vérifiés sur les sources avant toute utilisation.
