---
nom: context7
depot: https://github.com/upstash/context7
licence: MIT
commit: 864b5aaa70c18658aa052de12e7d19ef9ba49cc4
installe: skills 0 (plugin Claude), hooks 0, MCP (context7, HTTP distant https://mcp.context7.com/mcp), commandes 0, agents 0, binaire aucun
risques: chaque requete (nom de bibliotheque et sujet) part vers un service tiers Upstash ; pas de hook ; pas d'appel a chaque tour
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: documentation de bibliotheque a jour a la demande, sans hook ni code local, mais les questions partent vers un service tiers dont l'index n'est pas dans le depot.
---
## Detail
Fichiers lus (gh api, commit du 2026-12-04, non archive, environ 66 000 etoiles) : plugins/claude/context7/.claude-plugin/plugin.json (v1.0.4, MIT), plugins/claude/context7/.mcp.json, liste des fichiers du depot.

- Le plugin Claude ne contient que deux fichiers utiles : plugin.json et .mcp.json `{"type":"http","url":"https://mcp.context7.com/mcp?client=claude-code-plugin"}`. Aucun hook, aucun skill, aucune commande dans plugins/claude/context7/.
- Le depot contient aussi des skills (skills/context7-mcp, find-docs, context7-cli) non inclus dans le plugin Claude.
- Pas de npx sans version cote plugin (serveur distant). Sans cle API : limites de debit cote service (selon la doc, non verifie).
- Cout fixe : definitions des outils MCP chargees en contexte (taille non mesuree) ; avec la recherche d'outils differee de Claude Code, ce cout peut etre reporte (non verifie ici).

Recouvrement : WebFetch et WebSearch integres, et le serveur MCP Claude Docs pour la doc Anthropic.
Gains annonces (moins d'API hallucinees) : annonce d'editeur, non verifies.

## Non verifie
- Politique de retention des requetes cote Upstash.
- Taille des definitions d'outils.
- Qualite et fraicheur reelles de l'index.
