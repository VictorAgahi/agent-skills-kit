---
name: context-mode
repo: https://github.com/mksglu/context-mode
license: Elastic-2.0
commit: d4da3c7d7b8349c3ccbf08e163e6e280278954f5
installs: skills 3 (ctx-doctor, ctx-stats, ctx-upgrade), hooks (PreToolUse, PostToolUse, PostToolUseFailure, SessionStart, UserPromptSubmit), MCP (context-mode, local node server.mjs), commands 0, agents 0, binary none (JS bundles)
risks: PreToolUse on Bash that denies curl/wget/build commands to redirect to its sandbox, hook on every prompt and after every tool, non-OSI license
verified: 2026-12-05
evidence: unverified
verdict: avoid
why: intercepts Bash in PreToolUse (deny and redirect) next to RTK and runs a hook on every tool and every prompt, under the non-free Elastic 2.0 license.
---
## Details
Files read (gh api, pinned commit of 2026-12-05, active repo, about 35 000 stars): LICENSE (Elastic License 2.0), .claude-plugin/plugin.json (v2.2.7), plugins/claude-code/.claude-plugin/plugin.json, plugins/claude-code/hooks/claude-code.json, plugins/claude-code/hook.mjs (minified bundle of 168 837 bytes, scanned with grep).

- Claude Code hooks: PreToolUse matcher ^(Bash|PowerShell|Read|Grep|WebFetch|Write|Edit|NotebookEdit|mcp__...ctx_.*)$; PostToolUse on the same tools plus mcp__.*; SessionStart and UserPromptSubmit without matcher; all run `node hook.mjs`.
- hook.mjs: returns permissionDecision "deny" with a reason for curl/wget, inline HTTP calls and build commands ("This build command"), to push toward its ctx_* MCP tools; no "updatedInput" found, so deny rather than rewrite, but it is indeed a second Bash interceptor next to RTK.
- Network: the only URLs found in hook.mjs = github.com and nodejs.org; local MCP server (server.mjs, 2.2 MB) not audited. No telemetry found in hook.mjs.
- Gains claimed by the author (less context consumed by tool outputs): vendor claim, not verified.

Overlap: RTK already reduces Bash output; the FTS5 search overlaps grep.

## Unverified
- Size of what SessionStart and UserPromptSubmit inject.
- Behavior of the MCP server (2.2 MB minified): network, writes outside the project.
- Claimed gains.
