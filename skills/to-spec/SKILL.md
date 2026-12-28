---
name: to-spec
description: "Turn the current conversation into a spec and split it into tracer-bullet tickets with blocking edges: no interview, just synthesis of what you've already discussed."
tags: general, process
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec, then the tickets that implement it. Do NOT interview the user; just synthesize what you already know.

Where it lands: `docs/specs/<feature-slug>.md` by default (one file: spec, then tickets). GitHub issues (`gh issue create`) only when the user asks for them; show the issues before creating them.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below.

4. Split it into tickets (section "Tickets" below), pass each through the entry filter, quiz the user on the breakdown, then write both to the target.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>

## Tickets

Look for opportunities to prefactor the code first: "Make the change easy, then make the easy change."

Break the work into **tracer bullet** tickets:

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer.
- A completed slice is demoable or verifiable on its own.
- Each slice is sized to fit in a single fresh context window.
- Any prefactoring is done first.

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately. Work the **frontier**: any ticket whose blockers are all done.

**Wide refactors are the exception to vertical slicing.** A wide refactor is one mechanical change (rename a column, retype a shared symbol) whose blast radius fans across the whole codebase, so no vertical slice can land green. Sequence it as **expand-contract**: first expand (add the new form beside the old so nothing breaks); then migrate the call sites in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, CI green batch to batch; finally contract (delete the old form once no caller remains), blocked by every migrate batch. When even the batches cannot stay green alone, let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### Entry filter

Run it on every ticket, including one that arrives alone (a bug report, an issue):

1. **Is the need real, today?** Reproduce the bug or show the gap in the current tree. "Nothing to do" (already fixed, already covered, not reproducible) is a successful result: write the evidence and close the ticket. Partly fixed is not fixed: name what remains.
2. **What is implicit?** List what the request does not say and the code or the product forces (existing callers, empty and error states, permissions, limits). Settle facts yourself; group the decisions into one batch of questions for the user.
3. **Which proofs are required?** Add them by rule, not by judgment, from the ticket's type, the areas it touches and its words:

| Trigger | Proof added to the ticket |
|---|---|
| Bug | A test that fails before the fix and passes after |
| New endpoint, job or external call | A test that induces the failure and finds the log or metric naming it |
| Logging, or personal or secret data | A test that sends a marked fake secret and does not find it in the output |
| Auth, roles, sharing, any data with an owner | A test where the wrong user is refused, next to the right one allowed |
| Schema or stored format | The previous version of the app passes its tests on the migrated data |
| Public interface or wide refactor | The callers' tests, unchanged |
| A coding norm | The lint, type or CI rule that enforces it, not a sentence |

4. **Does it fit one context window?** If not, split it.

Present the breakdown as a numbered list (title, blocked by, what it delivers, proofs) and ask: does the granularity feel right, are the blocking edges correct, should any ticket be merged or split? Put the questions of step 2 in the same message. Iterate until the user approves.

Ticket shape (a section of the spec file, or one issue each, published blockers first so edges reference real numbers):

<ticket-template>

### <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Start from:** the module, symbol or entry point where the work begins, by name, if known.

- [ ] Acceptance criterion 1 (observable behaviour)
- [ ] Proof required by the entry filter: the command that shows it

</ticket-template>

Same rule as the spec: no file paths or code snippets, except a decision-rich prototype snippet. Do NOT close or modify any parent issue.
