# Connecter les trois serveurs MCP

## LibreJustice

Tous les outils de recherche jurisprudentielle et normative de base (`search_decisions`, `get_decision`, `search_legal_texts`, `get_legal_text`) sont servis par le serveur MCP distant LibreJustice — le skill ne fonctionne pas sans lui.

- Endpoint : `https://librejustice.fr/mcp`
- Transport : streamable HTTP
- Auth : OAuth 2.1, auto-détecté par le client. Le flux dans le navigateur crée un compte gratuit si l'utilisateur n'en a pas.

Dans les paramètres MCP du client compatible : ajouter `https://librejustice.fr/mcp` et suivre le flux d’authentification proposé, le cas échéant.

Guide de configuration des différents clients : https://librejustice.fr/mcp-guide

## OpenLegi

- Site : https://www.openlegi.fr
- Ajouter comme connecteur (annuaire ou connecteur personnalisé selon disponibilité) depuis Personnaliser > Connecteurs.

## Moonlit (Legal Data Hunter)

- Endpoint : `https://mcp.moonlit.ai/mcp`
- Compte gratuit sur app.moonlit.ai — aucune carte requise, 100 appels/mois inclus au palier gratuit (500/mois à 39€, 1200/mois à 79€).
- Dans les paramètres MCP du client compatible : ajouter le serveur « Moonlit » à l’adresse `https://mcp.moonlit.ai/mcp`, puis suivre le flux d’authentification proposé.
- Premier test suggéré : « Trouve le texte officiel de l'article 6 de l'AI Act européen » — la réponse doit citer CELEX 32024R1689 avec l'URL source chez l'éditeur.
- La compatibilité effective dépend des capacités MCP et des autorisations propres à chaque client.
