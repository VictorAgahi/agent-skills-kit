---
name: curate
description: Curate this skills library - distil an import instead of copying it, improve or merge before adding, track upstream changes, prune what never triggers. Use when adding, importing, updating, merging or removing a skill in ~/Developer/skills, or when asked to clean up the library.
tags: process
disable-model-invocation: true
---

# Curate the skills library

Goal: fewer skills, each short, distinct and alive. Every character of a `SKILL.md` is paid on each trigger, and a near-duplicate costs routing accuracy (figures and labels in `AGENTS.md`). An import is raw material, not a finished skill.

Hard rule: this library forbids a model-written skill without line-by-line human review (README, design principles). The agent proposes a diff; Victor reads it; nothing is committed before his ok.

## Before adding anything

1. Search the library for overlap: `grep -ril "<topic>" skills/*/SKILL.md` and read the descriptions of `python3 skills.py list`.
2. Overlap found: improve that skill (add the missing rule, sharpen its description) or merge into it. A new skill is justified only by a distinct trigger, not by a distinct author.
3. No overlap: write or import it, then distil (below).
4. Refuse an import that loads its instructions from a remote address at run time (what was read is not what will run), that runs a command while it loads (an exclamation mark before a backquoted command or a code fence), or whose licence excludes a use or a vendor. Remove `allowed-tools` from the copy unless each entry is needed and narrow.

## Distil an import

Read the original in full first (the import rule in the README still applies: pinned 40-character SHA, license, `SOURCE.md`, "Read in full").

Measure what the model already knows: ask it for the skill from the topic alone, source unseen. The import is worth what that draft lacks.

Keep in `SKILL.md`:
- The workflow and the decisions: what to do in which order, when to stop, keep-or-revert rules. When space runs out, examples go before steps.
- Checks the agent can run itself in the project; a check it cannot run is noise.
- Non-obvious rules and their signature (what to look for in the code), the traps the model gets wrong without the skill.
- Pointers to references: "open X when you reach Y".

Cut, or move to `references/` when it is still useful on demand:
- What the model already knows: generic definitions, textbook tables, "When to use" lists that repeat the description, motivational overviews.
- Repetition: the same rule restated as rationalization, red flag and checklist item. Keep one form, usually the rule plus one checklist line.
- Long code examples (references), arbitrary numbers without a source (drop or label them).

Sort every claim of the import (and of any skill being shortened) into one of three buckets (from `earn-your-tokens`, DannyMac180/skills at 4f66c0a, MIT):
- **Restates code**: repeats types, layout, scripts or config the repo already answers. Delete.
- **Enforceable**: a test, lint, type or CI check can catch it. Write the check, make it pass on the clean repo and fail on a violation, then delete the prose.
- **Irreducible**: a judgment call no check catches. Keep, tightened.

Then:
- Target under 8 000 characters for `SKILL.md` (counted in characters, as the test does, not bytes), ideally 4 000 to 6 000.
- Leave the description unchanged: it drives routing, and `measure.py` measured it. Change it only with a rerun of `python3 measure.py`.
- Plain ASCII, no emoji, tags line in the frontmatter.
- Keep upstream references untouched unless they are wrong: they are the pinned copy, easy to diff on the next update.
- In `SOURCE.md`, under Modifications, add one "Distilled on <date>" line: size before and after, what was cut, what moved, and that Victor reviewed it.
- Check: every relative link and `#anchor` resolves, every file under `references/` is still named in `SKILL.md`, and anything cut is either generic or listed in `SOURCE.md`.
- Apache-2.0 imports: `SOURCE.md` states the file was modified (license section 4b).
- Update any size quoted in `README.md`.
- If the skill was in `LONG_OK` in `test_skills.py`, remove it from that list.

## Track upstream

`python3 skills/curate/scripts/upstream.py [NAME ...]` (read-only, uses `gh api`): lists imported skills whose original folder changed since the pinned commit, with the compare URL.

For each hit: read the diff, keep only the changes that fix an error or add a real rule, apply them to the distilled version (not by re-copying the original), move the pinned SHA, and note the update in `SOURCE.md`. A change that only adds volume is skipped, and the SHA still moves, with "reviewed, not taken" in `SOURCE.md`. The script names a licence file that changed: read the new text before moving the SHA.

## Prune

Diagnose before rewriting a skill that disappoints: does it load (routing), is it followed (adherence), does its check cover what the task asks (scope)? In the one study that compared the three, only a wider check raised the results (arXiv 2612.26833, preprint). In Claude Code, `/skill-doctor` lists unused skills and their cost, and `claude plugin eval` compares with and without (real, paid model calls).

A skill is a candidate for removal when it never triggers in the projects that install it, when another skill covers it, or when its upstream is abandoned and it has gone stale. Propose the removal with the evidence; delete only after Victor agrees, and remove it from `setups.json`, `README.md` (credits, lists) and `measure.py`.

## Finish

`python3 test_skills.py` ends with `ok`. Report in one line: skills touched, characters before and after, what is proposed but not done.
