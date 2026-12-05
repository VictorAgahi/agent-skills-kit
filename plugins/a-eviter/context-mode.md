---
nom: context-mode
depot: https://github.com/mksglu/context-mode
licence: Elastic-2.0
commit: d4da3c7d7b8349c3ccbf08e163e6e280278954f5
installe: skills 3 (ctx-doctor, ctx-stats, ctx-upgrade), hooks (PreToolUse, PostToolUse, PostToolUseFailure, SessionStart, UserPromptSubmit), MCP (context-mode, node server.mjs local), commandes 0, agents 0, binaire aucun (bundles JS)
risques: PreToolUse sur Bash qui refuse curl/wget/commandes de build pour rediriger vers son bac a sable, hook a chaque prompt et apres chaque outil, licence non OSI
verifie: 2026-12-05
preuve: non verifie
verdict: a eviter
pourquoi: intercepte Bash en PreToolUse (refus et redirection) a cote de RTK et passe un hook sur chaque outil et chaque prompt, sous licence Elastic 2.0 non libre.
---
## Detail
Fichiers lus (gh api, commit epingle du 2026-12-05, depot actif, environ 35 000 etoiles) : LICENSE (Elastic License 2.0), .claude-plugin/plugin.json (v2.2.7), plugins/claude-code/.claude-plugin/plugin.json, plugins/claude-code/hooks/claude-code.json, plugins/claude-code/hook.mjs (bundle minifie de 168 837 octets, parcouru par grep).

- Hooks Claude Code : PreToolUse matcher ^(Bash|PowerShell|Read|Grep|WebFetch|Write|Edit|NotebookEdit|mcp__...ctx_.*)$ ; PostToolUse sur les memes outils plus mcp__.* ; SessionStart et UserPromptSubmit sans matcher ; tous lancent `node hook.mjs`.
- hook.mjs : renvoie permissionDecision "deny" avec une raison pour curl/wget, appels HTTP inline et commandes de build ("This build command"), pour pousser vers ses outils MCP ctx_* ; aucun "updatedInput" trouve, donc refus plutot que reecriture, mais c'est bien un second intercepteur de Bash a cote de RTK.
- Reseau : seules URL trouvees dans hook.mjs = github.com et nodejs.org ; serveur MCP local (server.mjs, 2,2 Mo) non audite. Pas de telemetrie trouvee dans hook.mjs.
- Gains annonces par l'auteur (reduction du contexte consomme par les sorties d'outils) : annonce d'editeur, non verifies.

Recouvrement : RTK fait deja la reduction des sorties Bash ; la recherche FTS5 recoupe grep.

## Non verifie
- Taille de ce qui est injecte par SessionStart et UserPromptSubmit.
- Comportement du serveur MCP (2,2 Mo minifie) : reseau, ecritures hors projet.
- Gains revendiques.
