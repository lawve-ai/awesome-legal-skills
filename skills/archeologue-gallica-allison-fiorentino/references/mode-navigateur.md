# Mode navigateur : interroger Gallica quand le script est bloqué

## Quand l'utiliser

- `gallica_client.py` renvoie une erreur dont le champ `"cause"` vaut
  `"cloudflare"`. Gallica est protégé par Cloudflare, qui refuse les requêtes
  venant des serveurs (centres de données) où tourne le script. Relancer le
  script ne sert à rien.
- Ou `"cause": "proxy"` et l'utilisateur ne peut pas autoriser le domaine
  (offre gratuite, ou réglage réservé à l'administrateur).

Dans ce mode, les mêmes services de Gallica (SRU, Issues, ContentSearch, ALTO,
Pagination, OAIRecord) sont appelés depuis un onglet du navigateur de
l'utilisateur : la requête part de sa connexion, et Cloudflare la laisse passer.

**Interdits.** Ne jamais chercher à contourner Cloudflare depuis le serveur
(autres en-têtes, cookies copiés, miroirs, proxys, services tiers). Ne jamais
résoudre soi-même une vérification « humaine » (CAPTCHA, case à cocher) : si
elle s'affiche, la montrer à l'utilisateur et le laisser faire.

## Étape 1 : trouver un navigateur

Regarder les outils présents dans la session (chargés ou différés) :

| Navigateur | Préfixe des outils | Skill à charger d'abord, s'il est listé |
|---|---|---|
| Navigateur intégré de l'application Claude pour ordinateur | `mcp__Claude_Browser__` ou `mcp__remote-devices__Claude_Browser__` | `built-in-browser` |
| Claude in Chrome | `mcp__claude-in-chrome__` | `chrome-browser` |

Suivre le navigateur préféré de l'utilisateur s'il en a un. Si aucun outil de
navigateur n'existe, ou si l'extension ne répond pas, dire en une phrase :
« Gallica bloque les requêtes de mon serveur ; pour continuer, ouvrez cette
conversation dans l'application Claude pour ordinateur (navigateur intégré) ou
activez Claude in Chrome, puis demandez-moi de réessayer avec le navigateur. »
Puis s'arrêter.

## Étape 2 : ouvrir un onglet sur Gallica

Ouvrir une page légère de Gallica (le service `explain` renvoie une erreur
500, ne pas l'utiliser) :

```
https://gallica.bnf.fr/SRU?operation=searchRetrieve&version=1.2&query=dc.title%20all%20%22droit%22&maximumRecords=1
```

Navigateur intégré : `preview_start` avec cette URL. Claude in Chrome :
`tabs_context_mcp`, `tabs_create_mcp`, puis `navigate`.

## Étape 3 : installer le module

Lire `scripts/gallica_navigateur.js` et passer **son contenu intégral** à
l'outil JavaScript du navigateur (`javascript_tool`, action
`javascript_exec`). Réponse attendue : « Module Gallica installé… ».

Le module vit dans la page : si l'onglet est rechargé ou quitte
gallica.bnf.fr, le réinstaller.

## Étape 4 : travailler

Chaque appel ultérieur à l'outil JavaScript utilise `window.GA`. Mêmes
commandes, mêmes paramètres et même JSON que le script :

| Script Python | Mode navigateur |
|---|---|
| `diagnostic` | `await GA.diagnostic()` |
| `recherche "mots" --champ titre --exact --type monographie --de 1890 --a 1939 --max 20 --tri date` | `await GA.recherche({mots: "...", champ: "titre", exact: true, type: "monographie", de: 1890, a: 1939, max: 20, tri: "date"})` |
| `periodique "titre"` | `await GA.periodique("titre")` |
| `annees <cb…>` | `await GA.annees("cb…")` |
| `fascicules <cb…> 1902` | `await GA.fascicules("cb…", 1902)` |
| `feuilleter <cb…> "mots" --de 1900 --a 1906` | `await GA.feuilleter("cb…", "mots", {de: 1900, a: 1906, max: 15})` |
| `chercher <bpt…> "mots"` | `await GA.chercher("bpt…", "mots", {page: 1})` |
| `texte <bpt…> --vue 12-15` | `await GA.texte("bpt…", "12-15")` |
| `pages <bpt…>` | `await GA.pages("bpt…", [12, 15])` (filtre facultatif sur les vues) |
| `notice <bpt…>` | `await GA.notice("bpt…")` |
| (CQL libre) | `await GA.cql('dc.creator all "Josserand"', {max: 30})` |

Plusieurs appels peuvent tenir dans une seule exécution. Renvoyer un
`JSON.stringify(...)` resserré (couper les longs textes OCR, ne garder que
les champs utiles) pour ne pas saturer la conversation.

En cas de problème, chaque fonction renvoie `{error, cause, fix}` :
- `limite_debit` : attendre 2 à 3 minutes (par exemple `sleep 120` dans le
  terminal du serveur), puis reprendre plus lentement ;
- `cloudflare` : afficher l'onglet à l'utilisateur ; s'il voit une
  vérification, il la valide lui-même, puis relancer ;
- `serveur` : panne côté Gallica, réessayer plus tard.

## Rythme

Gallica renvoie une erreur 429 (« trop de requêtes ») dès que les appels
s'enchaînent. Le module espace ses requêtes d'au moins 1,5 s et patiente seul
après un 429. Rester sobre : une quinzaine de requêtes par exécution au
maximum, `texte` sur quelques vues seulement, `pages` plutôt qu'une lecture de
chaque page pour trouver la pagination.

## Fin de travail

Fermer l'onglet ouvert pour la recherche, sauf si l'utilisateur veut le garder.
