---
name: chrome-devtools-mcp
repo: https://github.com/ChromeDevTools/chrome-devtools-mcp
license: Apache-2.0
commit: 73a2583e5c78860e73e3ec23f30a75463643a307
installs: skills 8 (plugin form), hooks none, MCP chrome-devtools (33 tools exposed, local measurement), commands 0, agents 0
risks: Google telemetry (Clearcut) and sending URLs to the CrUX API on by default, npm check on by default; the plugin form does not turn them off
verified: 2026-12-05
evidence: unverified
verdict: recommended
why: The only tool that gives performance traces, Lighthouse, heap snapshots and network from a real Chrome, safe once installed as a pinned manual MCP config with telemetry, CrUX and update checks turned off.
---
## Details
Recommended form (manual MCP config, ~/.claude.json, user scope):
`npx -y chrome-devtools-mcp@1.15.0 --no-usage-statistics --no-performance-crux` with `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1`.
Verified in the sources at tag chrome-devtools-mcp-v1.15.0 (commit above):
- `usageStatistics` is true by default (src/config/mcp-options.ts); disabled by `--no-usage-statistics` or by the variables `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS` or `CI` (src/config/ServerConfig.ts:216). Sent via ClearcutLogger (src/telemetry/ClearcutLogger.ts): tool name, success, latency in ms, OS type, MCP client name. The README also describes it: "tool invocation success rates, latency, and environment information".
- `performanceCrux` is true by default: the URLs of performance traces go to the Google CrUX API. Turned off by `--no-performance-crux`.
- Version check against registry.npmjs.org, turned off by `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS` (src/utils/check-for-updates.ts:28).
Plugin form to avoid as is: .claude-plugin/plugin.json runs `npx --prefix ${CLAUDE_PLUGIN_DATA} chrome-devtools-mcp@1.15.0` without any of these flags, so telemetry, CrUX and update checks are on. The official claude-plugins-official marketplace moreover pins commit a878bcad39584337e055778353246820deafa7c0, which is tag v1.11.0, i.e. 4 versions behind (local measurement on the marketplace copy).
Token cost: 33 MCP tools in the deferred tool list of a measurement session (local measurement); schemas are only loaded on demand when deferred tool search is active, otherwise fixed cost not measured. Plugin form: 8 skills, 2093 characters of descriptions and 50 610 characters of SKILL.md in total (local measurement, counting script on the clone).
Maintenance: latest upstream commit dff6128a7aca57ad2b8655285adeacd00a1b4d5f on 2026-12-03, not archived, about 60 800 stars.
Overlap: the a11y-debugging and debug-optimize-lcp skills overlap better-accessibility and web-perf in the library (web-perf already documents this pinned install). Overlaps Playwright MCP for navigation and form filling; CDT alone brings performance traces, Lighthouse, heap snapshots and logpoints.
Source read: .claude-plugin/plugin.json, src/config/mcp-options.ts, src/config/ServerConfig.ts, src/index.ts, src/utils/check-for-updates.ts, src/utils/disclaimers.ts, src/telemetry/ClearcutLogger.ts (excerpts), README.md (Usage statistics and Update checks sections), skills/*/SKILL.md (sizes).
## Unverified
Exact content of tool_call_metrics.json and of src/telemetry/persistence.ts (possible disk writes when telemetry is on). Absence of any network call other than Clearcut, CrUX and npm. Character cost of the 33 tool schemas.
