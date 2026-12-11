# Connecter les trois serveurs MCP

## LibreJustice

Tous les outils de recherche jurisprudentielle et normative de base (`search_decisions`, `get_decision`, `search_legal_texts`, `get_legal_text`) sont servis par le serveur MCP distant LibreJustice — le skill ne fonctionne pas sans lui.

- Endpoint : `https://librejustice.fr/mcp`
- Transport : streamable HTTP
- Auth : OAuth 2.1, auto-détecté par le client. Le flux dans le navigateur crée un compte gratuit si l'utilisateur n'en a pas.

Dans Claude (claude.ai) : Personnaliser > Connecteurs > Ajouter un connecteur personnalisé, coller `https://librejustice.fr/mcp`, autoriser via OAuth.

Guide détaillé par client (claude.ai, ChatGPT, Le Chat, Perplexity, Claude Code, Codex, config JSON) : https://librejustice.fr/mcp-guide

## OpenLegi

- Site : https://www.openlegi.fr
- Ajouter comme connecteur (annuaire ou connecteur personnalisé selon disponibilité) depuis Personnaliser > Connecteurs.

## Moonlit (Legal Data Hunter)

- Endpoint : `https://mcp.moonlit.ai/mcp`
- Compte gratuit sur app.moonlit.ai — aucune carte requise, 100 appels/mois inclus au palier gratuit (500/mois à 39€, 1200/mois à 79€).
- Dans Claude : Personnaliser > Connecteurs > Ajouter un connecteur personnalisé, nommer « Moonlit », coller `https://mcp.moonlit.ai/mcp`, autoriser.
- Premier test suggéré : « Trouve le texte officiel de l'article 6 de l'AI Act européen » — la réponse doit citer CELEX 32024R1689 avec l'URL source chez l'éditeur.
- Compatible aussi avec ChatGPT, Microsoft 365 Copilot, Langdock, Le Chat, Perplexity, Claude Code, Cursor, VS Code.
