---
name: bulkhead
repo: https://github.com/dooly6276/claude-bulkhead
license: MIT
commit: 8e8faa73abe8cc0aa3b1cadb0dd6a68986cb7fb7
installs: hooks (PreToolUse on Bash, Read, Grep, Edit, Write and Agent, PostToolUse on every tool, SessionStart, SessionEnd, UserPromptSubmit, Stop, Notification, each one a Node 18+ process), skills 1 (8 516 bytes, routable), 6 commands, no MCP, no agent
risks: stops processes left by an ended session (dev servers, test runners, headless browsers) by default; second PreToolUse Bash hook next to RTK; keeps the text of blocked commands in ~/.claude/bulkhead
verified: 2026-12-28
evidence: unverified
verdict: optional
why: For several agent sessions on one machine or one checkout, the only tool read that knows which process, port and git tree belongs to which session; of little use with a single session.
---
## Details
What it blocks, with the reason and the safe command given to the agent: killing by program name while another session is alive, starting a server on a port another session holds, `git add -A`, stash, checkout or `reset --hard` in a tree where another session works, `rm -rf` through an empty variable or on a home folder, a force-push to main, a foreground wait of more than 3 minutes. It also tells the agent that another live session edited the same file in the last 30 minutes (advice, in this tree or in another worktree of the repository).

- Bash rewriting: only with `memoryGuard.autoQueue`, off by default (single `updatedInput` in the files searched, memory-guard.js:225). Compatible with RTK as long as it stays off.
- Process reaper (src/orphan-reaper.js, read for its rules): acts when the owning session is proven gone, never on databases, tunnels, containers, editors or a process started with `BULKHEAD_KEEP=1`. A dev server left running on purpose is stopped: `BULKHEAD_DISABLE=orphan-reaper` turns this part off.
- Commits: refuses Claude as the author of a commit, accepts a `Co-Authored-By` line.
- Network: none, except a probe of localhost ports; SSH only for `bulkhead remote`, on request (PRIVACY.md, search of src/).
- Cost: about 76 ms per tool call (vendor claim, README), no text injected outside a block or a warning; the description of its skill is routable.
- `npx -y claude-bulkhead scan` replays past transcripts and counts what would have been blocked, before any install (reads only, vendor claim). Pin the version to run it.
Native overlap: Claude Code has worktrees; its changelog (read to 2.1.358) fixes cases where `pkill` reached other sessions, but shows no view of the ports, processes or edits of another session.
Maintenance: created 2026-10-13, v0.5.5, latest commit read 2026-12-23, 34 stars, one author.
Files read: manifest, hooks/hooks.json, README.md, PRIVACY.md, SECURITY.md, the skill, orphan-reaper.js (rules and ownership proof), basics.js and memory-guard.js in part, and a search of the 23 files of src/ that the hooks load for network calls, rewrites and logs.

## Unverified
- src/ not read in full: 63 files, about 710 KB, command line and remote parts included. Not run here.
- What happens to a command when two PreToolUse hooks answer, one refusing and one rewriting: not tested with RTK.
