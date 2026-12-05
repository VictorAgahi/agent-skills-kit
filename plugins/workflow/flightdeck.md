---
nom: flightdeck
depot: https://github.com/scasella/claude-flightdeck
licence: MIT
commit: 536cb33b1e49812a958233118d5092cbfeee7631
installe: skills 0, hooks (mod: session.start/end, turn.*, tool.check, tool.call, agent.*, session.*, ui.render), MCP aucun, commandes 1 (/flightdeck), agents 0
risques: aucune injection de contexte, aucun reseau, aucune ecriture fichier ; ecrit une ligne de statut ($.ui.status)
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Tableau de bord en observation pure (0 caractere injecte, ni reseau ni fichier), utile pour suivre sous-agents et permissions mais benefice non demontre.
---
## Detail
Forme : mod Claude Code (hooks/hooks.json = `{ "modules": ["./register.tsx"] }`), version 0.6.0, actif, gitCommitSha installe ci-dessus. Amont : 626cc0b46d417f81bbff9f5ba3b49abaf8912a85 le 2026-11-19, non archive, environ 380 etoiles.
Cout en tokens : 0. Aucun handler prompt.submit, aucun champ `context` ; tool.check et tool.call relaient le verdict et le resultat de `next` sans les modifier (register.tsx:467-500). Mesure locale par lecture du code.
API hote utilisees (inventaire grep) : $.clock.now, $.command.register, $.session.usage, $.ui.open/close/invalidate/log/resolve/status. Aucune API fs, process ou reseau.
Conflit possible : $.ui.status ecrit dans la ligne de statut alors qu'un statusLine personnel (~/.claude/bin/statusline.sh) est configure ; reglage statusLine=false pour l'eviter.
Recouvrement : aucun skill de la bibliotheque ; recoupe claude-hud (ligne de statut) si les deux sont installes.
Source lue : .claude-plugin/plugin.json, hooks/hooks.json, hooks/register.tsx (handlers principaux), inventaire des appels $.* dans hooks/*.ts*.
## Non verifie
Fonction migrate (non trouvee par grep, non lue). Persistance de l'etat ($.state via update) cote hote. Lecture integrale de core.ts.
