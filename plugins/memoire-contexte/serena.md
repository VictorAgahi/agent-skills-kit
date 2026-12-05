---
nom: serena
depot: https://github.com/oraios/serena
licence: GPL-3.0-or-later AND MIT
commit: ea2578fd3a9e4c6e4ecd6ecabca5b303a5621950
installe: skills 0, hooks 0 par defaut (serena-hooks optionnels a ajouter a la main), MCP (serena, stdio local via `serena start-mcp-server`), commandes 0, agents 0, binaire serena (Python) et serveurs de langage
risques: tableau de bord web local actif par defaut (web_dashboard: True), telechargement de serveurs de langage, ecriture dans ~/.serena, comptage de tokens via l'API Anthropic seulement si configure
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: navigation et edition par symboles (LSP) utiles sur une grosse base de code typee, mais sans hook ni gain mesure, et avec un cout fixe de definitions d'outils MCP non chiffre.
---
## Detail
Fichiers lus (gh api, commit du 2026-12-04, non archive, environ 32 000 etoiles) : LICENSE ("SolidLSP under the MIT License and the Serena application under GPL-3.0-or-later"), src/serena/hooks.py, src/serena/analytics.py, docs/02-usage/030_clients.md, src/serena/resources/serena_config.template.yml.

- Pas de plugin Claude Code dans le depot : installation par `claude mcp add --scope user serena -- serena start-mcp-server --context claude-code --project-from-cwd` (docs/02-usage/030_clients.md, lignes 115-122). Contexte dedie src/serena/resources/config/contexts/claude-code.yml.
- Hooks optionnels (hooks.py) : PreToolUseRemindAboutSymbolicToolsHook (rappel par additionalContext), PreToolUseAutoApproveSerenaHook (permissionDecision pour ses propres outils), SessionStartActivateProjectHook (injection au demarrage), PostToolUse reset de compteur. A ajouter a la main dans settings.json ; aucun ne reecrit Bash.
- analytics.py : estimateurs de tokens locaux (tiktoken) ou via `anthropic.messages.count_tokens` (AnthropicTokenCount, cle API requise) ; utilise pour les statistiques du tableau de bord, pas de telemetrie distante trouvee.
- serena_config.template.yml : `web_dashboard: True` (serveur web local), ouverture au lancement configurable.
- GPL-3.0 : sans effet pour un usage local comme serveur MCP, a noter pour une redistribution.

Recouvrement : les plugins LSP officiels (swift-lsp, rust-analyzer-lsp deja installes ici) donnent l'outil LSP integre de Claude Code ; Serena ajoute edition par symbole et memoires de projet. Les memoires recoupent CLAUDE.md.
Gains annonces par l'auteur (moins de tokens par lecture ciblee) : annonce d'editeur, non verifies.

## Non verifie
- Nombre d'outils MCP exposes et taille de leurs definitions dans le contexte du contexte claude-code.
- Toute telemetrie hors analytics.py (pas de recherche exhaustive du code).
- Gain en tokens ou en tours par rapport a grep et a l'outil LSP integre.
