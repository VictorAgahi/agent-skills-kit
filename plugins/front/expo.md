---
nom: expo (plugin)
depot: https://github.com/expo/skills
licence: MIT
commit: 1223b9b2e3e2081f6728369472601990515d9c58
installe: skills 23, hooks aucun, MCP expo (http distant https://mcp.expo.dev/mcp, outils non verifies), commandes 0, agents 0 (un openai.yaml hors Claude)
risques: aucun hook ; MCP distant Expo/EAS ; 23 skills depassent seuls le plafond de 12
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Officiel, sans hook, utile pour un projet React Native ou Expo uniquement, a condition de n'installer que les skills utiles plutot que les 23.
---
## Detail
Forme : plugin plugins/expo du depot, version 1.17.5 (plugins/expo/.claude-plugin/plugin.json), .mcp.json vers le serveur http distant officiel. Un second plugin plugins/expo-experiments existe, non evalue.
Cout en tokens : 23 skills (eas-*, expo-router, expo-ui, expo-upgrade...), 9419 caracteres de descriptions (cout fixe a chaque session) et 247 455 caracteres de SKILL.md (mesure locale, script de comptage).
Installation sure : marketplace officiel claude-plugins-official, epingle sur d4f484024fec15196bfd3c272e953e3f983972cf (en retard sur l'amont). Pour respecter le plafond, preferer copier seulement les skills utiles (expo-router, expo-upgrade, eas-update par exemple) dans le projet.
Maintenance : dernier commit 2026-12-03, non archive, environ 4300 etoiles.
Recouvrement : aucun skill React Native dans la bibliotheque ; frontend-design et better-accessibility restent generiques web.
Source lue : plugins/expo/.claude-plugin/plugin.json, plugins/expo/.mcp.json, liste plugins/expo/skills et agents, LICENSE, comptage des SKILL.md.
## Non verifie
Contenu des scripts eventuels dans les skills (non lus). Nombre d'outils et donnees envoyees au MCP distant. Telemetrie cote serveur.
