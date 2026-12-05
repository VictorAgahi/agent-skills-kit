---
nom: ponytail
depot: https://github.com/DietrichGebert/ponytail
licence: MIT
commit: 96608e078b2d5ea607c5c3b8b5a54d1c1fba6846
installe: skills 6, hooks (SessionStart, SubagentStart, UserPromptSubmit, module band apres chaque tour), MCP aucun, commandes 6 (/ponytail, -audit, -debt, -gain, -help, -review), agents 0, binaire aucun
risques: injection a chaque demarrage de sous-agent, ecriture hors projet (~/.config/ponytail/band/<projet>.csv apres chaque tour, active par defaut), webhook optionnel vide par defaut
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: injecte environ 3 300 caracteres de regles dans chaque sous-agent (SubagentStart sans matcher) et au demarrage de session, sans mesure montrant un gain a ce cout.
---
## Detail
Code lu dans ~/.claude/plugins/cache/ponytail/ponytail/5.3.3/ (version 5.3.3, SHA installe).

- .claude-plugin/plugin.json : declare hooks/claude-codex-hooks.json et hooks/claude-band.json, plus userConfig `ledger` (defaut true : ecrit une ligne cout/tours/tokens par tache dans ~/.config/ponytail/band/<projet>.csv apres chaque tour), `webhookUrl` (defaut vide, https impose par band/metrics.ts), `webhookToken` (trousseau systeme).
- hooks/claude-codex-hooks.json : SessionStart (startup|resume|clear|compact) -> ponytail-activate.js ; SubagentStart sans matcher -> ponytail-subagent.js ; UserPromptSubmit -> ponytail-mode-tracker.js.
- ponytail-mode-tracker.js : sur Claude Code, n'injecte qu'une ligne courte quand l'utilisateur change de niveau ("PONYTAIL MODE CHANGED", "OFF") ; la reinjection complete a chaque tour ne concerne que Qoder. Donc pas d'injection lourde par tour sur Claude Code.
- SubagentStart : mesure locale fournie par l'appelant, environ 3 300 caracteres par demarrage de sous-agent ; constate aussi dans ce run (le bloc "PONYTAIL MODE ACTIVE - level: full" et ses regles ont ete injectes au lancement de ce sous-agent).
- Skills : 6 SKILL.md, 21 177 octets au total (ponytail 3 496, audit 5 417, review 5 143, help 3 188, gain 2 164, debt 1 769).
- Pas de PreToolUse Bash : pas de conflit RTK.
- Gains annonces (benchmark dans le README, images benchmark-3model.svg, benchmark-agentic.svg) : annonce d'editeur, non verifies.

Recouvrement : les commandes integrees /review, /simplify et /code-review couvrent la revue ; le style "changement minimal" est deja exprimable en une ligne de CLAUDE.md.

## Non verifie
- Le code amont plus recent : dernier commit amont ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10 (2026-11-22, MIT, non archive) ; l'en-tete cite le SHA installe, seul relu.
- Contenu exact injecte au SessionStart (ponytail-activate.js, 9 347 octets, lu en surface).
- Les gains de cout du benchmark auteur.
