# Skills library: instructions for an agent

This repository is a generic catalogue, not a list to install. Never install the whole library into a project.

Why: model accuracy in choosing a skill degrades when there are too many (above 90 % up to 20 skills, falling beyond 30; a near-duplicate removes 7 to 30 %), and an off-topic skill loads text on every trigger at a cost with no gain (arXiv 2608.23067 and 2610.08875, preprints, take them as orders of magnitude). A local measurement at 51 distinct skills found no loss (`docs/measurement-2026-12-05.md`).

Procedure:
1. `python3 ~/Developer/skills/skills.py detect` in the project (read-only): setups found, skills proposed.
2. Show the proposal to the user; only with their approval, `skills.py setup --yes`.
3. Cap: 12 routable skills per project. A skill outside the proposal is added by name (`skills.py add NAME`) when the task needs it.
4. Avoid `add --tag`: a tag installs everything, including outside the stack.

Hooks (`hooks/`) and plugins (`plugins/`): never installed by `add` or `setup`; the user enables them. See `hooks/README.md` and `plugins/README.md`. Details: `README.md`, skill `stack-setup`.

Writing rules for this repository: English, plain ASCII, no emoji; every figure carries its evidence label (peer-reviewed, workshop, preprint, vendor claim, local measurement, unverified).
