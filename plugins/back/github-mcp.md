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
why: Useful for issues, PRs and reviews without a CLI, but gh, already present, does the same without loading dozens of tools; plug it in read-only if needed.
---
## Details
Path external_plugins/github; latest commit of the folder 2025-12-02 (configuration file only, little maintenance needed). Server github/github-mcp-server: HEAD 0f01201313c2858dd127010aa04262747054463c, push 2026-12-04, 34 991 stars, not archived.
.mcp.json: type http, url https://api.githubcopilot.com/mcp/, header `Authorization: Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}`.
Tools: default toolsets = context, repos, issues, pull_requests, users; the README lists 4 + 20 + 10 + 10 + 1 = 45 tools for these toolsets (local measurement by counting README bullets, not the server).
Read-only: the remote server accepts a `/readonly` suffix (docs/remote-server.md); toolsets can be split by URL (/x/issues, /x/actions...).
Overlap: gh CLI (already used on the machine), gha-security-review for the Actions part.
Safe use: fine-grained PAT limited to the intended repos, read-only, and URL .../mcp/readonly; prefer gh for one-off operations.
Source read: external_plugins/github/.mcp.json and plugin.json, README.md and docs/remote-server.md of github-mcp-server (grep).
## Unverified
Token size of the schemas of the 45 tools. Logging on the api.githubcopilot.com side.
