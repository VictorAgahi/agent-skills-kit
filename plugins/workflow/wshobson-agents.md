---
nom: wshobson-agents
depot: https://github.com/wshobson/agents
licence: MIT
commit: e66c24f24d475dff3d34cc3042038b4003ced44e
installe: marketplace de 91 plugins (199 agents, 185 skills, 103 commandes au total) ; hooks seulement dans 2 plugins (protect-mcp, review-agent-governance : PreToolUse et PostToolUse matcher .*) ; MCP 0 trouve ; binaire aucun
risques: selon le plugin choisi ; les deux plugins a hooks passent sur chaque appel d'outil et lancent `npx protect-mcp@0.32.5` (version epinglee) ; le reste est du Markdown
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: catalogue ou piocher un plugin precis (agents et skills en Markdown, sans hook pour 89 sur 91), mais l'installer en bloc ou en gros paquets depasserait vite le plafond de skills et ferait doublon avec la bibliotheque.
---
## Detail
Fichiers lus (gh api, commit du 2026-12-02, non archive, environ 43 000 etoiles) : .claude-plugin/marketplace.json (nom "claude-code-workflows", v1.7.1), plugins/protect-mcp/hooks/hooks.json, plugins/protect-mcp/hooks/evaluate.sh, arborescence complete avec comptage.

- Comptage sur l'arborescence : 91 plugin.json sous plugins/, 199 fichiers d'agents, 185 SKILL.md, 103 commandes.
- Seuls protect-mcp et review-agent-governance ont des hooks : PreToolUse ".*" -> evaluate.sh (politique Cedar, `npx protect-mcp@0.32.5 evaluate`, refus en cas d'echec : fail-closed seulement si une politique existe), PostToolUse ".*" -> sign.sh (signature des appels). Cout : un processus npx par appel d'outil, non mesure. Ne reecrit pas Bash.
- 2 plugins ont une source externe dans marketplace.json (objet "source" non local), non audites.
- Qualite heterogene d'un plugin a l'autre : non evaluee plugin par plugin.

Recouvrement : nombreux agents generalistes (revue, debogage, architecture) en doublon avec /review, /code-review, /security-review integres et les skills de la bibliotheque.

## Non verifie
- Contenu et qualite des 91 plugins individuellement.
- Les 2 plugins a source externe.
- sign.sh lu seulement via sa taille (3 458 octets).
