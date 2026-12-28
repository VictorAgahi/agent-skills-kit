# Context and token hooks

Eight small scripts (standard library, no network, no model call). Source: a research report on hooks (not versioned; arXiv papers cited in it). Nothing here installs itself.

## What the evidence supports, and what it does not

- The number of turns explains 84% of cost variance versus 4% for observation size (workshop, arXiv 2610.15093). A hook that saves characters but causes one extra turn loses money.
- Deleting or rewriting history breaks the cache: 0 of 42 configurations cheaper at cached pricing (preprint, arXiv 2610.35496). None of these hooks does it.
- No percentage gain is claimed here: the first hook (log) exists to measure it. Keep a hook only if the cached cost drops at equal success.

## The hooks

| File | Event | Default | Role |
|---|---|---|---|
| `scripts/metrics_log.py` | `Stop` (async) | on | writes `~/.claude/metrics/<session>.json`: requests, tokens, cache read and written. Nothing is sent to the model. |
| `scripts/loop_guard.py` | `PreToolUse` Bash, Read, Grep, Glob, WebFetch, Edit, Write, NotebookEdit | on | flags a call repeated without progress: 3rd and 6th time with no new call and no new edit in between, one hint per stall, whatever the length of the cycle. Never blocks. It sees calls, not results: polling the same command is flagged too. |
| `scripts/quiet_env.sh` | `SessionStart` | on | quiet-output variables (`NO_COLOR`, no progress bar). Writes nothing to the context. |
| `scripts/precompact.sh` | `PreCompact` | on | compaction instruction: keep the user's rules word for word, goal, decisions, test commands, errors, modified files. |
| `scripts/edit_check.py` | `PostToolUse` Edit, Write | per stack | syntax check (py, json, sh, js) after an edit; silent when all is well. The only hook that calls a program (`bash -n`, `node --check`, which execute nothing). |
| `optional/test_tail.py` | `PreToolUse` Bash | not wired | keeps the tail of test output, preserves the exit code, writes the full output to a file. **Never with RTK** (two Bash command rewriters: undocumented combination). |
| `optional/read_window.py` | `PreToolUse` Read | off | caps the read of a long file. Active only with `SKILLS_HOOK_READ_WINDOW=1`. Marginal gain, old evidence. |
| `optional/pin_check.py` | `PostToolUse` Edit, Write | not wired | flags unpinned versions in the edited file: `uses:` without a 40-hex SHA in workflows, `FROM` without `@sha256`, YAML `image: name:tag` without digest or `:latest`. Adds context, never blocks. Switch `SKILLS_HOOK_PIN_CHECK=0`. Pairs with the `renovate-homelab` skill (pin, then let the bot bump). Wire by hand: `{"matcher": "Edit|Write", "hooks": [{"type": "command", "command": "python3 <HOOKS_DIR>/pin_check.py", "timeout": 10}]}`. |

All fail silently (exit 0) and never return `allow`. Global switch: `SKILLS_HOOKS_OFF=1` in the environment of the shell that launches `claude`. Per-hook switches: `SKILLS_HOOK_LOOP=0`, `SKILLS_HOOK_EDIT_CHECK=0`, `SKILLS_HOOK_TEST_TAIL=0`.

## Install (human step)

```bash
python3 ~/Developer/skills/skills.py hooks          # copies the scripts to ~/.claude/hooks/skills/ and prints the fragment
python3 ~/Developer/skills/skills.py hooks --stack  # adds the per-stack fragment (edit_check)
python3 ~/Developer/skills/skills.py hooks --print  # prints only, copies nothing
```

The command checks `SHA256SUMS`, copies, then **prints** the fragment with absolute paths. It never writes to `settings.json`: merge by hand into `~/.claude/settings.json` (or into a project's `.claude/settings.json` for `--stack`), **appending** to the existing `Stop` and `PreToolUse` arrays without replacing them, then check in `/hooks`.

## Measure before keeping

1. Pick five replayable tasks with a success criterion.
2. Run each twice per variant (`SKILLS_HOOKS_VARIANT=base`, then the hook name), one hook at a time.
3. Read `~/.claude/metrics/*.json` and compute the cached cost (reads at 0.1 times the input price, 0.05 on Opus 5.5 and 5.6 and Sonnet 5.5 and 5.6; writes at 1.25 or 2 times: https://platform.claude.com/docs/en/build-with-claude/prompt-caching, read 2026-12-24). Never conclude on raw tokens.
4. Ten runs remain noisy: a gap of a few percent is not a result.

## Security

- A hook is code that runs with the account's full rights, every session, without confirmation. A hook added here follows the rule for imported skills: full read, checksum in `SHA256SUMS`, review of the diff on every change. `test_skills.py` fails if a checksum differs or if a script contains `curl`, `wget`, `urllib`, `socket`, `import requests`, `http`, `eval(` or `base64`.
- The fragment references only absolute paths under `~/.claude/hooks/skills/`: a cloned repository cannot substitute the script.
- Do not put these hooks in the `.claude/settings.json` of a shared repository without agreement: `claude -p` and the SDK run them as already approved.
- `skills.py add` never installs a hook. Adding a skill and enabling a hook are two decisions.
- None of these hooks is a guard. A hook that must stop an action needs `"onFailure": "block"` in its settings entry (Claude Code 2.1.295+), exit code 2 and a reason on stderr. Without the field, a crash or a timeout lets the action through (official documentation, read 2026-12-28; also measured on four agents, arXiv 2612.16477, preprint).
- Before writing a guard, look for the setting that already does it: a `permissions.ask` rule such as `Bash(git push *)` asks a human even in auto and bypassPermissions modes, and refuses when nobody can answer (it matches the text of the command: `git -C . push` escapes it), `permissions.deny` refuses, `"disableSkillShellExecution": true` stops the commands a skill runs while it loads. A `PreToolUse` hook does not see those commands. Text added by a `PreToolUse` hook reaches the model with the result, after the call has run.
- Unverified: the scripts were run on dummy JSON inputs (`loop_guard.py` also on the 220 recorded calls of one real session, 2026-12-28: no hint), not wired into a real session. To be confirmed at installation (array merge, display in `/hooks`).

## Do not add

History rewriting or deletion, a second Bash rewriter next to RTK, text injection on every prompt, a large context block at startup, refusal to re-read, a generic `Stop` gate of the "run the tests" kind, `prompt` or `agent` hooks on frequent events, `http` hooks or telemetry. Reasons and sources: hooks report, section "Hooks a ne pas utiliser" (hooks not to use).
