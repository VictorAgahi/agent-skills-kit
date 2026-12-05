---
name: playwright-mcp
repo: https://github.com/microsoft/playwright-mcp
license: Apache-2.0
commit: 1c3292069e5e04b6f206734eaa64464c6fc10cea
installs: skills 0, hooks none, MCP playwright (25 tools exposed, local measurement), commands 0, agents 0
risks: unpinned version (@latest) in the local config and in the official plugin; browser_run_code_unsafe tool exposed; telemetry not verified
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Useful for driving a browser in end-to-end tests, but largely overlaps Chrome DevTools MCP and installs everywhere as unpinned @latest.
---
## Details
Form: stdio MCP server, `npx @playwright/mcp@latest`. The official plugin (claude-plugins-official, external_plugins/playwright) only contains plugin.json and .mcp.json with this same unpinned command; no hook, no skill. Local config ~/.claude.json: same, user scope and project Aureum-poc.
Safe install: pin the version, latest release v0.0.86 of 2026-11-18 (`npx @playwright/mcp@0.0.86`). The package depends on playwright 1.66.0-alpha-2026-11-18 (upstream package.json), so on an alpha.
Token cost: 25 tools in the deferred tool list of a measurement session (local measurement), including browser_run_code_unsafe (arbitrary code execution in the page). Fixed character cost of the schemas not measured.
Maintenance: commit 1c3292069e5e04b6f206734eaa64464c6fc10cea on 2026-12-01, not archived, about 40 500 stars. The server code now lives in microsoft/playwright; this repo is a wrapper.
Overlap: navigation, click, forms, screenshots and console overlap Chrome DevTools MCP. Own advantage: multi-browser (Firefox, WebKit) and an accessibility snapshot designed for tests. Pick one or the other depending on the need, not both by default.
Source read: repo file listing and package.json via gh api, local official plugin (plugin.json, .mcp.json), ~/.claude.json.
## Unverified
Presence or absence of telemetry: the README mentions neither telemetry nor usage statistics, but the microsoft/playwright code was not read. Character cost of the 25 schemas.
