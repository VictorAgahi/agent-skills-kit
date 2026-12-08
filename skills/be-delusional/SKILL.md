---
name: be-delusional
description: "Raise the bar of a task before running it, then rewrite the prompt and stop. Default mode pushes the same axis by an order of magnitude (10x-100x leap, radical subtraction, total systematization, or proof) locked to a hard invariant and an objective proof bar; `deeper` mode asks what a top professional would do instead. Invoke with /be-delusional [deeper] <task>. Not for routine edits or scope growth."
tags: general, process
disable-model-invocation: true
---

# Be delusional

Incremental prompts get incremental work. "Make this a bit faster" gets a tweak; "make this 100x faster" forces profiling, redesign and deleting layers. Landing a third of the way to a 100x goal still beats a 20 % goal, provided the target is locked to an invariant and a real verification bar. Without the guardrail it is vandalism; with it, a forcing function.

## Input

The task is whatever follows `/be-delusional` (after the optional `deeper` keyword). If nothing follows, use the user's most recent request in this conversation. If there is none, ask for the task in one line and stop.

In a codebase, first look briefly at the relevant files, benchmarks, test suite or git history, so the new target rests on real numbers and real surfaces.

## Rules for both modes

- **Same axis, not more scope.** Raise speed, simplicity, coverage, reliability, cost, rigor or depth. Never add deliverables, features or side quests; a suggestion that makes the job bigger rather than better is dropped.
- **Concrete and falsifiable.** Numbers (`10x`, `50 %` deleted, `0` remaining), universal quantifiers (`every`, `all`) or formal criteria. Banned: "world-class", "dramatically improve".
- **No invention.** If you do not know the field well enough to name a source, method or tool, say so.

## Default mode: order of magnitude

Answer four questions, briefly and concretely:

1. **The tame ceiling.** What modest gain does the request settle for, and what local-minimum tweak would it invite?
2. **The lever.** Pick the sharpest escalation (or two that reinforce each other) and state the new target:
   - **10x-100x leap**: a measurable metric (latency, throughput, memory, cost, build time, bundle size, tokens) far past what tuning reaches.
   - **Radical subtraction**: delete 50 %+ of the code, config, dependencies or workflow steps while keeping every required behavior.
   - **Total systematization**: instead of one case, sweep the whole surface or history (every past bug in `git log`, every endpoint, every config flag) into permanent automated checks or property tests.
   - **Exhaustive proof or counterexample**: extract the implicit invariants and verify them formally, fuzz them, or produce concrete counterexamples.
3. **The hard invariant.** What must stay strictly true so the push cannot cheat by cutting corners, dropping edge cases or breaking callers.
4. **The proof bar and the honest floor.** The objective measurement, test suite, diff stat or counterexample search that proves success. If the full target hits a real physical, algorithmic or architectural wall, what evidence proves the true ceiling, so the run stops with a verified win instead of a faked one.

## `deeper` mode: a deeper task, not a bigger one

Keep the goal and the scope; raise the standard. Name the field first (for example "SRE incident response"), then answer for that field:

1. **What a top professional would do that was not asked.** The two or three moves that separate expert from competent work: state the decision the work serves, check base rates, reproduce before fixing, write the counter-argument.
2. **The rawest material.** Primary sources instead of digests: the dataset not the chart, the filing not the article, the logs and code not the bug report. Say where it lives.
3. **Specific methods and tools.** Named techniques, commands, libraries or frameworks, and why each fits.
4. **An external check.** Something other than the user or the model that shows the result is right: a test suite, benchmark, reproduction, ground-truth data, known answer, measurement, reviewer or real user behavior. Say what counts as pass and as fail.

## Rewrite and stop

Write the upgraded prompt in one fenced block, in the user's voice, punchy and copyable. It must contain:

- Default mode: the order-of-magnitude target, the baseline it is measured from, the hard invariant, the proof bar and the requirement to prove the true ceiling if the target is out of reach.
- `deeper` mode: start from the raw material, use the named methods, end with the external check and its pass criterion.

Stop after the rewrite. Offer in one line to run it now; do not start until the user says so.
