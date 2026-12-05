---
name: code-simplifier
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/code-simplifier)
license: Apache-2.0
commit: aecd4c852f10b466245f18383fa6aad8c0b10d57
installs: agents 1 (code-simplifier, model opus), skills 0, hooks 0, MCP 0, commands 0
risks: no hook or network; agent forced to opus
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: Duplicate with no added value of the built-in /simplify and of the code-simplifier agent in pr-review-toolkit.
---
## Details
agents/code-simplifier.md 3129 characters, description 172.
Maintenance: latest commit 2026-02-20.
Overlap: built-in /simplify, pr-review-toolkit/agents/code-simplifier.md.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Prompt differences with /simplify: not compared.
