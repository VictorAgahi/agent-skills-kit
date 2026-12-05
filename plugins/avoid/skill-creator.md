---
name: skill-creator
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/skill-creator)
license: Apache-2.0
commit: 2a40fd2e7c52207aa903bd33fc4c65716126966e
installs: skills 1 (skill-creator, with python scripts and eval-viewer), hooks 0, MCP 0, commands 0, agents 0
risks: scripts run_eval.py / improve_description.py run claude -p as a subprocess (billed LLM calls) on demand
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: Duplicate with no added value of the anthropic-skills:skill-creator skill from the Anthropic skills pack, often already present, and a 32987-character SKILL.md.
---
## Details
SKILL.md 32987 characters (~8200 tokens on invocation, estimate tokens = characters / 4 (approximation, not measured with a tokenizer)), description 319 characters. Scripts: run_eval.py, run_loop.py, improve_description.py, eval-viewer/generate_review.py; description optimization calls claude -p via subprocess (read in run_eval.py line ~71).
Maintenance: latest commit 2026-04-23 (the oldest of the batch).
Overlap: anthropic-skills:skill-creator (Anthropic skills pack); writing-for-agents skill in the library.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Exact identity between this plugin and the built-in anthropic-skills:skill-creator skill: not compared byte by byte.
