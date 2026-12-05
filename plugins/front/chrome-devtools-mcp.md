---
nom: chrome-devtools-mcp
depot: https://github.com/ChromeDevTools/chrome-devtools-mcp
licence: Apache-2.0
commit: 73a2583e5c78860e73e3ec23f30a75463643a307
installe: skills 8 (forme plugin), hooks aucun, MCP chrome-devtools (33 outils exposes, mesure locale), commandes 0, agents 0
risques: telemetrie Google (Clearcut) et envoi d'URL a l'API CrUX actifs par defaut, verification npm par defaut ; la forme plugin ne les coupe pas
verifie: 2026-12-05
preuve: non verifie
verdict: recommande
pourquoi: Seul outil qui donne trace de performance, Lighthouse, heap snapshot et reseau d'un vrai Chrome, sur ou une fois installe en config MCP manuelle epinglee avec telemetrie, CrUX et mise a jour coupees.
---
## Detail
Forme recommandee (config MCP manuelle, ~/.claude.json, portee user) :
`npx -y chrome-devtools-mcp@1.15.0 --no-usage-statistics --no-performance-crux` avec `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1`.
Verifie dans les sources au tag chrome-devtools-mcp-v1.15.0 (commit ci-dessus) :
- `usageStatistics` vaut true par defaut (src/config/mcp-options.ts) ; desactive par `--no-usage-statistics` ou par les variables `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS` ou `CI` (src/config/ServerConfig.ts:216). Envoi via ClearcutLogger (src/telemetry/ClearcutLogger.ts) : nom d'outil, succes, latence en ms, type d'OS, nom du client MCP. Le README le decrit aussi : "tool invocation success rates, latency, and environment information".
- `performanceCrux` vaut true par defaut : les URL des traces de performance partent vers l'API CrUX de Google. Coupe par `--no-performance-crux`.
- Verification de version contre registry.npmjs.org, coupee par `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS` (src/utils/check-for-updates.ts:28).
Forme plugin a eviter telle quelle : .claude-plugin/plugin.json lance `npx --prefix ${CLAUDE_PLUGIN_DATA} chrome-devtools-mcp@1.15.0` sans aucun de ces drapeaux, donc telemetrie, CrUX et verification de mise a jour actives. Le marketplace officiel claude-plugins-official epingle en plus le commit a878bcad39584337e055778353246820deafa7c0, qui est le tag v1.11.0, soit 4 versions de retard (mesure locale sur la copie du marketplace).
Cout en tokens : 33 outils MCP dans la liste des outils differes d'une session de mesure (mesure locale) ; les schemas ne sont charges qu'a la demande quand la recherche d'outils differes est active, sinon cout fixe non mesure. Forme plugin : 8 skills, 2093 caracteres de descriptions et 50 610 caracteres de SKILL.md au total (mesure locale, script de comptage sur le clone).
Maintenance : dernier commit amont dff6128a7aca57ad2b8655285adeacd00a1b4d5f le 2026-12-03, non archive, environ 60 800 etoiles.
Recouvrement : skills a11y-debugging et debug-optimize-lcp recoupent better-accessibility et web-perf de la bibliotheque (web-perf documente deja cette installation epinglee). Recoupe Playwright MCP pour la navigation et le remplissage de formulaires ; CDT apporte en propre la trace de performance, Lighthouse, le heap snapshot et les logpoints.
Source lue : .claude-plugin/plugin.json, src/config/mcp-options.ts, src/config/ServerConfig.ts, src/index.ts, src/utils/check-for-updates.ts, src/utils/disclaimers.ts, src/telemetry/ClearcutLogger.ts (extraits), README.md (sections Usage statistics et Update checks), skills/*/SKILL.md (tailles).
## Non verifie
Contenu exact de tool_call_metrics.json et de src/telemetry/persistence.ts (ecriture disque eventuelle quand la telemetrie est active). Absence de tout autre appel reseau que Clearcut, CrUX et npm. Cout en caracteres des 33 schemas d'outils.
