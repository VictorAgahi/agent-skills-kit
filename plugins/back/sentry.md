---
name: sentry
repo: https://github.com/getsentry/plugin-claude
license: MIT (plugin); server getsentry/sentry-mcp under FSL-1.1 (future Apache 2.0)
commit: d2388177a1d6b2726d55befcb829908bda149ed8
installs: skills 8, hooks none, MCP sentry (remote https://mcp.sentry.dev/mcp, OAuth), commands 0, agents 0
risks: remote MCP with write tools (create projects, alerts, monitors, DSNs), some search tools call an LLM on the Sentry side, high number of tools
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Relevant only for a project that uses Sentry; no hook, but a large MCP and 8 skills to add to the budget of 12.
---
## Details
The official Anthropic marketplace pins 73e53541d7af21672e27428c7067f4264b8a3d65 (not read); entry written against HEAD (2026-12-01). 4 stars, but the vendor's own repo.
plugin.json: mcpServers.sentry type http, url https://mcp.sentry.dev/mcp?utm_source=plugin (source tracking parameter).
Skills: 8 (get-started, instrument, debug-issue, fix-stack-traces, create-alert, setup-releases, otel-exporter-setup, snapshots-cocoa), SKILL.md 77 282 characters, frontmatter 3 513 characters (upper bound, local measurement), about 900 fixed tokens (estimate chars/4).
MCP tools: at least ~69 tool files in packages/mcp-core/src/tools/catalog of sentry-mcp (commit 7bb907d6f3c5027798f55b5b87694daab04f414f), truncated listing; the number exposed by default depends on exposure.ts/surfaces.ts, not verified. search-issues imports a `searchIssuesAgent`: natural-language translation by a server-side LLM; analyze-issue-with-seer calls the Seer AI.
Overlap: gha-security-review (getsentry) is not a duplicate. The getsentry/sentry-for-claude repo has no plugin form (.claude-plugin missing).
Safe use: dev Sentry organization, OAuth with the lowest possible role.
Source read: .claude-plugin/plugin.json, LICENSE, git ls-files (no hooks.json or .mcp.json), SKILL.md (size), sentry-mcp tree and search-issues/index.ts (grep), LICENSE.md of sentry-mcp.
## Unverified
Exact number of tools exposed, OAuth scope, provider of the server-side LLM.
