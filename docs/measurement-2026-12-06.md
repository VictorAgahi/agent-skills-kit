# Measurement of 2026-12-06: gh CLI against the GitHub MCP server

Question: for the same GitHub work, does an agent spend less with a CLI (`gh`) than with an MCP server, and does Claude Code's deferred loading of MCP tools close the gap? Asked while evaluating `openai/mcpfs` (`plugins/avoid/mcpfs.md`), which exposes MCP tools as executable files read on demand.

Reproducible with `python3 measure.py mcp-footprint -- CMD...`, `measure.py cli-vs-mcp DIR RUNS` and `measure.py cli-vs-mcp-report DIR`. All figures below are local measurements on one machine, one model, four easy tasks: orders of magnitude, not results.

## Setup

- Server: `github/github-mcp-server` v2.3.0 (revision c6b62954c062b3ad779f4e208716e09cb4a723e0), local stdio in Docker, image pinned by digest `sha256:f8ee4dedc7d5c8cb32854ab91cc92a31c55a8a5510708cf8742e9f9427588ca6`, default toolsets, `--read-only`. Token passed to the container by variable name only, never written to disk. Not the remote `api.githubcopilot.com` endpoint of the plugin entry.
- Client: Claude Code 2.1.337, `claude -p`, model `sonnet` (claude-sonnet-5-5), empty working folder, `--setting-sources project` (the user's hooks and plugins left out: the RTK hook rewrites `gh` output and would favour the gh condition), `--strict-mcp-config`.
- Conditions, each forced to its own path (checked in every transcript: 36/36 used only their condition's tools):
  - `gh`: Bash only, allowed `Bash(gh:*)`, no MCP server.
  - `mcp-eager`: no built-in tool, GitHub MCP tools loaded into the prompt up front.
  - `mcp-deferred`: built-in `ToolSearch` only, GitHub MCP tools deferred behind it (the way this Claude Code session loads MCP tools by default).
  - `baseline`: no tool, no server, one prompt "Reply with OK.", to know the floor.
- Tasks (public repository cli/cli, answers stable in time, fixed before running):
  - g1, trivial lookup: publication date of release v2.60.0 (2024-10-24).
  - g2, list: files changed by merged PR #9774 (2 paths).
  - g3, count: comments on locked issue #6175 (74).
  - g4, meant to force a large result: author of the 50th of those 74 comments (ShockwaveNN). Added after the first 27 runs.
- 3 runs per condition and task, run sequentially. Later runs reuse the 1-hour prompt cache left by earlier ones, unevenly across conditions (smoke runs before the trial had warmed `mcp-eager` more than the others), so costs are shown by run and the token columns, which do not depend on the cache, come first.

## 1. Fixed size of the tool definitions

`tools/list`, no model:

| Server mode | Tools | Characters (name + description + input schema) | Tokens, approximation at 4 chars/token |
|---|---|---|---|
| default toolsets, `--read-only` | 27 | 28,022 | about 7,000 |
| default toolsets, read-write | 46 | 49,596 | about 12,400 |

First request in Claude Code, input tokens: baseline 2,996; `gh` 5,118; `mcp-deferred` 4,969; `mcp-eager` 14,914. Over the baseline: the Bash tool adds about 2,100, ToolSearch with the deferred tool names about 2,000, the 26 read-only GitHub tools loaded up front about 11,900 (one tool, `ui_get`, was not exposed).

## 2. Per task

| Condition | Task | Correct | Requests | First request (input tokens) | Input tokens, total | Tool results (characters) | Cost USD, run 1 | Cost USD, runs 2-3 (mean) |
|---|---|---|---|---|---|---|---|---|
| gh | g1 | 3/3 | 2.0 | 5118 | 10334 | 22 | 0.0126 | 0.0019 |
| mcp-eager | g1 | 3/3 | 2.0 | 14914 | 31412 | 3395 | 0.0226 | 0.0043 |
| mcp-deferred | g1 | 3/3 | 3.0 | 4969 | 17065 | 3471 | 0.0244 | 0.0036 |
| gh | g2 | 3/3 | 2.0 | 5125 | 10366 | 65 | 0.0060 | 0.0024 |
| mcp-eager | g2 | 3/3 | 2.0 | 14921 | 34754 | 9241 | 0.0296 | 0.0054 |
| mcp-deferred | g2 | 3/3 | 3.0 | 4976 | 21832 | 9316 | 0.0344 | 0.0047 |
| gh | g3 | 3/3 | 2.0 | 5116 | 10314 | 4 | 0.0055 | 0.0018 |
| mcp-eager | g3 | 3/3 | 2.0 | 14912 | 30730 | 1882 | 0.0129 | 0.0044 |
| mcp-deferred | g3 | 3/3 | 3.0 | 4967 | 17103 | 1950 | 0.0162 | 0.0036 |
| gh | g4 | 3/3 | 2.0 | 5131 | 10365 | 13 | 0.0058 | 0.0020 |
| mcp-eager | g4 | 3/3 | 2.0 | 14927 | 32117 | 4867 | 0.0230 | 0.0066 |
| mcp-deferred | g4 | 3/3 | 3.0 | 4982 | 18899 | 5881 | 0.0203 | 0.0173 |

"Input tokens, total" sums uncached input, cache writes and cache reads over all requests of a run (mean of 3). "Tool results" is the size of what the tools returned into the context (mean of 3). "Cost" is the `total_cost_usd` Claude Code reports; it depends on the cache state left by earlier runs and is only indicative. The whole trial, smoke runs included, cost about 0.45 USD.

## What the measurement says

- **Same correctness**: 12/12 in each condition. On these tasks the CLI loses nothing.
- **gh processes the least input on every task**: about 10,300 tokens per task, against 17,100 to 21,800 for `mcp-deferred` (1.7 to 2.1 times) and 30,700 to 34,800 for `mcp-eager` (3.0 to 3.4 times). Costs follow the same order in every cell, with ratios that move with the cache (run 1: 1.8 to 5.7 times gh; later runs: 1.9 to 8.7 times).
- **Two separate causes, both measured**:
  - fixed cost of the definitions: about 11,900 tokens in every request of `mcp-eager`;
  - size of the results: the MCP tools returned 1,900 to 9,300 characters per task (whole JSON objects: release, PR files with patches, comments) where `gh --json ... --jq` returned 4 to 65.
- **Deferred loading removes the first cause, not the second, and adds a request**: the first request drops to the gh level (4,969 tokens), but each run here paid one extra request (ToolSearch, one tool per run), and the total input stays 1.7 to 2.1 times that of gh.
- **The absolute amounts are small here** (a few cents per task) because the context is small. In a long session the per-request context dominates (198,000 tokens per request on average on 2026-12-05): an always-loaded block of about 11,900 tokens and an extra request at full context both weigh more there. Which of eager and deferred wins in a long session depends on how many distinct tools get loaded; not measured.

For `openai/mcpfs`: the measurement does not test it (no Linux mount here) and does not test its central idea either: the model called `gh` from memory, without reading any help, so "definitions read on demand" was never exercised on the gh side. What it supports is narrower: when a CLI the model already knows does the job, it is cheaper than this MCP server, with or without deferred loading.

## Limits

- One model, one server, four short read-only tasks written by us, 3 runs each: an order of magnitude.
- No task produced a really large result: g4 was meant to, but the model paged straight to the 50th comment (`perPage`/`page`), so the MCP results stayed under 10,000 characters.
- The model already knows `gh` from training; a CLI it does not know would need help pages read at run time, a cost not measured here.
- The `gh` condition carries the Bash tool description (about 2,100 tokens); in a normal session Bash is loaded anyway, so the marginal fixed cost of gh there is near zero.
- No task where the MCP server has something gh lacks (a client without a shell, structured cross-repository search). Write operations not tested.
- Long sessions, other MCP servers and other CLIs: not measured.
