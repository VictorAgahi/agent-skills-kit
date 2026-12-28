---
type: playbook
title: <Task title>
description: <One sentence: what, for whom, in what state it ends>
tags: []
generated: { by: "human:<id>", at: "<YYYY-MM-DDTHH:MM:SSZ>" }
---

## Inputs
- To read (this time): `<exact path>`
- Reference (every time): `<exact path>`

Do NOT load: <what an overzealous agent would wrongly read: other playbooks, the whole reference folder>.

## Scope
May change: only <environment>, owned by <who>, part of <component>. Anything else: stop and ask.

## Before
- [ ] A missing or empty input: stop and say which one.
- [ ] <Condition or approval to obtain before acting>

## Do
- [ ] <Step, with the exact command, run from the project root>

## Done when
- [ ] **Single check**: <a concrete act: a person reads X / `<script>` confirms Y>. If it is not a person, write `check.md` next to the output: first line `pass` or `fail: <reason>`; on `fail`, stop.
- [ ] Documentation and log up to date; commit validated (with the user's approval).
