---
nom: superpowers
depot: https://github.com/obra/superpowers
licence: MIT
commit: 22f0b463e7a5e579904dd6211a520321035526f7
installe: skills 15 (143 103 octets au total), hooks (SessionStart startup|clear|compact), MCP 0, commandes 0, agents 0, binaire aucun
risques: injection d'environ 3 400 caracteres au demarrage, apres /clear et apres compaction ; aucun reseau, aucune telemetrie, aucune ecriture hors projet trouvee
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: bons skills de methode (TDD, debogage, plans), mais le plugin entier ajoute 15 skills et une injection balisee EXTREMELY_IMPORTANT a chaque demarrage, alors que la bibliotheque en importe deja ce qui sert.
---
## Detail
Fichiers lus (gh api, dernier commit du 2026-11-03, push le 2026-11-28, non archive, environ 333 000 etoiles) : .claude-plugin/plugin.json (v7.0.2, MIT), hooks/hooks.json, hooks/session-start, liste des fichiers avec tailles.

- hooks/session-start : lit skills/using-superpowers/SKILL.md (3 192 octets) et l'injecte en additionalContext dans `<EXTREMELY_IMPORTANT>You have superpowers...` ; environ 3 400 caracteres par demarrage, /clear et compaction (calcul : taille du fichier plus l'enveloppe, non mesure en session). Pas d'injection par tour. Script bash pur, pas de reseau.
- Skills (octets) : subagent-driven-development 19 740, executing-plans 18 364, writing-skills 16 738, brainstorming 15 190, writing-plans 10 335, test-driven-development 9 578, systematic-debugging 9 530, finishing-a-development-branch 7 781, diagnosing-superpowers 6 941, using-git-worktrees 6 813, receiving-code-review 6 203, dispatching-parallel-agents 6 078, verification-before-completion 3 646, using-superpowers 3 192, requesting-code-review 2 974. Seules les descriptions sont chargees par tour, le corps a la demande.
- 15 skills d'un coup consomment une bonne part du plafond de 12 skills routables par projet de la bibliotheque (AGENTS.md).

Recouvrement : la bibliotheque importe deja receiving-code-review depuis ce depot (commit 22f0b46, README.md ligne 94) et a ses propres tdd, diagnosing-bugs, handoff ; Claude Code a /review, /code-review, les worktrees et les sous-agents integres. Mieux vaut importer un skill precis que le plugin.

## Non verifie
- Effet mesure des skills sur la qualite (aucune evaluation publiee lue).
- Cout reel en tokens des descriptions des 15 skills.
