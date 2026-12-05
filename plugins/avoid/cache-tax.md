---
name: cache-tax
repo: https://github.com/karanb192/cache-tax
license: MIT
commit: dfe380cc1c552ceb1e2fe95f6682404664b3ac18
installs: skills 0, hooks (function modules: session.start, session.end, prompt.submit, turn.step, turn.complete, session.compact, command.run keepwarm|cache-tax), MCP none, commands /keepwarm and /cache-tax, agents 0, binary none
risks: automatic model calls (keepwarm) enabled by default, banner/status as a function module (CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1 required)
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: keepwarm sends a model request on its own every 50 minutes for 3 hours after each paid cache write, with no published measurement showing these pings cost less than the rewrite they avoid.
---
## Details
Code read in ~/.claude/plugins/cache/claude-code-mods/cache-tax/2.4.0/ (installed SHA taken from installed_plugins.json, field gitCommitSha).

- hooks/register.ts (50 209 bytes): constants PING_AFTER_MS = 50 min, MIN_PING_MS = 60 s, PING_PROMPT = "Reply with the single word: warm"; the ping() function calls `$.model.fork({ prompt: PING_PROMPT })`, so a real model request that rereads the whole cached prefix. Retries with exponential backoff on failure (MAX_RETRIES).
- plugin.json: userConfig option `autoWarm`, default value "on": after a paid cold write, keepwarm arms itself for three hours with no user action. The plugin description says so itself: "Warming uses model requests and costs tokens".
- hooks/hooks.json: only `modules: ["./register.ts"]`, no classic command hook; does not touch PreToolUse Bash (no RTK conflict).
- No network call other than through the model (no fetch found by grep), no telemetry found.
- Useful part: the guard that asks for confirmation before a cold send, with an estimate of the rewrite cost. That alone could be worth something with autoWarm=off, but the gain is not measured.

Token cost: each ping rereads the full context from the cache (billed cache read) plus a short reply; up to about 3 pings per 3 h window (computed from the constants, not measured in dollars).
Overlap: built-in /cost and /context for observation; not to be confused with ccusage (costs entry).

## Unverified
- Upstream repo karanb192/cache-tax (found by gh search, author Karan Bansal matches, MIT, not archived): latest upstream commit 5ae0a1d6c318c66a2d4a2c2fd8e01c25f49ad2a2 (2026-12-05); the header cites the installed SHA that was read. The newer upstream code was not reread; the link between this repo and the claude-code-mods marketplace is not formally confirmed.
- Actual financial balance of a ping versus a cache rewrite: not measured, neither by the author nor locally.
- status-icons.ts (29 377 bytes) only skimmed.
