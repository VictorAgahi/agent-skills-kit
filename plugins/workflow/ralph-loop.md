---
name: ralph-loop
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/ralph-loop)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: hooks (Stop: bash hooks/stop-hook.sh), commands 3 (/ralph-loop, /cancel-ralph, /help), skills 0, MCP 0, agents 0
risks: Stop hook inert without .claude/ralph-loop.local.md; in a loop, sends back the same prompt at every stop (decision block), infinite loop if neither a promise nor max-iterations; depends on jq and perl
verified: 2026-12-24
evidence: unverified
verdict: optional
why: Deliberate autonomous loop, zero cost outside use, but unlimited by default (MAX_ITERATIONS=0 in setup-ralph-loop.sh); try the built-in /goal first, which stops on a checked condition.
---
## Details
ralph-wiggum does not exist in the marketplace: ralph-loop is the corresponding plugin.
stop-hook.sh (read in full): exits 0 if the state file .claude/ralph-loop.local.md (in the project) is missing or if session_id differs; otherwise reads the last 100 assistant lines of the transcript with jq, looks for <promise>...</promise>, otherwise increments the iteration and emits {"decision":"block","reason":<prompt>,"systemMessage":...}. If max_iterations is 0 and there is no promise: infinite loop (explicit message from the script).
Token cost: 0 outside a loop; per iteration, the original prompt reinjected (size of the user prompt) plus a full turn (not measured).
No network, no LLM, writes limited to .claude/ralph-loop.local.md.
Maintenance: latest commit 2026-10-26.
Overlap (corrected 2026-12-24): the built-in `/goal` keeps working across turns until a separate model confirms the condition or judges it impossible (https://code.claude.com/docs/en/goal); the built-in `/loop` covers intervals. What the plugin keeps of its own: the same prompt sent back unchanged at each stop, and `--max-iterations`.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- scripts/setup-ralph-loop.sh read by grep only (defaults MAX_ITERATIONS=0, COMPLETION_PROMISE=null, help: default unlimited).
