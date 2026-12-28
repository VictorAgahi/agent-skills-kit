# Mods

A mod is a plugin whose code runs inside Claude Code: it can draw (pane, band above the prompt, status line, theme), add a slash command, and observe, change or refuse a prompt or a tool call. It needs Claude Code 2.1.287 or later. Nothing here installs itself: `skills.py` does not know this folder.

## Why this folder stays small

A mod runs with the account's full rights and is not sandboxed: it can read files and environment variables, start programs, call the network, spend the plan's usage, and without the built-in guard it can approve a call that a permission rule would stop (official documentation, read 2026-12-28). In a public index of published mods, of the 11,925 whose calls are reported, 44 % read or write files, 41 % start programs, 36 % read environment variables, 15 % call a model and 10 % call the network (local count on karanb192/awesome-claude-code-mods, scan of 2026-12-28).

Look for the native setting first:

| Wish | Already there |
|---|---|
| A human confirms a push, a release, a deletion | `permissions.ask` rules, which hold in auto and bypassPermissions modes |
| Skills must not run commands while they load | `"disableSkillShellExecution": true` |
| See the context used, the cost, the prompt cache | status line input (`context_window`, `cost`, `prompt_cache`), `/context` |
| Know which skills are never used | `/skill-doctor` |

## Rules for a mod kept here

1. It answers a need that no setting, hook or skill covers, and it is for the person: a mod that feeds text to the model is a hook, with the same burden of proof (`hooks/README.md`).
2. It asks for as little as possible. `claude plugin validate` lists what it hooks and calls without running it: that list is copied in the table below, and `test_skills.py` fails if the code names more than the table allows.
3. One plain JavaScript file, no build, no dependency, short enough to read in one sitting.
4. It fails open and silent when it observes, closed when it guards (a `.catch` handler that refuses).
5. Tests with `claude plugin test`, malformed input included. The CI of this repository has no Claude Code: run them by hand, and write the date and version below.

## The mods

| Mod | What it shows | Hooks | Calls | Tested |
|---|---|---|---|---|
| `last-check/` | One status line when code changed after the last test, type check, lint or build that passed, or when that check failed. No line otherwise. | `tool.call` (Edit, Write, NotebookEdit, Bash) | `$.ui.status` | 9 tests pass, 2.1.358, 2026-12-28; not tried in a live session |

### last-check

Why: agents say little about a doubtful result unless asked. In one study every one of 55 forged passes was admitted when a report was requested, and 52 of 52 stayed unmentioned for two models when it was not (arXiv 2611.23335, preprint). In a one-person field study, 39 % of the challenges sent after a "done" led to new edits (arXiv 2612.31933, preprint). This line gives the person the fact that starts that conversation, without a token and without a word to the model. Whether it changes the outcome is not measured.

```text
last-check: 3 files changed, no check has run since
last-check: 1 file changed since "pytest -q" passed
last-check: "npm test" failed (exit 1), 2 files changed since
last-check: 2 files changed, the exit code of "pytest -q" was hidden
```

The last form means that the shell returned another program's exit code (`pytest | tail`, `pytest; echo done`, `pytest || true`): the run proves nothing by itself.

Limits, by design:
- No line means "no known code change since a check passed", not "the code works". A lint that passes clears the line as well as a test suite: read the name of the check in the next line.
- Files changed by a shell command count only when Claude Code records them (setting `bashEditDiffEnabled`; without it, only some sessions in auto and bypassPermissions modes). Documents, images and temporary folders never count.
- A check it does not know (a custom script) is ignored; the list is one regular expression, `CHECK`, at the top of `hooks/register.js`.
- State lives in memory: a restart or a resumed session starts from zero.

## Try one

```bash
claude plugin validate ~/Developer/skills/mods/last-check    # what it hooks and calls, without running it
claude plugin test ~/Developer/skills/mods/last-check        # its tests, no session and no model call
claude --plugin-dir ~/Developer/skills/mods/last-check       # one session with the mod
```

Permanent use is the person's decision: read the file, then add the folder as a local plugin.

## Mods written elsewhere

Same procedure as a plugin (`plugins/README.md`): read the code, pin the commit, one entry in the folder of its use. Entries that are mods today: `playground-mods` (Anthropic's three samples), `flightdeck` and `prismantis` in `plugins/workflow/`, `cache-tax` in `plugins/avoid/`.
