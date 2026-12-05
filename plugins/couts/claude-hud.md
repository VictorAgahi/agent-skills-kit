---
nom: claude-hud
depot: https://github.com/jarrodwatts/claude-hud
licence: MIT
commit: 9ad5b4eff0bd0192ce005b60618a9b9555da2a0f
installe: skills 1 (hud, 2 498 octets), hooks 0, MCP 0, commandes 0, agents 0, binaire aucun (scripts Node pour la barre d'etat)
risques: ecrit statusLine dans le settings.json utilisateur a l'installation (sauvegarde prealable), lit ~/.claude.json (compte OAuth) pour afficher le forfait, aucun reseau trouve dans les fichiers lus
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: barre d'etat sans hook ni injection de contexte qui montre contexte, outils et cout en direct, utile si l'on veut cet affichage, mais en recouvrement avec /context, /cost et une statusLine maison.
---
## Detail
Fichiers lus (gh api, commit du 2026-12-05, non archive, environ 29 000 etoiles) : .claude-plugin/plugin.json (v0.20.0, MIT), install.mjs, hud.mjs, collector.mjs (grep), src/auth.ts, src/external-usage.ts (en-tetes), liste des fichiers.

- Aucun hooks.json, .mcp.json ni dossier commands dans l'arborescence : rien n'est injecte dans le contexte du modele ; seul le skill `hud` (2 498 octets) est routable.
- install.mjs : "Plugins can't set statusLine themselves, so this writes the user's settings.json" ; refuse d'ecraser une statusLine existante sans `--replace` (sauvegarde d'abord). Conflit a prevoir si une statusLine est deja utilisee.
- collector.mjs ecrit des instantanes en mode 0600 dans le dossier de config du HUD ; src/auth.ts lit le bloc oauthAccount de ~/.claude.json (affichage du forfait et, en option, de l'email).
- Grep des URL et de fetch dans auth.ts, external-usage.ts, collector.mjs, hud.mjs, install.mjs : seule une URL github.com de lien d'affichage ; aucun appel reseau trouve.
- CLAUDE_HUD_DISABLE=1 masque le HUD pour une session.

Cout en tokens : nul cote modele (la statusLine n'entre pas dans le contexte) ; cout CPU a chaque rafraichissement, non mesure.
Recouvrement : /context, /cost, /usage integres ; ccusage statusline.

## Non verifie
- Absence de reseau dans tout src/ (seuls les fichiers cites ont ete parcourus).
- Exactitude du cout affiche (src/cost.ts, src/daily-cost.ts non relus).
