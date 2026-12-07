---
name: stack-setup
description: Choose a project's skills from its tech stack - detect reads the repo and proposes a short, justified list, setup installs only that list. Use when starting work in a repo without .claude/skills, or when the project's stack changes.
tags: general, process
---

# Stack setup

Few skills, well targeted: a relevant skill helps, a library installed in bulk degrades the model's choice. A project gets the base (`base` in `setups.json`: `learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`, `repo-upkeep`, plus the user-invoked `correct` and `principle-build-the-lever`) and only the setups its stack justifies.

1. If `~/Developer/skills` is absent, tell the user and stop: do not clone the library.
2. At the project root, run `python3 ~/Developer/skills/skills.py detect` (read-only).
3. Present the proposal to the user: selected setups with their evidence, skills, total, "Outside the library" notes (plugins and built-in commands, never installed by the script).
4. Only with their approval: `python3 ~/Developer/skills/skills.py setup --yes`, with the same options as `detect`.
5. Say what was installed. These are file copies: commit or push nothing without their approval.

Adjust the proposal:
- `--skip NAME` and `--only NAME` remove or keep a skill or a whole setup. They cannot add anything outside the proposal.
- `--with SETUP` adds a setup the files do not reveal but the task requires (example: `--with architecture` for a redesign).

Rules:
- Prefer `setup` to `add --tag`: a broad tag installs too much. `add --tag infra` and `add --tag security` install `cloudflare-one` (26,000 characters on every trigger) even without Cloudflare.
- Aim for at most 12 routable skills per project. If `detect` warns, remove with `--skip` what does not serve the current task.
- Evidence that does not match the real stack (example file, dead dependency): drop the setup with `--skip`.
- A skill already present in the project is never overwritten. `skills.py update` updates unmodified copies.
- A skill outside the proposal is installed by name, on request: `skills.py add NAME`.
