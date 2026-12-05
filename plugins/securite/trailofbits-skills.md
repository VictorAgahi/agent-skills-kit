---
nom: trailofbits-skills
depot: https://github.com/trailofbits/skills
licence: CC-BY-SA-4.0
commit: 149d7b21f4067765b82e67029730b42d228ef4b4
installe: marketplace de 47 plugins ; par plugin choisi : skills 1 a 3, aucun hook ni MCP pour static-analysis, differential-review, sharp-edges, supply-chain-risk-auditor
risques: plugins a choisir un par un ; gh-cli et modern-python posent des shims PATH et un hook PreToolUse Bash, fp-check un hook prompt (LLM) a chaque Stop, zeroize-audit lance uvx depuis git sans version
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Bon contenu d'audit sans hook dans les plugins cibles, mais la marketplace melange des plugins a hooks intrusifs : installer a l'unite, jamais en bloc.
---
## Detail
Plugins qui valent le coup (aucun hook, aucun MCP, lus) :
- static-analysis : 3 skills (semgrep, codeql, sarif-parsing), 51 123 caracteres de SKILL.md charges a la demande, frontmatter 2 185 caracteres (majorant, mesure locale). Les commandes semgrep des skills passent `--metrics=off` (grep dans le depot).
- differential-review : 1 skill, 7 339 caracteres, frontmatter 559 (mesure locale), plus commande et agent.
- supply-chain-risk-auditor : 1 skill, 6 963 caracteres, frontmatter 455 (mesure locale). sharp-edges (11 812 / 439) et insecure-defaults (commandes seulement, 0 skill) en second choix.

A ne pas installer :
- gh-cli : SessionStart pose des shims PATH (gh) via CLAUDE_ENV_FILE, PreToolUse sur WebFetch/MCP fetch et sur Bash (intercept-github-curl.sh). Le hook Bash ne fait que refuser (permissionDecision deny, aucun updatedInput trouve par grep), donc ce n'est pas un second reecrivain, mais il s'ajoute a RTK sur PreToolUse Bash et le shim gh change le PATH ; SessionEnd supprime des clones.
- modern-python : shims PATH pour python, pip, pipx, uv au demarrage.
- fp-check : hooks de type prompt sur Stop et SubagentStop (matcher *) : un appel LLM a chaque fin de tour, meme hors fp-check (il repond ok:true mais l'appel a lieu).
- zeroize-audit : .mcp.json lance `uvx --from git+https://github.com/oraios/serena` sans version ni commit.

Cout fixe : seul le frontmatter des skills installes (quelques centaines a 2 200 caracteres par plugin, mesure locale, majorant car tout le bloc frontmatter est compte). Maintenance : dernier commit 2026-11-12, push 2026-12-02, non archive, 8 657 etoiles.
Recouvrement : agentic-actions-auditor (21 743 caracteres) recouvre gha-security-review deja present ; semgrep-rule-creator recouvre en partie les skills semgrep. secrets-hygiene : pas de doublon direct vu.
Usage sur : installer static-analysis seul, semgrep en local avec --metrics=off, pas de jeton cloud requis.
Source lue : .claude-plugin/marketplace.json, hooks.json et noms de scripts de gh-cli, modern-python, fp-check, intercept-github-curl.sh (grep), setup-shims.sh (grep), zeroize-audit/.mcp.json, SKILL.md des plugins cites (taille).
## Non verifie
Qualite reelle des resultats d'audit (aucune mesure). Contenu des 40 autres plugins. Licence CC-BY-SA (licence de contenu, pas de code) : compatibilite avec la redistribution dans le catalogue non examinee.
