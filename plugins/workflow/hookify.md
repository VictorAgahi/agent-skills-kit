---
name: hookify
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/hookify)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: hooks (PreToolUse, PostToolUse, Stop, UserPromptSubmit, without matcher), commands 4, agents 1, skills 1 (writing-rules), MCP 0
risks: runs python3 on every tool call (pre and post), every prompt and every Stop; no network or LLM; can block (deny) but does not rewrite Bash
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Useful to turn instructions into local blocking rules, at the price of two python3 processes per tool call; no network and no Bash rewrite.
---
## Details
hooks.json: 4 events, all without matcher, timeout 10 s, command python3 hooks/<evt>.py. Each script reads .claude/hookify.*.local.md (glob relative to the cwd), evaluates the rules (regex), returns decision block or permissionDecision deny. grep on hooks/*.py and core/*.py: no occurrence of updatedInput, urllib, subprocess (local measurement): no second Bash rewriter, no network. Transcript reading possible in rule_engine (condition on transcript).
Token cost: 0 without rules; one systemMessage per triggered rule. CPU cost: 2 python3 startups per tool call (not measured in ms).
Descriptions: 1044 characters; SKILL.md writing-rules 8413 characters; /hookify 7663.
Maintenance: latest commit 2026-10-26.
Overlap: native settings.json hooks (built-in update-config skill) do the same without a python layer; hookify adds the markdown syntax and creation from the conversation.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Latency added per tool call: not measured.
- Behavior if python3 is missing: not verified (the script exits 0 on an import error).
