---
name: code-review
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/code-review)
license: Apache-2.0
commit: 9780cf407f5593727b668bae95a0c4ae2e0de1ae
installs: commands 1 (/code-review), skills 0, hooks 0, MCP 0, agents 0 (spawns subagents on the fly)
risks: no hook; uses gh (GitHub network) and posts PR comments only with --comment
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: Duplicate with no added value of the /code-review built into Claude Code (which also offers --comment and --fix).
---
## Details
Command code-review.md (7329 characters, description 58 characters): review of a GitHub PR as a multi-agent pipeline: haiku eligibility agent, haiku listing of CLAUDE.md files, sonnet summary, 4 agents in parallel (2 sonnet for CLAUDE.md compliance, 2 opus for bugs), then validation by subagents, and optionally inline comments via gh / mcp__github_inline_comment__create_inline_comment.
Fixed cost: ~58 characters of description (local measurement, regex on frontmatter); per-call cost high (8+ subagents including 2 opus), not measured.
Maintenance: latest commit 2026-10-26.
Overlap: the built-in Claude Code /code-review command (effort levels, --comment, --fix) covers the same need; skills receiving-code-review and pr already in the library.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Compared quality of the two reviews: not measured.
