---
name: frontend-design
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/frontend-design)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: skills 1 (frontend-design), hooks 0, MCP 0, commands 0, agents 0
risks: none
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: Near-duplicate of the frontend-design skill already in the library (9363 versus 9399 characters, different files but same topic): installing it as well degrades routing.
---
## Details
SKILL.md 9363 characters, description 204. No script, no hook.
Maintenance: latest commit 2026-10-26.
Overlap: ~/Developer/skills/skills/frontend-design/SKILL.md (9399 characters, non-empty diff); keep the library copy.
If the plugin is preferred to follow Anthropic updates, then remove the local copy: never both.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Nature of the differences between the two SKILL.md files: diff not analyzed.
