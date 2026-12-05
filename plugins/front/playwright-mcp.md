---
nom: playwright-mcp
depot: https://github.com/microsoft/playwright-mcp
licence: Apache-2.0
commit: 1c3292069e5e04b6f206734eaa64464c6fc10cea
installe: skills 0, hooks aucun, MCP playwright (25 outils exposes, mesure locale), commandes 0, agents 0
risques: version non epinglee (@latest) dans la config locale et dans le plugin officiel ; outil browser_run_code_unsafe expose ; telemetrie non verifiee
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Utile pour piloter un navigateur en test de bout en bout, mais recouvre largement Chrome DevTools MCP et s'installe partout en @latest non epingle.
---
## Detail
Forme : serveur MCP stdio, `npx @playwright/mcp@latest`. Le plugin officiel (claude-plugins-official, external_plugins/playwright) ne contient que plugin.json et .mcp.json avec cette meme commande non epinglee ; aucun hook, aucun skill. Config locale ~/.claude.json : idem, portee user et projet Aureum-poc.
Installation sure : epingler la version, derniere publication v0.0.86 du 2026-11-18 (`npx @playwright/mcp@0.0.86`). Le paquet depend de playwright 1.66.0-alpha-2026-11-18 (package.json amont), donc d'une alpha.
Cout en tokens : 25 outils dans la liste des outils differes d'une session de mesure (mesure locale), dont browser_run_code_unsafe (execution de code arbitraire dans la page). Cout fixe en caracteres des schemas non mesure.
Maintenance : commit 1c3292069e5e04b6f206734eaa64464c6fc10cea le 2026-12-01, non archive, environ 40 500 etoiles. Le code du serveur vit desormais dans microsoft/playwright ; ce depot sert d'emballage.
Recouvrement : navigation, clic, formulaires, captures et console recoupent Chrome DevTools MCP. Avantage propre : multi-navigateur (Firefox, WebKit) et snapshot d'accessibilite pense pour les tests. Prendre l'un ou l'autre selon le besoin, pas les deux par defaut.
Source lue : liste des fichiers du depot et package.json via gh api, plugin officiel local (plugin.json, .mcp.json), ~/.claude.json.
## Non verifie
Presence ou absence de telemetrie : le README ne mentionne ni telemetrie ni statistiques d'usage, mais le code de microsoft/playwright n'a pas ete lu. Cout en caracteres des 25 schemas.
