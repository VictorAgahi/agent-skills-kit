---
name: playground-mods
repo: https://github.com/anthropics/claude-code-playground (path: claude-code/mods)
license: Apache-2.0
commit: 569c5283d9a0a7ee7938df85bb32e4f48cbb8c86
installs: three separate mods (blast-radius, replay-theater, token-weather), no skill, no MCP, no agent, no text for the model except the reason of a refusal
risks: blast-radius starts git, find, du and the project's migration status command with the user's rights, and one risky command waits for an answer for up to 10 minutes
verified: 2026-12-28
evidence: unverified
verdict: optional
why: Three short sample mods by Anthropic, readable in one sitting; blast-radius is worth a try, it shows what a destructive command would destroy before the person answers, which a permission prompt does not.
---
## Details
- `blast-radius` (22 555 bytes, read in full): holds `rm -r`, `git reset --hard`, `git clean`, `git checkout -- .`, a forced push and database migrations; a pane lists the files, commits or migrations concerned, then Proceed or Cancel. An error, an interruption or 10 minutes without an answer refuses the command. It sees the command before the PreToolUse hooks of the settings do, so before RTK rewrites it (official documentation on the order of mods, read 2026-12-28).
  Limits stated by its README: reads the text only (`bash -c`, `xargs rm`, `timeout 5 rm` escape it), "a safety net, not a permission system"; the migration listing runs the project's code before the answer. Do not use it unattended: the command is refused after 10 minutes.
- `replay-theater` (10 061 bytes, read in full): after a turn, steps through its edits one diff at a time (`/replay`). Reads the previous content of a file before a write, changes nothing.
- `token-weather` (4 246 bytes, read in full): draws the state of the context window above the prompt; duplicates the status line and `/context`.
The band above the prompt belongs to one mod at a time: in a narrow terminal, another mod can hide the buttons of blast-radius.
Try one for a session: `claude --plugin-dir DIR`. "Not an official Anthropic product; no support" (README of each mod).
Overlap: `permissions.ask` rules ask for the same commands without showing their effect, and hold in every mode; keep both.
Maintenance: latest commit of the pin 2026-10-01, about 1 800 stars; built on Claude Code 2.1.280.

## Unverified
- Not run here, and not tested on versions after 2.1.285 by its authors.
- The author's fixes to blast-radius were tested against a stand-in, not in a live session (its README).
