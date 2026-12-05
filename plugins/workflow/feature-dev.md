---
name: feature-dev
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/feature-dev)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: commands 1 (/feature-dev), agents 3 (code-explorer, code-architect, code-reviewer, model sonnet), skills 0, hooks 0, MCP 0
risks: no hook, no network, no writes outside the project found
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Guided 7-phase flow (Discovery to Summary, headings read) with sonnet agents, moderate fixed cost (754 characters of descriptions), useful for large features but overlaps plan mode and the built-in subagents.
---
## Details
Bodies: feature-dev.md 5097; agents 2111 to 2992 characters; descriptions 754 characters (~190 tokens, estimate tokens = characters / 4 (approximation, not measured with a tokenizer)); local measurement.
Agents forced to model sonnet (they ignore the session model).
Maintenance: latest commit 2026-10-26.
Overlap: plan mode, Explore/Plan agents built into Claude Code; skills codebase-design and grill-me in the library.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Benefit compared with the built-in plan mode: not measured.
