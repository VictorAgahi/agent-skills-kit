# A small software factory on your own machine

Date: 2026-12-24. A short guide to run a finite batch of tickets with Claude Code subagents: one approval at the start, one summary at the end, scripts in between. It describes a method, not a
product to install. It follows `docs/software-factory-2026-12-07.md` and replaces its multi-reviewer line with a single reviewer.

Evidence labels: see `README.md`. "Local measurement" below means one run, on one toy project, by the author of the method: an order of magnitude, not a proof.

## The idea in five lines

1. Put the thinking at the entry: a read-only agent looks for what the request does not say, before any code.
2. Put the proof at the exit: a script, not an agent, says whether a ticket works.
3. Keep the loop in a program. The agent that conducts only runs what the program prints.
4. One developer and one reviewer per ticket, two rounds at most, then the ticket is set aside and the batch goes on.
5. The owner decides twice: on the plan (including anything irreversible), and on one summary.

## What a ticket carries

| Field | Why |
|---|---|
| Outcome seen by the user, 2 to 5 criteria, each with a command that shows it | A reviewer without a screen must be able to check it |
| Zone (files or folders) | Two tickets run together only if their zones are disjoint |
| Risk, one line each: deletion, spending, access, first data sent to a third party | Approved with the plan. Found later: the ticket is set aside |
| Proofs required, by identifier | Chosen by rules from what the ticket touches, never removed by an agent |

Useful proof identifiers: `double-submit`, `invalid-input`, `boundary-values`, `targeted-delete`, `targeted-update`, `service-down`, `minimal-payload`, `access-denied`, `old-version-on-new-data`,
`visible-error`, `phone-screen`, `bug-reproduced`. A proof is an automated test that **fails without the code of the ticket and passes with it**.

## Replaying a proof

A script, with no token in its environment and a closed list of test runners:

1. runs the test on the new code: it must pass, and at least one test must have run;
2. puts the new tests on the old code and runs them again: they must fail, on an assertion.

Traps met while building it, each one seen in practice:

- Any failure used to count as "red before": a missing module, a timeout, a killed process. Only an assertion proves something.
- "Run the whole suite" always goes red then green thanks to other tests. Require one precise test file.
- A runner that is present but unusable is "unknown", never "red" and never "green".
- An assertion that quotes an error message ("cannot find module") is still an assertion.

## The loop

```text
developer > gate (diff, secrets, lost tests, missing proofs, project checks) > proofs replayed > one reviewer > merge
     ^------------------- round 1: same developer, with the reasons ----------------'     round 2 fails: set aside
```

- The reviewer did not write the code, and comes back for the correction to read the change only.
- A defect outside the criteria: serious and proven (data lost or wrong, leak, crash) is fixed in the ticket. Minor: a follow-up ticket, at most one created for two delivered. It never blocks.
- State lives in the issues, not in the session. Every write to the tracker comes before the local note, so a killed call can be run again as is.
- Test the loop by killing it after each write. That is where most of its real bugs are.
- Three tickets set aside in a row stop the batch. A batch is finite: 12 tickets at most.

## Keeping the owner's attention

Notify for: a plan to approve, nothing moves any more without a decision, a secret was published, delivered. Nothing else. At most three decisions per summary, each with its options and what each one
changes. If the summary lists every technical choice, nobody reads it: keep what the user will see.

## Guard rails, and their limits

A `PreToolUse` hook that reads commands stops mistakes and shortcuts. It is not a security boundary: a program written then executed escapes it. Real boundaries are a dedicated machine or user, a token
limited to the projects concerned, and a protected main branch. Two lessons:

- Tightening a hook breaks ordinary work first. Keep a test file of ordinary commands per role (a hundred or more) next to the test file of refusals.
- Never run such agents in the account that holds your personal keys without an isolation you have tested on decoy files.

## What was measured

Local measurement, 2026-12-24, one run: a toy expense tracker in plain Node.js, four tickets, real subagents, a local fake of the tracker. Four tickets delivered in 21 minutes with one round each, nine
agents in all, 21 calls to the loop program for 57 seconds in total. The final reviewer found one gap between two tickets that no ticket reviewer could see.
This says the loop works on an easy, new project. It says nothing about an old code base, about cost, or about defects found a month later.

## When to stop

Before starting, write down two numbers: your own minutes per useful ticket, and defects found within 30 days. If the first does not drop by half after twenty real tickets, or if the second rises, keep
only the entry filter, the replayed proofs and the summary, and go back to ordinary sessions.
