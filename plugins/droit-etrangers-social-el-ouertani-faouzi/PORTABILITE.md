# Portabilité et sécurité

Le répertoire `skills/` contient des compétences réutilisables dans les clients qui prennent en charge le format SKILL.md. Le répertoire `agents/` est une extension propre à certains clients; son chargement n’est pas garanti ailleurs.

## Connexions

`.mcp.json` fournit des points d’accès publics sans secret. L’activation réelle des serveurs, leurs outils et l’authentification doivent être validés dans le client. OpenLegi et LibreJustice peuvent nécessiter une configuration spécifique selon le client. Moonlit est facultatif. SMARTLAWYER n’est pas activé par défaut: ne jamais placer une clé API dans un fichier publié ou une URL committée.

## Vérifications

Les tests `evals/cases.json` sont des scénarios de recette à exécuter avec un modèle et des connecteurs actifs; leur présence ne signifie pas que les réponses ont été validées. Aucune connexion distante n’a été testée pendant cette correction.
