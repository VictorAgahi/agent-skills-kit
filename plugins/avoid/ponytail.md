---
name: ponytail
repo: https://github.com/DietrichGebert/ponytail
license: MIT
commit: 96608e078b2d5ea607c5c3b8b5a54d1c1fba6846
installs: skills 6, hooks (SessionStart, SubagentStart, UserPromptSubmit, band module after each turn), MCP none, commands 6 (/ponytail, -audit, -debt, -gain, -help, -review), agents 0, binary none
risks: injection at every subagent start, writes outside the project (~/.config/ponytail/band/<project>.csv after each turn, on by default), optional webhook empty by default
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: injects about 3 300 characters of rules into every subagent (SubagentStart without matcher) and at session start, with no measurement showing a gain at that cost.
---
## Details
Code read in ~/.claude/plugins/cache/ponytail/ponytail/5.3.3/ (version 5.3.3, installed SHA).

- .claude-plugin/plugin.json: declares hooks/claude-codex-hooks.json and hooks/claude-band.json, plus userConfig `ledger` (default true: writes one cost/turns/tokens line per task to ~/.config/ponytail/band/<project>.csv after each turn), `webhookUrl` (default empty, https enforced by band/metrics.ts), `webhookToken` (system keychain).
- hooks/claude-codex-hooks.json: SessionStart (startup|resume|clear|compact) -> ponytail-activate.js; SubagentStart without matcher -> ponytail-subagent.js; UserPromptSubmit -> ponytail-mode-tracker.js.
- ponytail-mode-tracker.js: on Claude Code, only injects a short line when the user changes level ("PONYTAIL MODE CHANGED", "OFF"); the full reinjection on every turn only applies to Qoder. So no heavy per-turn injection on Claude Code.
- SubagentStart: local measurement provided by the caller, about 3 300 characters per subagent start; also observed in this run (the "PONYTAIL MODE ACTIVE - level: full" block and its rules were injected when this subagent was launched).
- Skills: 6 SKILL.md, 21 177 bytes in total (ponytail 3 496, audit 5 417, review 5 143, help 3 188, gain 2 164, debt 1 769).
- No PreToolUse Bash: no RTK conflict.
- Claimed gains (benchmark in the README, images benchmark-3model.svg, benchmark-agentic.svg): vendor claim, not verified.

Overlap: the built-in /review, /simplify and /code-review commands cover review; the "minimal change" style can already be expressed in one line of CLAUDE.md.

## Unverified
- The newer upstream code: latest upstream commit ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10 (2026-11-22, MIT, not archived); the header cites the installed SHA, the only one read.
- Exact content injected at SessionStart (ponytail-activate.js, 9 347 bytes, skimmed).
- The cost gains of the author's benchmark.
