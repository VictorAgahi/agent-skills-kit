---
name: flightdeck
repo: https://github.com/scasella/claude-flightdeck
license: MIT
commit: 536cb33b1e49812a958233118d5092cbfeee7631
installs: skills 0, hooks (mod: session.start/end, turn.*, tool.check, tool.call, agent.*, session.*, ui.render), MCP none, commands 1 (/flightdeck), agents 0
risks: no context injection, no network, no file writes; writes a status line ($.ui.status)
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Pure observation dashboard (0 characters injected, no network, no files), useful to follow subagents and permissions but benefit not demonstrated.
---
## Details
Form: Claude Code mod (hooks/hooks.json = `{ "modules": ["./register.tsx"] }`), version 0.6.0, active, installed gitCommitSha above. Upstream: 626cc0b46d417f81bbff9f5ba3b49abaf8912a85 on 2026-11-19, not archived, about 380 stars.
Token cost: 0. No prompt.submit handler, no `context` field; tool.check and tool.call pass through the verdict and the result of `next` without modifying them (register.tsx:467-500). Local measurement by reading the code.
Host APIs used (grep inventory): $.clock.now, $.command.register, $.session.usage, $.ui.open/close/invalidate/log/resolve/status. No fs, process or network API.
Possible conflict: $.ui.status writes to the status line while a personal statusLine (~/.claude/bin/statusline.sh) is configured; setting statusLine=false avoids it.
Overlap: no library skill; overlaps claude-hud (status line) if both are installed.
Source read: .claude-plugin/plugin.json, hooks/hooks.json, hooks/register.tsx (main handlers), inventory of $.* calls in hooks/*.ts*.
## Unverified
migrate function (not found by grep, not read). Persistence of state ($.state via update) on the host side. Full reading of core.ts.
