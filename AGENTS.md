# Skills library: instructions for an agent

This repository is a generic catalogue, not a list to install. Never install the whole library into a project.

Why: model accuracy in choosing a skill degrades when there are too many (above 90 % up to 20 skills, falling beyond 30; one near-duplicate per skill removes 7 to 30 %: arXiv 2601.04748, preprint, GPT-4o and GPT-4o-mini only), and a skill that does not fit costs tokens with no gain (arXiv 2608.23067, preprint). Orders of magnitude. A local measurement at 51 distinct skills found no loss (`docs/measurement-2026-12-05.md`).

Procedure:
1. `python3 ~/Developer/skills/skills.py detect` in the project (read-only): setups found, skills proposed.
2. Show the proposal to the user; only with their approval, `skills.py setup --yes`.
3. Cap: 12 routable skills per project. A skill outside the proposal is added by name (`skills.py add NAME`) when the task needs it.
4. Avoid `add --tag`: a tag installs everything, including outside the stack.

Maintaining this library (any change to `skills/`): follow `skills/curate/SKILL.md`. The goal is fewer, shorter, distinct skills, not more of them:
- Improve or merge an existing skill before adding one; a new skill needs a distinct trigger.
- An import is distilled, not copied whole: `SKILL.md` under 8 000 characters (`test_skills.py` fails above, except the shrinking `LONG_OK` list), size before and after recorded in `SOURCE.md`.
- `python3 skills/curate/scripts/upstream.py` lists imports changed upstream; take only what fixes or adds a real rule.
- Every rewrite is a proposal: Victor reviews it line by line before any commit.

Hooks (`hooks/`), plugins (`plugins/`) and mods (`mods/`): never installed by `add` or `setup`; the user enables them. See the `README.md` of each folder. Details: `README.md`, skill `stack-setup`.

Writing rules for this repository: English, plain ASCII, no emoji; every figure carries its evidence label (peer-reviewed, workshop, preprint, vendor claim, local measurement, unverified).
