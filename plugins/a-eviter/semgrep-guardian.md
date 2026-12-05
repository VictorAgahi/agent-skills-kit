---
nom: semgrep-guardian
depot: https://github.com/semgrep/mcp-marketplace
licence: proprietaire (Semgrep, All rights reserved, renvoi aux CGU)
commit: 5157454928232cebb4a9af69d6b422d6b30e67c2
installe: skills 6, hooks (PreToolUse et PostToolUse Write|Edit|Bash, SessionStart x3, Stop x3, SessionEnd), MCP guardian (binaire local), binaires precompiles de 6 a 7 Mo
risques: binaire opaque sur PreToolUse Bash, envoi du contenu des fichiers modifies a scanner.semgrep.ai, telemetrie active par defaut, auto-mise a jour du binaire au demarrage
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: a eviter
pourquoi: Binaire ferme branche sur chaque Write/Edit/Bash et chaque Stop, qui envoie le code a un service distant et telemetrie par defaut ; second hook PreToolUse Bash non auditable a cote de RTK.
---
## Detail
Version 2.10.94. Le marketplace officiel Anthropic epingle b58f407c6ac0f5fe47dee8301602f2e290a8ecfb (non lu) ; fiche faite sur HEAD.
hooks.json : PreToolUse et PostToolUse (async) sur Write|Edit|Bash|PowerShell|apply_patch ; SessionStart SessionStatus, SessionStart async, Update async (telechargement depuis semgrep.dev/dist/guardian, signature verifiee selon PRIVACY.md) ; Stop synchrone (35 s), StopRewake et ShadowReview async avec asyncRewake (jusqu'a 980 s) ; SessionEnd. Tous lancent scripts/hook -> binaire Go precompile.
Reseau (PRIVACY.md) : scanner.semgrep.ai recoit le contenu des fichiers scannes et leur version precedente, plus lockfiles ; telemetry.semgrep.dev recoit traces et metriques (opt-out : telemetry: false dans ~/.semgrep/guardian.yml ou DO_NOT_TRACK). Ecriture hors projet : ~/.semgrep/.
Cout fixe : frontmatter des 6 skills 3 185 caracteres (majorant, mesure locale) ; injection par tour non mesuree (sortie du binaire).
Alternative : le serveur semgrep/mcp (MIT) est archive depuis 2025-10-28 ; pour un usage local, la CLI semgrep avec --metrics=off et le plugin static-analysis de trailofbits suffisent.
Source lue : plugin/.claude-plugin/plugin.json, plugin/.mcp.json, plugin/hooks/hooks.json, plugin/scripts/hook.sh, plugin/LICENSE, plugin/PRIVACY.md, strings du binaire darwin-arm64 (URLs).
## Non verifie
Si le hook PreToolUse Bash renvoie un updatedInput (binaire ferme ; aucune chaine updatedInput trouvee par strings, ce qui ne prouve rien). Taille de ce qui est injecte au Stop. Nombre d'outils MCP exposes par guardian.
