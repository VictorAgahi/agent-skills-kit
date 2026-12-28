---
name: token-economizer
repo: https://github.com/microsoft/TokenEconomizer (path: plugin)
license: MIT
commit: 7cdeb264383e9600445b1d86a6d5a4304a540ead
installs: hooks (SessionStart, UserPromptSubmit, PostToolUse and PostToolUseFailure on every tool, Stop, SessionEnd, each one a Python 3.10+ process), 8 slash commands, no skill, no MCP, no agent
risks: writes deny rules into the repository's .claude/settings.local.json by default, starts claude -p on its own (haiku) to judge a stuck turn, tested by its authors on Claude Code 2.1.300 to 2.1.329 only
verified: 2026-12-28
evidence: preprint
verdict: optional
why: The only token saver found with a published cache-aware measurement (-23.6 and -30.9 % on two Claude models, by its own authors), but the default setup is not the one measured and hides tools from the agent; start with toolprune=propose.
---
## Details
Learns from past sessions of a repository. Three mechanisms (tokeneconomizer/plugin/config.py):
- `toolprune` (default `auto`): once a tool stayed unused long enough and the repository has been idle, adds a bare-name `permissions.deny` rule to `.claude/settings.local.json`, which removes the tool's definition from the context. `propose` writes nothing before `toolprune apply`; `toolprune restore` takes its own rules back.
- `loopguard` (default `nudge`): a turn that looks stuck goes to a judge (`claude -p --tools "" --max-turns 1`, haiku), then gets one redirect.
- `microskills` (default `off`): facts about the repository injected at session start.

Evidence (arXiv 2610.22732, preprint by the same authors, 277 SWE-bench tasks, 3 seeds, cost with cache, Claude Code 2.1.170): -23.6 % on Sonnet 5 (tasks solved 76.0 against 74.7 %), -30.9 % on Opus 4.8 (73.0 against 74.0 %) with the three mechanisms on. Alone: tool pruning -13.2 and -17.7 %, micro-skills -11.8 and -14.3 %. It learns: five repositories out of six cost more at first, all six cost less from the sixth task on. Recent versions of Claude Code already defer most built-in tools behind a search tool, which reduces what pruning can still remove: not measured.
Compatible with RTK: no `updatedInput` in the files read, and the paper measures both together (-23.5 and -33.2 %).
Network: none found in the files read, except a feedback form sent only on an explicit choice. State in `~/.tokeneconomizer`. Off switch: `TE_DISABLE=1`.
Maintenance: created 2026-10-13, plugin 0.1.0, latest commit read 2026-12-18, about 9 800 stars.
Overlap: `hooks/scripts/loop_guard.py` for stuck turns (no model call), `/skill-doctor` and `claude plugin details` for unused skills and plugins.
Files read: README.md, plugin/ (manifest, hooks.json, launcher, 3 of the commands), tokeneconomizer/plugin/ (config, controller, denylist, feedback, hook, sidecall, toolcheck), tokeneconomizer/toolprune/.

## Unverified
- The rest of the package (micro-skill proposer, loop-guard thresholds, bootstrap download path) was not read.
- Behaviour on Claude Code after 2.1.329, and the saving with the default settings.
- No independent replication found.
