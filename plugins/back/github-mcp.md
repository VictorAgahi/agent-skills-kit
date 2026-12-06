---
name: github
repo: https://github.com/anthropics/claude-plugins-official
license: Apache-2.0 (plugin); server github/github-mcp-server MIT
commit: 22d3def39e4a6ad96d4fffff7fce5fb28c8d6215
installs: skills 0, hooks none, MCP github (remote https://api.githubcopilot.com/mcp/, PAT token in header), commands 0, agents 0
risks: about 45 tools loaded into context, the user's PAT sent to the remote server, write access to repos, issues and PRs depending on the token
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Useful for issues, PRs and reviews without a CLI, but gh, already present, did the same 4 read-only tasks correctly with 1.7 to 3.4 times less input (local measurement 2026-12-06); plug it in read-only if needed.
---
## Details
Path external_plugins/github; latest commit of the folder 2025-12-02 (configuration file only, little maintenance needed). Server github/github-mcp-server: HEAD 0f01201313c2858dd127010aa04262747054463c, push 2026-12-04, 34 991 stars, not archived.
.mcp.json: type http, url https://api.githubcopilot.com/mcp/, header `Authorization: Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}`.
Tools: default toolsets = context, repos, issues, pull_requests, users; the README lists 4 + 20 + 10 + 10 + 1 = 45 tools for these toolsets (local measurement by counting README bullets, not the server).
Read-only: the remote server accepts a `/readonly` suffix (docs/remote-server.md); toolsets can be split by URL (/x/issues, /x/actions...).
Overlap: gh CLI (already used on the machine), gha-security-review for the Actions part.
Safe use: fine-grained PAT limited to the intended repos, read-only, and URL .../mcp/readonly; prefer gh for one-off operations.
Source read: external_plugins/github/.mcp.json and plugin.json, README.md and docs/remote-server.md of github-mcp-server (grep).
Measured 2026-12-06 (local measurement, docs/measurement-2026-12-06.md) on the local server v2.3.0 in Docker, not the remote endpoint: 46 tools and 49,596 characters of definitions (default toolsets), 27 tools and 28,022 characters with --read-only; about 11,900 input tokens added to every request when Claude Code loads the read-only tools up front. Against gh on 4 read-only tasks (Sonnet, 3 runs): same correctness (12/12), 1.7 to 3.4 times more input with or without deferred loading (ToolSearch removes the fixed cost but adds a request; the tool results are whole JSON objects, 1,900 to 9,300 characters against 4 to 65 for gh --jq).
## Unverified
The remote endpoint's tool set and size (assumed close to the local server's). Logging on the api.githubcopilot.com side.
