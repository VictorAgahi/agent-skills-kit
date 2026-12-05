---
nom: sentry
depot: https://github.com/getsentry/plugin-claude
licence: MIT (plugin) ; serveur getsentry/sentry-mcp sous FSL-1.1 (Apache 2.0 future)
commit: d2388177a1d6b2726d55befcb829908bda149ed8
installe: skills 8, hooks aucun, MCP sentry (distant https://mcp.sentry.dev/mcp, OAuth), commandes 0, agents 0
risques: MCP distant avec outils d'ecriture (creer projets, alertes, moniteurs, DSN), certains outils de recherche appellent un LLM cote Sentry, nombre d'outils eleve
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Pertinent seulement pour un projet qui utilise Sentry ; pas de hook, mais un MCP large et 8 skills a ajouter au budget de 12.
---
## Detail
Le marketplace officiel Anthropic epingle 73e53541d7af21672e27428c7067f4264b8a3d65 (non lu) ; fiche faite sur HEAD (2026-12-01). 4 etoiles, mais depot de l'editeur.
plugin.json : mcpServers.sentry type http, url https://mcp.sentry.dev/mcp?utm_source=plugin (parametre de suivi de source).
Skills : 8 (get-started, instrument, debug-issue, fix-stack-traces, create-alert, setup-releases, otel-exporter-setup, snapshots-cocoa), SKILL.md 77 282 caracteres, frontmatter 3 513 caracteres (majorant, mesure locale), environ 900 tokens fixes (estimation chars/4).
Outils MCP : au moins ~69 fichiers d'outils dans packages/mcp-core/src/tools/catalog de sentry-mcp (commit 7bb907d6f3c5027798f55b5b87694daab04f414f), liste tronquee ; le nombre expose par defaut depend de exposure.ts/surfaces.ts, non verifie. search-issues importe un `searchIssuesAgent` : traduction en langage naturel par un LLM cote serveur ; analyze-issue-with-seer appelle l'IA Seer.
Recouvrement : gha-security-review (getsentry) n'est pas un doublon. Le depot getsentry/sentry-for-claude n'a pas de forme plugin (.claude-plugin absent).
Usage sur : organisation Sentry de dev, OAuth avec le role le plus faible possible.
Source lue : .claude-plugin/plugin.json, LICENSE, git ls-files (aucun hooks.json ni .mcp.json), SKILL.md (taille), arbre de sentry-mcp et search-issues/index.ts (grep), LICENSE.md de sentry-mcp.
## Non verifie
Nombre exact d'outils exposes, portee OAuth, fournisseur du LLM cote serveur.
