---
name: claude-md-management
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/claude-md-management)
license: Apache-2.0
commit: aecd4c852f10b466245f18383fa6aad8c0b10d57
installs: skills 1 (claude-md-improver), commands 1 (/revise-claude-md), hooks 0, MCP 0, agents 0
risks: no hook or network; edits the project CLAUDE.md on demand
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Audit and update of CLAUDE.md on demand, fixed cost 419 characters; partly overlaps the learn and playbook skills of the library.
---
## Details
SKILL.md 6028 characters, revise-claude-md.md 1357; descriptions 419 (local measurement).
Maintenance: latest commit 2026-02-20.
Overlap: built-in /init command; skills learn, playbook, okf-bundle in the library.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Risk of conflict with the library's own CLAUDE.md conventions (learn/evolve.py): not verified.
