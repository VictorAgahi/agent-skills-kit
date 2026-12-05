---
nom: figma (plugin)
depot: https://github.com/figma/mcp-server-guide
licence: absente
commit: 32148902b8b40873145127839ed5bd8df8d48e4f
installe: skills 18, hooks aucun, MCP figma (http distant https://mcp.figma.com/mcp, nombre d'outils non verifie pour cette forme), commandes 0, agents 0
risques: aucune licence dans le depot ; serveur distant (donnees de design envoyees a Figma, inherent) ; 18 skills depassent seuls le plafond de 12
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Pas de licence et doublon : le serveur MCP Figma officiel se branche seul (ou comme connecteur claude.ai), le plugin n'ajoute que 18 skills lourds.
---
## Detail
Forme : plugin version 2.2.257 (.claude-plugin/plugin.json), .mcp.json pointe sur le serveur http distant officiel avec un en-tete X-Figma-Plugin-Bundle. Aucun hook.
Licence : aucun fichier LICENSE dans le clone, aucun champ license dans plugin.json, server.json, .claude-plugin/plugin.json ni dans les frontmatters des SKILL.md ; GitHub ne detecte aucune licence (mesure locale). Critere d'exclusion de la grille.
Cout en tokens : 18 skills, 7791 caracteres de descriptions (cout fixe a chaque session) et 277 745 caracteres de SKILL.md au total (mesure locale, script de comptage). Le marketplace officiel epingle 43a06ff1738935ad5c3d9b0437b5373aaf45cdc3, en retard sur l'amont.
Alternative : le connecteur claude.ai Figma (actif sur la machine de mesure) (52 outils mcp__claude_ai_Figma__* dans la liste des outils differes, mesure locale) et sert lui-meme les skills figma-use, figma-design-to-code etc. en ressources skill://figma/... a la demande, sans les charger en permanence (d'apres les instructions du serveur). Pour un autre poste : ajouter seulement le MCP http `https://mcp.figma.com/mcp`.
Maintenance : commit le 2026-12-03, non archive, environ 2300 etoiles.
Recouvrement : frontend-design et web-design-guidelines de la bibliotheque couvrent la partie design en code ; rien ne couvre l'acces aux fichiers Figma, que le MCP seul fournit.
Source lue : .mcp.json, .claude-plugin/plugin.json, liste skills/, recherche de LICEN* et de champs license.
## Non verifie
Nombre d'outils exposes par le MCP quand il est installe par ce plugin (le connecteur claude.ai peut differer). Conditions d'utilisation Figma qui pourraient tenir lieu de licence.
