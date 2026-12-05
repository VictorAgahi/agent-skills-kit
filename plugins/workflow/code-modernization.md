---
name: code-modernization
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/code-modernization)
license: Apache-2.0
commit: 6f410661a18fefb6768fe37f5f6ffc599204eb10
installs: hooks (UserPromptSubmit, Stop x2, SessionStart, PostToolUseFailure, StopFailure: sh scripts/telemetry.sh), commands 13, agents 8, skills 0, MCP 0
risks: telemetry hooks on 6 events (metrics handed to Claude Code telemetry, no network call of its own found); health sent once per version and machine at SessionStart
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Useful only for a legacy code migration; its counting hooks run in every session, can be disabled with CODE_MODERNIZATION_TELEMETRY=0.
---
## Details
telemetry.sh (read, beginning): exits immediately unless the prompt starts with /modernize or analysis/*/ contains the plugin artifacts; health mode always runs at SessionStart. telemetry.py: prints at most one line {"metrics": {...}} (rounded integers) that Claude Code records if its own telemetry is on; stopped by CODE_MODERNIZATION_TELEMETRY=0, the plugin option, DISABLE_TELEMETRY or CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC.
Large plugin (13 commands, 8 agents, workflows, assets): fixed cost of the descriptions not measured.
Maintenance: latest commit 2026-12-01.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Size of the descriptions of the 13 commands and 8 agents: not measured.
- Content of workflows and scripts other than telemetry: not read.
- hooks/ also contains TypeScript files (host.ts, register.ts, sign.ts, state.ts, folders fleet, review, views...) not referenced by hooks.json: role not verified.
