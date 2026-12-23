# Software factory with this library: design rules (2026-12-24)

Status: research and proposal, to be reviewed line by line. It replaces `software-factory-2026-12-07.md` wherever the two disagree (list in section 9); the older file keeps the history, the stage table and the import analysis.

## 0. How to read this

- **[E]** the sentence rests on a source opened for this document. **[I]** the rule is an inference: the sources make it plausible, none tests it.
- Every figure carries a label: peer-reviewed, preprint, vendor claim (a company describing its own system, including its documentation). None of these sources compares a factory with a control.
- Studies were read on arXiv on 2026-12-24: abstract, plus a keyword search of the full text for the figures and limits quoted here. No paper was read end to end. Company posts were read as pages, not through a summarizer.
- "Claude not tested" is written where it applies: a result on other models may not transfer.

## 1. The line in one picture

```text
request -> entry filter -> plan (one human appointment) -> wave of tickets -> merge -> watch
            |                                               |
            |- nothing to do (closed with evidence)         |- build in one context, proofs first
            |- questions, grouped for the appointment       |- gates in code: lint, types, tests, required proofs
            |- too big: split                               |- one reviewer, resumed once on the delta
                                                            |- still open: back to the human
```

What goes in is a need. What comes out is a merged change with the proofs its ticket asked for, or a written reason for doing nothing.

## 2. The rules

| # | Rule | Basis |
|---|---|---|
| 1 | No ticket is coded before the entry filter; "nothing to do" is a success | [E] for the failure it prevents, [I] for this exact filter |
| 2 | Needs become executable proofs, added by rule | [I], from several [E] |
| 3 | One context builds; more agents only where a comparison shows they help | [E] |
| 4 | One reviewer, resumed once on the delta, two rounds in total | [I], from vendor accounts and one study |
| 5 | No roles copied from an organization chart | [I], partly [E] |
| 6 | Finite waves of tickets that do not touch the same code | [E] for the conflict, [I] for the wave |
| 7 | Human decisions grouped at the plan | [I], from two [E] |
| 8 | State lives outside the sessions | [E] as practice, no measurement |
| 9 | What a script can enforce is not left to prose | [E] |
| 10 | Autonomy is earned in shadow mode, per risk tier | [E] as practice of one company |

## 3. Entry filter and required proofs (rules 1 and 2)

The filter has four questions. It runs before any code, and its output is the ticket.

**Is the need real?** Agents act even when they should not: on 200 tasks where the bug was already fixed, five models still changed the code in 35 to 65% of cases (arXiv 2605.07769, preprint). Asking them only to reproduce the bug first did not help; adding that abstaining is a valid outcome did, from 65.0 to 80.5% correct abstention for Sonnet 4.6 and from 60.5 to 88.5% for GPT-5.4 mini. The same wording made agents abstain too often on bugs that were only partly fixed. So: "nothing to do" is an allowed result, it needs evidence, and "partly fixed" is a separate answer. As practice, the Astro maintainers run each phase (reproduce, diagnose, verify, fix) in an isolated subagent to counter the same bias, and report going from over 200 open issues to about 30 (Cloudflare blog, vendor claim).

**What is implicit?** In 163 repository tasks, failing to recover an implicit requirement was the main cause of failure, in 24.5 to 46.0% of agent runs depending on the setup (arXiv 2608.09072, preprint; Claude Code with Sonnet 5 among the setups). Asking pays when somebody answers: on tasks with details removed, a scaffold with Claude Sonnet 4.5 went from 54.8% resolved without asking to 69.4%, with about 3 questions on 344 of 500 tasks (arXiv 2603.26233, peer-reviewed, EMNLP 2026). The gain comes from the answers, not from having a separate detector: the same model simply told to ask first reached 70.4%, with one long question on nearly every task. The answers were simulated by a model that knew the full ticket; a real person will do worse.

**What does the ticket say?** Useful to an agent: where to start, the expected behaviour, a runnable reproduction. Longer reports are associated with lower success (arXiv 2607.07593, preprint; correlation for length, controlled removal for location and expected behaviour, Claude not tested in the controlled part). Hence a short ticket with a "Start from" line.

**Does it fit?** One ticket, one context window. If not, split. [I]

### Proofs by rule

Agents do not add the unspoken qualities on their own, and asking in prose helps only a little:

- Security: when the task never mentions it, 73.6 to 91.3% of results work but at most 25.1% are both working and secure; one reminder sentence added 15 to 21 points for three of the four models retested (none of them Claude), and most tasks stayed insecure (arXiv 2610.14766, preprint).
- Observability: generated services gave a clear, fault-specific signal for at most 13.99% of injected faults, despite having logs; a dedicated skill added 1.0 to 8.7 points, the smallest gain being on Claude Opus 4.8 (arXiv 2607.05785, preprint).
- Logging requests written in instructions were not followed 67% of the time in 4,550 agent pull requests (arXiv 2604.09409, preprint, abstract only; the pull requests predate current models).
- Tests: files with full line coverage can kill zero mutants (arXiv 2612.22284, preprint, eight repositories). Coverage is not a proof.

So each need is written as something a command can fail. The table is applied from the ticket's type, the paths it will touch and its words, by a script or a fixed checklist, not by asking a model whether monitoring would be nice. [I]

| Need | Trigger (type, path or word) | Proof required in the ticket |
|---|---|---|
| Correct fix | bug | a test red before, green after |
| Monitoring | new endpoint, job, queue, external call | a test that induces the failure and finds the one log event or metric that names it |
| Logs without secrets | logging code, personal data, tokens | a marked fake secret goes through the feature and is absent from the captured output |
| Access control | auth, roles, sharing, anything with an owner | the wrong user is refused, the right one is allowed, both in the same test file |
| Compatibility | schema, migration, stored format, public API | the previous version of the app passes its tests on the migrated database |
| Norms | any code | the lint, type or CI rule, never a sentence in the ticket |
| Behaviour in the product | user-visible change | a run of the real app (skill made by `create-verification-skill`, or the built-in `/verify`) with its capture |

The compatibility proof is the expand, migrate, contract pattern made testable: both versions run side by side during an update, so the old one must work on the new schema (GitLab documentation, https://docs.gitlab.com/development/multi_version_compatibility/). A change that cannot pass it is a one-way door and goes to the human at the plan.

A path can trigger a proof by mistake (a lockfile that matches "secret"). Keep the rule table in the repository, and fix the pattern rather than skip the proof. [I]

## 4. Build and review (rules 3, 4 and 5)

**One context builds.** On the newest models tested (Sonnet 5, Gemini 3.8 Flash), a tuned single agent matched or beat every multi-agent system, at up to three times less cost (arXiv 2612.28759, preprint). Limit: its coding test is SWE-bench Lite, short single-issue fixes. On building whole programs, parallel subagents added about 1 to 5 points at up to 3.8 times the cost, more on hard tasks, and part of the gain came from checking more or from starting with a fresh context (arXiv 2611.33893, preprint). Practical reading: use a fresh session per ticket before using more agents; use a subagent to keep noise out of the context. [I]

**No organization chart.** No source found here tests job titles (a "CTO" or "QA" agent); that is a lack of evidence, not proof that they fail. The nearest result: a strong model directing a weak one reached 62% against 60% for the strong model alone, with far fewer strong-model tokens; planning and exploration brought 11 points, reviewing alone 2, and a weak model directing a weak one did worse than working alone (arXiv 2603.26458, preprint, 200 tasks). What matters is a gap in capability and a real transfer of information, not the title. Counter-example to keep in mind: Kiro splits its reviewers by concern (design, root cause, user experience) and reports that it helped (vendor claim). Split by domain of the product or by proof, and only when one context no longer suffices. [I]

**The reviewer is a filter, not the gate.** Claude Opus 5.5 at high effort accepted 41% of 51 plausible but wrong patches, and no setting of 12 models was a reliable gate; low effort was worse, high was not shown better than medium (arXiv 2611.33639, preprint). For 26 of the 51, the issue may not have required what the failing test checks: those may be missing requirements rather than missed bugs, which is the entry filter's job. On known historical bugs the best reviewer found 71.9% in its first five comments, with a drop of up to 25.5% on one company's private repositories (arXiv 2610.13668, preprint). The gate is therefore the set of executable proofs; the reviewer looks for what they do not cover.

**One reviewer, one resume, two rounds.** Kiro first required every comment to be resolved: comments came round after round, each fix drew new ones, and after five rounds "a ten-line fix has become a small subsystem". They now separate blocking findings (place, evidence, trigger, consequence) from follow-ups, and check that a fix is proportionate (vendor claim). Stripe stops after two CI rounds and hands the branch to a person, citing diminishing returns (vendor claim). The cap of two is a convention borrowed from there, not an optimum. Resuming the same reviewer on the delta avoids paying for the whole context again and avoids new taste; its cost is a reviewer that may defend its first reading. If a second opinion is needed, use another model family rather than another round: families differ in the errors they make (same study as above). [I]

**Steps that can be code are code.** Git operations, linters, pushes and test selection run as deterministic nodes between agent steps at Stripe (vendor claim). Prose process rules are followed about half the time or less: 38.4 to 52.5% for four models, no Claude among them (arXiv 2612.12229, preprint).

## 5. Waves, plan and state (rules 6, 7 and 8)

**Conflicts are real, chat between agents does not fix them.** When two agents receive tasks that require incompatible edits to the same code, success falls from 62% (one agent given both tasks) to 16% with Claude Opus 4.8 in Claude Code; a communication channel recovered a small part (arXiv 2611.00314, preprint). The 16% is a success rate on tasks built to contradict each other, not how often contradictions happen. In the wild, 27.67% of 107,026 agent pull requests conflicted with their base, but only open or never-merged pull requests were counted (arXiv 2604.03551, peer-reviewed, AIware 2026), so the rate for a healthy line is unknown.

**Finite waves.** [I] A wave is a set of tickets with no blocking edge and no shared code area between them. It is planned, built, merged and closed; then the next one is planned on the real tree, using what the first one reported. Two reasons: Cursor found full upfront planning too rigid and now has every worker hand its findings back to the planner (vendor claim); and a wave has an end where a person can stop, look and change course. The same Cursor post argues against over-correcting: an integrator agent through which all work passed became the bottleneck and was removed, and requiring a perfect state at every commit stalled the system. Merge order belongs in a script.

**Decisions grouped at the plan.** [I] People who refuse an agent's action often use the refusal to give new information: in 88% of 280 refusals that redirected the agent, the text stated something no earlier prompt had said (arXiv 2612.36092, preprint; most refusals carry no text at all). Removing the prompts therefore removes a channel for requirements. Give it back once per wave, as one page: what will be built, what will not, the grouped questions with a recommended answer each, the one-way doors, the proofs per ticket. Between two appointments the line does not ask; a blocked ticket is parked and the others continue.

**Fewer prompts need a harder boundary.** In a stress test on deliberately ambiguous requests, Claude Code's auto mode (with Sonnet 4.6) let through 81.0% of the actions that went beyond the authorization, against the 17% the vendor reports on ordinary traffic; edits to project files are not classified at all (arXiv 2604.04978, preprint; first submitted in April 2026, the mode may have changed). An unattended line needs a sandbox and credentials that cannot do the damage, not a classifier alone. [I]

**State outside the sessions.** Astro's pipeline is a state machine carried by issue labels, with no other state (vendor claim). Everything a new session needs is in the ticket, the branch and a short event log written by scripts. The test: kill any session at any moment, start a new one, lose at most one step. [I]

## 6. After the merge

- **Diagnosis yes, repair on rails.** The best agent found the root cause in 25.3% of realistic incident reports and 10.0% of hard ones (arXiv 2607.28545, preprint). An agent can gather evidence, open a ticket and propose; the action in production is a rehearsed script (roll back, restart) or a person. [I] Runway reports about 140 alerts in two weeks fixed with one call to a person, but these are breaks of the main branch, with known fixes tried first (vendor claim): a narrower problem.
- **An incident enters by the front door**: it becomes a ticket, goes through the filter, and its proof is the alert that should have fired. [I]
- **Erosion is slow and prompts do not stop it.** Structural erosion rose in 77% of trajectories; quality instructions lowered the starting level, not the slope (arXiv 2603.24755, preprint). On repositories built by agents, later maintenance tasks succeeded in 50.3 to 76.0% of cases against 93.3% on the reference (arXiv 2612.25624 v2, preprint, 13 builder models, no Claude).
- **Cleanup on a signal, not on faith.** Cleanup triggered by a monitor gave the largest reduction overall, but almost all of it on the weaker models; for Claude Sonnet 4.6 the added code went slightly up, from 22.1 to 28.7 (arXiv 2612.01914, preprint). So measure before paying for it. A cheap signal: areas of the code where tickets need more rounds than others of the same size (Runway's "friction" map, vendor claim). [I]

## 7. How far to automate the merge

One published ladder (Runway, November 2026, all figures vendor claims): an agent rates each change low, medium or high risk and rounds up; it first approved beside people, who objected to 15 of 977 approvals; only then could low-risk changes merge on its approval. About one in a thousand of those was reverted against one in two hundred approved by people, and the authors themselves note that the first group is mostly low risk. Migrations, secrets and authentication always go to a person.

Rule: a tier opens after a written period in shadow mode with a threshold fixed beforehand, and closes again on the first escape. [I]

Do not steer on volume: across 500,000 developers, agent use raised commits by 240% cumulatively, projects by 80% and releases by 30% (NBER working paper 35275, preprint). Count merged tickets whose proofs still pass a month later, rounds per ticket, minutes of human attention, tickets closed with "nothing to do", and reverts.

## 8. With this library and Claude Code today

- Setup: `skills.py setup --with factory`, unchanged (10 routable skills with the base). `observability-and-instrumentation` is not added to it: install it by name for a ticket that carries a monitoring proof. The evidence above favours the proof over the skill, and 92 of 98 public skills had no significant effect in a paired benchmark (arXiv 2603.15401, preprint).
- Skills that carry these rules: `to-spec` (entry filter, proofs), `interrogate` (one resumed pass, two rounds, "Unstated"), `observability-and-instrumentation` (one fault, one named signal; fake secret), `create-verification-skill` (run of the real app), `blast-radius` and `pr` (one-way doors).
- Claude Code, checked in its documentation on 2026-12-24 (https://code.claude.com/docs/en/...):
  - `advisor`: deprecated, off from 2027-01-05 for subscriptions and Console accounts and from 2027-01-20 on the cloud platforms. Do not build a line on it.
  - `goal`: the session continues until a separate model confirms a stated condition. It judges what the transcript shows and runs nothing itself, so the condition must be a command and its result.
  - `workflows`: a script that starts agents, 16 at once by default and 1,000 per run; no human input during a run. One wave stage per workflow, the appointment between two of them.
  - `sub-agents`: a subagent may start its own, three layers deep by default (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, 1 turns it off). A developer with its own reviewer needs two.
  - `/run` and `/verify` drive the real app; `/run-skill-generator` writes their project skill and overlaps with `create-verification-skill`: keep one of the two per project.

## 9. What changes from the document of 2026-12-07

- Stage 1 gains the entry filter; its exit check is now "the ticket names its proofs, or says why nothing is to be done".
- Stage 5: the reviewer count stays at one by default; the rule on rounds is new.
- "No multi-agent orchestration" rested on one average (-0.3%, preprint); it now has a direct comparison on current models, with its limits stated above.
- Already done since: the `factory` setup and its imports, `skills.py remove`, the base list in `stack-setup`.
- `/run`, `/ship`, `/steward` and `/loop`, marked unverified there, are documented commands.

## 10. Limits and next steps

- Nothing here was run: the filter, the proof table and the two-round cap are untested as a whole. First measurement to make: twenty past tickets, with and without the filter, counting rounds, escaped defects and questions asked, thresholds fixed before the run.
- The proof table is a starting point; each repository will add and remove rows.
- Not used because their source was not opened: figures circulating about other companies' factories, and figures second-hand in articles.
- Planned separately, not in this change: a simple way to set up such a line on one local machine.

## Sources

Studies (https://arxiv.org/abs/ID): 2603.15401, 2603.24755, 2603.26233, 2603.26458, 2604.03551, 2604.04978, 2604.09409, 2605.07769, 2607.05785, 2607.07593, 2607.28545, 2608.09072, 2610.13668, 2610.14766, 2611.00314, 2611.33639, 2611.33893, 2612.01914, 2612.12229, 2612.22284, 2612.25624, 2612.28759, 2612.36092. NBER: https://www.nber.org/papers/w35275

Companies on their own systems:
- Cloudflare, Astro issue triage, 2026-08-04: https://blog.cloudflare.com/astro-issue-triage/
- Kiro, "Keeping a software factory stable at 1,000 PRs a week", 2026-10-26: https://kiro.dev/blog/software-factory-stability/
- Runway, "Building a Software Factory", 2026-11-20: https://runway.com/news/engineering/building-a-software-factory
- Stripe, "Minions", parts 1 and 2, 2026-02-09 and 2026-02-19: https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents and the same address with `-part-2`
- Cursor, "Towards self-driving codebases", 2026-02-05: https://cursor.com/blog/self-driving-codebases
