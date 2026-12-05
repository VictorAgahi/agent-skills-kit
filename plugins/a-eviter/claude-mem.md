---
nom: claude-mem
depot: https://github.com/thedotmack/claude-mem
licence: Apache-2.0
commit: b1887292f0eb8026d74f7c23f32c1ca879291e70
installe: skills non comptes, hooks (Setup, SessionStart x3, UserPromptSubmit, PreToolUse Read|Bash|Grep|Glob, PostToolUse *, PostToolUseFailure *, Stop, SubagentStop, SessionEnd, plus un module de fonction), MCP (mcp-search, stdio local), commandes non comptees, agents non comptes, binaire claude-mem (worker local)
risques: compression de chaque tour par appel LLM (Claude Agent SDK), hook sur chaque outil, PreToolUse sur Bash, telemetrie PostHog activee par defaut (desactivable), worker et base hors projet
verifie: 2026-12-05
preuve: non verifie
verdict: a eviter
pourquoi: chaque tour declenche une compression par un modele et chaque appel d'outil un hook, avec telemetrie active par defaut, pour une couche de memoire externe dont le benefice sur grep/BM25 n'est pas demontre.
---
## Detail
Fichiers lus (gh api, commit epingle, dernier commit 2026-12-05, depot non archive, environ 122 000 etoiles) : .claude-plugin/plugin.json (v17.2.4), plugin/hooks/hooks.json, plugin/.mcp.json, package.json, docs/public/telemetry.mdx, arborescence src/.

- Hooks : PostToolUse et PostToolUseFailure matcher "*" -> `claude-mem hook claude-code observation` (async) ; Stop -> `summarize` (async) ; UserPromptSubmit -> `session-init` ; SessionStart -> `claude-mem start` (worker) et `context` (injection de contexte au demarrage, taille non mesuree) ; PreToolUse sur Read|Bash|Grep|Glob -> `file-context` (ajoute du contexte ; aucune reecriture de commande verifiee, mais second hook sur Bash a cote de RTK).
- Appels LLM : package.json embarque @anthropic-ai/claude-agent-sdk ; src/sdk/prompts.ts, src/cli/handlers/summarize.ts ; la doc telemetrie decrit "every compression in a session" (evenement observer_turn_rollup), soit une compression par tour.
- Telemetrie : PostHog, "on by default (opt-out)", UUID d'installation aleatoire, liste blanche de champs ; desactivation `npx claude-mem telemetry disable` ou DO_NOT_TRACK=1.
- Reseau/local : worker local (express, bullmq, ioredis, pg inlines selon la note du package.json), embeddings locaux @huggingface/transformers ; donnees dans ~/.claude-mem (non verifie precisement).
- Le Setup lance un script shell qui parcourt ~/.nvm et le cache des plugins pour trouver node.

Etude (preprint, citee par l'appelant, non relue ici) : arXiv 2507.05257 rapporte que des couches de memoire externe ne battent pas BM25/grep.
Recouvrement : CLAUDE.md, la memoire integree de Claude Code et /resume ; dans la bibliotheque, handoff et okf-bundle.

## Non verifie
- Nombre de skills, commandes et agents ; taille de l'injection SessionStart.
- Cout en tokens reel de la compression par tour (modele utilise, taille des prompts).
- Emplacement exact des donnees ecrites hors projet.
