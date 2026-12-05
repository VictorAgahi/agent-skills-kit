---
name: claude-mem
repo: https://github.com/thedotmack/claude-mem
license: Apache-2.0
commit: b1887292f0eb8026d74f7c23f32c1ca879291e70
installs: skills not counted, hooks (Setup, SessionStart x3, UserPromptSubmit, PreToolUse Read|Bash|Grep|Glob, PostToolUse *, PostToolUseFailure *, Stop, SubagentStop, SessionEnd, plus a function module), MCP (mcp-search, local stdio), commands not counted, agents not counted, binary claude-mem (local worker)
risks: compression of every turn by an LLM call (Claude Agent SDK), hook on every tool, PreToolUse on Bash, PostHog telemetry enabled by default (can be disabled), worker and database outside the project
verified: 2026-12-05
evidence: unverified
verdict: avoid
why: every turn triggers a compression by a model and every tool call a hook, with telemetry on by default, for an external memory layer whose benefit over grep/BM25 is not demonstrated.
---
## Details
Files read (gh api, pinned commit, latest commit 2026-12-05, repo not archived, about 122 000 stars): .claude-plugin/plugin.json (v17.2.4), plugin/hooks/hooks.json, plugin/.mcp.json, package.json, docs/public/telemetry.mdx, src/ tree.

- Hooks: PostToolUse and PostToolUseFailure matcher "*" -> `claude-mem hook claude-code observation` (async); Stop -> `summarize` (async); UserPromptSubmit -> `session-init`; SessionStart -> `claude-mem start` (worker) and `context` (context injection at startup, size not measured); PreToolUse on Read|Bash|Grep|Glob -> `file-context` (adds context; no command rewrite verified, but a second hook on Bash next to RTK).
- LLM calls: package.json bundles @anthropic-ai/claude-agent-sdk; src/sdk/prompts.ts, src/cli/handlers/summarize.ts; the telemetry doc describes "every compression in a session" (event observer_turn_rollup), i.e. one compression per turn.
- Telemetry: PostHog, "on by default (opt-out)", random installation UUID, allowlist of fields; disable with `npx claude-mem telemetry disable` or DO_NOT_TRACK=1.
- Network/local: local worker (express, bullmq, ioredis, pg inlined according to the package.json note), local embeddings @huggingface/transformers; data in ~/.claude-mem (not precisely verified).
- Setup runs a shell script that walks ~/.nvm and the plugin cache to find node.

Study (preprint, cited by the caller, not reread here): arXiv 2507.05257 reports that external memory layers do not beat BM25/grep.
Overlap: CLAUDE.md, Claude Code built-in memory and /resume; in the library, handoff and okf-bundle.

## Unverified
- Number of skills, commands and agents; size of the SessionStart injection.
- Actual token cost of the per-turn compression (model used, prompt size).
- Exact location of the data written outside the project.
