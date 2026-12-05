---
nom: modern-web-guidance
depot: https://github.com/GoogleChrome/modern-web-guidance
licence: Apache-2.0
commit: 9eb7c2884b645e85d6da1731fcaa96f5146f01a6
installe: skills 2, hooks aucun, MCP aucun, commandes 0, agents 0
risques: aucun hook, aucun reseau, aucune ecriture ; texte seulement
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Leger (2 skills, 1743 caracteres de descriptions) et edite par Google Chrome, mais recoupe web-perf, seo et better-accessibility sans benefice demontre.
---
## Detail
Trouve dans le marketplace officiel claude-plugins-official (epingle sur le meme commit que l'amont, 9eb7c288..., 2026-11-30). Version 1.0.3.
Skills : modern-web-guidance (guides web a jour, dont WebMCP) et chrome-extensions (Manifest V3, Chrome Web Store).
Cout en tokens : 1743 caracteres de descriptions (cout fixe), 35 147 caracteres de SKILL.md (mesure locale, script de comptage) ; les guides en references/ ne se chargent qu'a la demande.
Maintenance : non archive, environ 29 000 etoiles.
Recouvrement : forte avec web-perf, seo et better-accessibility de la bibliotheque pour les pratiques web generales. Apport propre : chrome-extensions, et des guides sur les API de plateforme recentes.
Source lue : .claude-plugin/plugin.json, liste skills/, frontmatters, recherche de hooks et .mcp.json (absents).
## Non verifie
Qualite et fraicheur reelles des guides par rapport aux skills existants ; aucun test comparatif.
