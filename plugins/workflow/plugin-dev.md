---
name: plugin-dev
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/plugin-dev)
license: Apache-2.0
commit: 43fd1f9db0941b2b83cb62268e35970d4a67c202
installs: skills 7, agents 3, commands 1 (/create-plugin), hooks 0, MCP 0
risks: no hook, no network; example and validation scripts in the skills (not run here)
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Reference documentation for writing plugins, useful only when writing one; 6898 characters of descriptions loaded permanently.
---
## Details
SKILL.md: command-development 19061, skill-development 22535, plugin-settings 12073, plugin-structure 13444, hook-development 16220, mcp-integration 12486, agent-development 11108 characters. create-plugin.md 15835. Agents 6132 to 7488.
Total descriptions 6898 characters (~1700 tokens, estimate tokens = characters / 4 (approximation, not measured with a tokenizer)); local measurement by regex.
Maintenance: latest commit 2026-11-10.
Overlap: built-in plugin-authoring and skill-creator skills; writing-for-agents skill in the library.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Accuracy of the docs against the current Claude Code version: not verified.
- Skill scripts (validation, examples): not read in detail.
