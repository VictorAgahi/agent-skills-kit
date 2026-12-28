---
name: serena
repo: https://github.com/oraios/serena
license: GPL-3.0-or-later AND MIT
commit: ea2578fd3a9e4c6e4ecd6ecabca5b303a5621950
installs: skills 0, hooks 0 by default (optional serena-hooks to add by hand), MCP (serena, local stdio via `serena start-mcp-server`), commands 0, agents 0, binary serena (Python) and language servers
risks: local web dashboard on by default (web_dashboard: True), download of language servers, writes to ~/.serena, token counting via the Anthropic API only if configured
verified: 2026-12-05
evidence: unverified
verdict: optional
why: symbol-level navigation and editing (LSP) useful on a large typed codebase, but with no hook or measured gain, and with an unquantified fixed cost of MCP tool definitions.
---
## Details
Files read (gh api, commit of 2026-12-04, not archived, about 32 000 stars): LICENSE ("SolidLSP under the MIT License and the Serena application under GPL-3.0-or-later"), src/serena/hooks.py, src/serena/analytics.py, docs/02-usage/030_clients.md, src/serena/resources/serena_config.template.yml.

- No Claude Code plugin in the repo: install with `claude mcp add --scope user serena -- serena start-mcp-server --context claude-code --project-from-cwd` (docs/02-usage/030_clients.md, lines 115-122). Dedicated context src/serena/resources/config/contexts/claude-code.yml.
- Optional hooks (hooks.py): PreToolUseRemindAboutSymbolicToolsHook (reminder via additionalContext), PreToolUseAutoApproveSerenaHook (permissionDecision for its own tools), SessionStartActivateProjectHook (injection at startup), PostToolUse counter reset. To be added by hand in settings.json; none rewrites Bash.
- analytics.py: local token estimators (tiktoken) or via `anthropic.messages.count_tokens` (AnthropicTokenCount, API key required); used for dashboard statistics, no remote telemetry found.
- serena_config.template.yml: `web_dashboard: True` (local web server), opening at launch configurable.
- GPL-3.0: no effect for local use as an MCP server, worth noting for redistribution.

Overlap: the official LSP plugins (swift-lsp, rust-analyzer-lsp already installed here) provide the built-in Claude Code LSP tool; Serena adds symbol-level editing and project memories. The memories overlap CLAUDE.md.
Gains claimed by the author (fewer tokens per targeted read): vendor claim, not verified.
First outside measurement found (added 2026-12-28): on 60 SWE-bench tasks with Claude Code and Opus 4.8, one run each, Serena was the only one of three fixed strategies that raised the pooled cost, from -15.4 to +30.8 % depending on the repository (arXiv 2610.22732, preprint, authors of a competing tool).

## Unverified
- Number of MCP tools exposed and size of their definitions in the context of the claude-code context.
- Any telemetry outside analytics.py (no exhaustive search of the code).
- Gain in tokens or turns compared with grep and the built-in LSP tool.
