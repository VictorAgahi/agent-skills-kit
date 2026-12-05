---
name: superpowers
repo: https://github.com/obra/superpowers
license: MIT
commit: 22f0b463e7a5e579904dd6211a520321035526f7
installs: skills 15 (143 103 bytes in total), hooks (SessionStart startup|clear|compact), MCP 0, commands 0, agents 0, binary none
risks: injection of about 3 400 characters at startup, after /clear and after compaction; no network, no telemetry, no writes outside the project found
verified: 2026-12-05
evidence: unverified
verdict: optional
why: good method skills (TDD, debugging, plans), but the whole plugin adds 15 skills and an injection tagged EXTREMELY_IMPORTANT at every startup, while the library already imports what is useful from it.
---
## Details
Files read (gh api, latest commit of 2026-11-03, push on 2026-11-28, not archived, about 333 000 stars): .claude-plugin/plugin.json (v7.0.2, MIT), hooks/hooks.json, hooks/session-start, file listing with sizes.

- hooks/session-start: reads skills/using-superpowers/SKILL.md (3 192 bytes) and injects it as additionalContext inside `<EXTREMELY_IMPORTANT>You have superpowers...`; about 3 400 characters per startup, /clear and compaction (computed: file size plus the wrapper, not measured in a session). No per-turn injection. Pure bash script, no network.
- Skills (bytes): subagent-driven-development 19 740, executing-plans 18 364, writing-skills 16 738, brainstorming 15 190, writing-plans 10 335, test-driven-development 9 578, systematic-debugging 9 530, finishing-a-development-branch 7 781, diagnosing-superpowers 6 941, using-git-worktrees 6 813, receiving-code-review 6 203, dispatching-parallel-agents 6 078, verification-before-completion 3 646, using-superpowers 3 192, requesting-code-review 2 974. Only the descriptions are loaded per turn, the body on demand.
- 15 skills at once consume a good share of the library's cap of 12 routable skills per project (AGENTS.md).

Overlap: the library already imports receiving-code-review from this repo (commit 22f0b46, README.md line 94) and has its own tdd, diagnosing-bugs, handoff; Claude Code has built-in /review, /code-review, worktrees and subagents. Better to import a specific skill than the plugin.

## Unverified
- Measured effect of the skills on quality (no published evaluation read).
- Actual token cost of the descriptions of the 15 skills.
