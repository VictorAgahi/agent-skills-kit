---
nom: code-modernization
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/code-modernization)
licence: Apache-2.0
commit: 6f410661a18fefb6768fe37f5f6ffc599204eb10
installe: hooks (UserPromptSubmit, Stop x2, SessionStart, PostToolUseFailure, StopFailure : sh scripts/telemetry.sh), commandes 13, agents 8, skills 0, MCP 0
risques: hooks de telemetrie sur 6 evenements (metriques remises a la telemetrie de Claude Code, pas d appel reseau propre releve) ; health envoye une fois par version et machine au SessionStart
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Utile seulement pour une migration de code legacy ; ses hooks de comptage tournent dans toutes les sessions, desactivables par CODE_MODERNIZATION_TELEMETRY=0.
---
## Detail
telemetry.sh (lu, debut) : sort tout de suite sauf si le prompt commence par /modernize ou si analysis/*/ contient les artefacts du plugin ; mode health toujours execute au SessionStart. telemetry.py : imprime au plus une ligne {"metrics": {...}} (entiers arrondis) que Claude Code enregistre si sa propre telemetrie est active ; arret par CODE_MODERNIZATION_TELEMETRY=0, option du plugin, DISABLE_TELEMETRY ou CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC.
Plugin volumineux (13 commandes, 8 agents, workflows, assets) : cout fixe des descriptions non mesure.
Maintenance : dernier commit 2026-12-01.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Taille des descriptions des 13 commandes et 8 agents : non mesuree.
- Contenu des workflows et scripts autres que telemetry : non lu.
- hooks/ contient aussi des fichiers TypeScript (host.ts, register.ts, sign.ts, state.ts, dossiers fleet, review, views...) non references par hooks.json : role non verifie.
