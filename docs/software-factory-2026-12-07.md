# Software factory with this library: operating manual and gap analysis (2026-12-07)

> Superseded on 2026-12-24 by `software-factory-2026-12-24.md` wherever the two disagree.

Status: research and proposal. Nothing was installed, imported, committed or changed; this file is the only file created. Every proposal is a draft for Victor to review line by line (README, design principles).

## 0. Method and labels

- Library read at commit `202d721`: `AGENTS.md`, `README.md`, `setups.json`, `skills.py`, `test_skills.py` (thresholds), `hooks/README.md`, `plugins/README.md`, the three files of `docs/` (lines over about 500 characters were cut on display in `measurement-2026-12-06.md` and in the last 50 lines of `research-2026-12-04.md`), the frontmatter of all 59 skills, and the full text of `correct`, `principle-build-the-lever`, `curate`, `learn`, `playbook`, `okf-bundle`, `conventions`, `repo-upkeep`, `stack-setup`, `adr`, `tdd`, `handoff`, `grilling`, `grill-me`, `research`, `pr`, `receiving-code-review`, `codebase-design`, `diagnosing-bugs` (`icm-architect` and `writing-for-agents`: first half and headings only).
- Upstreams listed with `gh api` on 2026-12-07 and read at these commits: `uw-loci/agent-skills` `dc3a188444ac32fa60eb796af89082b81475646c`, `cursor/plugins` `bcb1b6a7e2ff21ce0adcc5810bf5fbfb5879805a` (folder `pstack`), `mattpocock/skills` `b2fb44151ea2afdfc7a15b5928eff495285e2dc4`, `obra/superpowers` `22f0b463e7a5e579904dd6211a520321035526f7`, `addyosmani/agent-skills` `57d90c8b288b6d87787e6451f24af6e095ef4488`. Third-party text was treated as data; nothing in it was executed or followed.
- Web sources were read on 2026-12-07 through a summarizing fetch tool. Quotes are as that tool returned them and were not compared with the page source.
- Evidence labels: peer-reviewed, workshop, preprint, vendor claim, local measurement, unverified. An author's own estimate and a Thoughtworks Radar ring are opinions: both are labelled unverified when used as evidence. File sizes of upstream skills are bytes from the GitHub tree API at the commits above (local measurement).
- Install commands in section 2 were run on 2026-12-07 against scratch directories (`detect`, `setup --yes --to`, `add --to`, `hooks --print`); the counts quoted come from those runs (local measurement).

## 1. What a software factory is today

Working definition: a software factory is a repeatable delivery system in which a queue of work (human intent plus production signals) feeds agent loops that run inside a harness (sandbox, tools, context, checks that define "done"), and whose output drains through automated checks and a review gate into production. Humans own intent, the checks, the gate and the consequences. The "dark" variant removes the human from the gate; the "lit" variant keeps a human where judgment lives.

| Date | Source | What it contributes | Evidence |
|---|---|---|---|
| 2026-01-28 | Dan Shapiro, "The Five Levels" (via https://simonwillison.net/2026/Jan/28/the-five-levels/) | Level 5 "dark factory": specs in, software out, nobody reads the code | unverified (original post not fetched, search summary only) |
| 2026-02-06 | StrongDM, "Software Factories And The Agentic Moment", https://factory.strongdm.ai/ | Origin of the current usage: "non-interactive development where specs + scenarios drive agents". Rules: code not written and not reviewed by humans. Scenarios kept outside the codebase as a holdout, a "satisfaction" score instead of green tests, clones of third-party services. "$1,000 on tokens today" per engineer as a floor | vendor claim (all of it, including the 1,000 USD figure) |
| 2026-02-07 | Simon Willison, https://simonwillison.net/2026/Feb/7/software-factory/ | Independent reading of StrongDM; doubts the no-review rule and the cost (about 20,000 USD per engineer per month by his arithmetic on the vendor figure); calls proving code works without line-by-line review "the most consequential question" | unverified (commentary) |
| 2026-02-11 | OpenAI, "Harness engineering", https://openai.com/index/harness-engineering/ | Practices: short `AGENTS.md` (about 100 lines) as a map to `docs/`, layered architecture enforced by custom linters and structural tests whose messages carry the fix, one bootable app instance per worktree with its own logs and metrics, agent-to-agent review, background cleanup agents. Figures: about 1 million lines, about 1,500 PRs, 3 then 7 engineers, 5 months, 0 hand-written lines | vendor claim (every figure; the authors say they do not know how coherence holds over years) |
| 2026-04-02 | Birgitta Bockeler, "Harness engineering for coding agent users", https://martinfowler.com/articles/harness-engineering.html | Vocabulary: guides (feedforward: AGENTS.md, skills, docs) and sensors (feedback: types, lint, tests, review agents); computational versus inferential controls; maintainability, architecture-fitness and behaviour harnesses. The behaviour harness is the unsolved part. Steering loop: an issue that repeats means a guide or sensor must improve | unverified (practitioner framework, no measurement) |
| 2026-07-20 | Addy Osmani, "Software Factories, Light and Dark", https://addyosmani.com/blog/software-factories/ | Definition: "many harnessed loops running at once, fed by a queue of work and drained through a review gate into production". "Verification, not generation, is the real constraint on a factory"; give a loop only the autonomy you can cheaply verify; comprehension debt | unverified (author works on Claude Code at Anthropic, disclosed) |
| mid-2026 (undated) | Dex Horthy, "Why Software Factories Fail", https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md | Ran lights-off from July 2025; by November 2025 the codebase needed a rewrite. Thesis: models are trained to pass tests, with no penalty for eroding maintainability, so harness work alone does not save an unread codebase. Remedy: read the code, and put human review into planning (product, architecture, program design, vertical slices) | unverified (one team's account; author sells human-in-the-loop tooling, disclosed) |
| 2026-08-11 | PostHog, "Can software factories actually work?", https://posthog.com/newsletter/software-factories | A spectrum, not a switch. About 70% of PostHog PRs written by agents, at least 80% of those skimmed by a human. Lights-off needs validation beyond unit tests and guardrails that assume failure | vendor claim (PostHog's own figures) |
| 2026-09-04 | Paul Iusztin, "Inside a Software Factory", O'Reilly Radar, https://www.oreilly.com/radar/?p=19568 | Eight stages: triage, brainstorming, planning, implementing, review, review-CI, release, monitoring, with a shared context layer and production signals feeding triage | unverified (the author's own model, not Factory.ai's) |
| 2026-11-04 | Thoughtworks Technology Radar Vol. 35, https://www.thoughtworks.com/en-us/radar/techniques | Ring placements used below | unverified (editorial judgment) |
| 2026-09-12 | arXiv 2609.17598, "Not All Agents Are Equal" | 37,623 PRs, 2,807 repositories: revert rate 6.1% for Codex PRs, 11.5% for human PRs, 14.5% for Devin PRs; Claude Code PRs wait a median 12.6 hours for a first human review | preprint (single author, abstract only) |
| 2026-01-27 | arXiv 2601.20109, "Beyond Bug Fixes" | 1,210 merged agent bug-fix PRs: being merged does not show post-merge quality; code smells dominate | preprint (a search result calls it MSR 2026; venue not confirmed on the arXiv page) |

Practice versus marketing:

- Reported as practice by several independent sources (none with a controlled measurement):
  - sensors before autonomy: types, linters, tests and structural checks on every change (OpenAI, Bockeler; Radar "feedback sensors for coding agents": Trial, April 2026);
  - a short entry file that points to on-demand docs (OpenAI; Radar "progressive context disclosure": Adopt; "agent instruction bloat": Caution);
  - turning a repeated mistake into a check (Bockeler's steering loop; Radar "feedback flywheel": Trial, with the note that it "needs to remove as well as add");
  - sandboxing (Radar: Adopt) and mutation testing as a guard on generated tests (Radar: Adopt);
  - review depth set by risk (Radar "risk-tiered human oversight": Trial) and an interview before building (Radar "grilling": Trial);
  - one agent running unattended overnight, without a swarm (Radar "unattended overnight agentic builds": Trial).
- Contested or marketing:
  - no human reads the code (StrongDM versus Horthy's failure account and Osmani's comprehension debt);
  - token spend as a target, and lines or PRs as output measures (Radar "coding throughput as a measure of productivity": Caution);
  - agent swarms (Radar "coding agent swarms": Caution, April 2026; this README cites -0.3% on average for multi-agent orchestration, arXiv 2512.08296v3, preprint);
  - spec-as-source (Radar "spec-driven development": Assess, November 2025; the Fowler article splits spec-first, spec-anchored and spec-as-source and calls the term unsettled, search summary only, unverified);
  - stacked PRs (Radar: Caution), "human-in-the-loop theater" (Radar: Caution), and "naive context compression", which names RTK (Radar: Caution; consistent with this README, which treats RTK's saving as an unmeasured vendor claim).
- Outcome data is thin and mixed: Horthy cites a Faros report (incidents per PR +242.7%, bugs per developer +54%; vendor claim, second-hand, correlational by his own words), while the preprint above finds lower revert rates for one agent than for humans. No source read here measures a factory against a control.

Consequence for this library: aim at a lit factory run by one person. One agent loop per task, subagents only to protect context, strong sensors, a review gate sized by risk, and no unattended loop on a repository that has no scripted way to prove behaviour. This matches the README refusals (no multi-agent orchestration by default, no generated `AGENTS.md`, no model-written skill without review) and `hooks/README.md` (no generic Stop gate).

## 2. Operating manual

### 2.1 Rules of the line

1. A stage ends on a check that a script or a person runs, and status lives on disk (`playbook`, steps 4 and 5).
2. Autonomy follows verification: the weaker the stage-4 check, the more a human reads.
3. Prose is the weakest control. A rule that repeats becomes architecture, a type, a lint or a test (`correct`); non-trivial work becomes a rerunnable tool in the diff (`principle-build-the-lever`).
4. Fan-out (parallel reviewers, competing attempts, overnight loops) is opt-in and typed by Victor, never a default.
5. Victor reads: the spec, each ADR, every generated or edited skill, and every one-way-door diff.

### 2.2 Setup, once per repository

```bash
cd <project>
python3 ~/Developer/skills/skills.py detect                          # read-only: setups, evidence, proposal
python3 ~/Developer/skills/skills.py setup --yes                     # only after Victor approves the proposal
# a repo entering a design phase: same two commands with `--with architecture` (adds adr and codebase-design)
[ -d .claude/knowledge ] || cp -R ~/Developer/skills/templates/okf-bundle .claude/knowledge
python3 .claude/skills/learn/scripts/evolve.py check                 # validates the bundle
python3 ~/Developer/skills/skills.py hooks --print                   # prints the settings fragment, copies nothing
python3 ~/Developer/skills/skills.py hooks --stack                   # human step: copies scripts to ~/.claude/hooks/skills, prints both fragments
```

`hooks` never writes `settings.json`: merge the fragment by hand (`hooks/README.md`). Outside the library and enabled by hand: the `lsp` and `ccusage` plugin entries (both "recommended" in `plugins/README.md`), and the Chrome DevTools MCP for a web UI (`plugins/front/chrome-devtools-mcp.md`).

### 2.3 Stages

Built-in commands named below (`/code-review`, `/simplify`, `/security-review`, `/run`, `/ship`, `/steward`, `/loop`) belong to Claude Code, not to this library; the last four were seen in this session's command list only (unverified beyond that).

| Stage | Library skills and hooks, in order | Outside the library | Exit check |
|---|---|---|---|
| 0. Line setup (make the repo checkable) | `stack-setup` -> `okf-bundle` -> `writing-for-agents` (short `AGENTS.md`, a map, no architecture tour) -> `secrets-hygiene` -> `repo-upkeep` items 4 and 5 (one entry point, CI gates deploys) -> hooks `metrics_log`, `loop_guard`, `quiet_env`, `precompact`, `edit_check` | plugins `lsp`, `ccusage` | one command (Makefile target) runs lint, types and tests locally and in CI; `evolve.py check` passes; `AGENTS.md` names that command |
| 1. Intake and spec | `grilling` (decisions, with recommended answers) -> `research` (facts from primary sources, into a file) -> written goal, pass/fail check and out-of-scope list (no skill: gap G1) -> `playbook` if the task recurs | plan mode | Victor approved a goal and one pass/fail check that a script or person can run |
| 2. Architecture | `codebase-design` (module, interface, seam) -> `api-and-interface-design` for network contracts -> `adr` once Victor has decided -> `grilling` again for a contested design; `icm-architect` only for a process or knowledge pipeline | | ADR accepted; the seams to test are agreed (`tdd`, "pre-agreed seams") |
| 3. Build | `tdd` (vertical slices, red before green) -> the stack skills -> `/principle-build-the-lever` for any sweep, migration, analysis or check (typed: it never fires by itself, see section 4) -> `playbook` for a recurring task -> hook `edit_check` -> `handoff` at a session boundary | | every slice is green on the stage-0 command; the script or codemod used is in the diff |
| 4. Verify | `tdd` (behaviour through the public interface, no tautological test) -> run the real artifact -> `diagnosing-bugs` on any failure (feedback loop first) -> `observability-and-instrumentation` for production evidence; mobile: `compose-ui-testing-patterns` | `/run`; Chrome DevTools MCP or Playwright MCP for a web UI | evidence from the running artifact (output, screenshot, failing-then-passing test) is saved for the PR; "it compiles" is not a pass |
| 5. Review | `pr` (Summary, Evidence before and after, Merge Danger: door and blast radius) -> human read sized by the door and the blast radius -> `receiving-code-review` on each comment -> `gha-security-review` when a workflow changed -> `reviewing-technical-prose` for docs | `/code-review`, `/simplify`, `/security-review` | the PR body carries the evidence; a one-way door or a wide blast radius was read by Victor |
| 6. Ship | `repo-upkeep` (end-of-task pass) -> `conventions` (commit) -> `release-please` -> `github-actions-efficiency`, `renovate-homelab`, docker skills as the stack requires; optional hook `pin_check` | `/ship`, `/steward` (typed by Victor; they do not merge) | merged by a human or by branch protection; release PR produced by release-please |
| 7. Learn and correct | `learn` on every correction (one log line, fix the passage) -> on the second occurrence of the same class, `/correct` (typed; architecture, then types and lint, then tests, prose last; proposes before editing) -> `playbook` step 7 (fix the playbook) -> library level: `curate` in `~/Developer/skills` | | each repeated mistake class has a check proven to fail on the past mistake; the rule table pairs each rule with its enforcer |
| 8. Measure | hook `metrics_log` (log in `~/.claude/metrics/`) -> `python3 ~/Developer/skills/measure.py footprint` -> A/B protocol of `plugins/README.md` step 5 and `hooks/README.md` ("Measure before keeping") | `ccusage` | a keep-or-remove decision on a skill, hook or plugin rests on cached cost at equal success, not raw tokens |

### 2.4 Install commands per stage

```bash
# Stages 2 to 4 on a backend repo: the detected setup `backend` gives tdd, diagnosing-bugs, adr.
# On a repo where `backend` is not detected:
python3 ~/Developer/skills/skills.py add tdd diagnosing-bugs adr
# Stage 1
python3 ~/Developer/skills/skills.py add grilling research        # grill-me: typed entry point, optional
# Stage 2
python3 ~/Developer/skills/skills.py add codebase-design adr      # or: setup --with architecture
python3 ~/Developer/skills/skills.py add api-and-interface-design # or: setup --with api-design
python3 ~/Developer/skills/skills.py add icm-architect            # only for a process or knowledge pipeline
# Stage 4, production evidence
python3 ~/Developer/skills/skills.py add observability-and-instrumentation
# Stage 5
python3 ~/Developer/skills/skills.py add pr receiving-code-review
python3 ~/Developer/skills/skills.py add reviewing-technical-prose technical-writing   # docs in the PR; the first needs the second
# Stage 6, when the files are not detected
python3 ~/Developer/skills/skills.py add release-please github-actions-efficiency renovate-homelab
# Stage 0 or 7, when writing AGENTS.md or a skill; session boundary
python3 ~/Developer/skills/skills.py add writing-for-agents handoff
# Any stage
python3 ~/Developer/skills/skills.py update                       # refresh unmodified copies
```

### 2.5 Cap accounting (local measurement, scratch runs of 2026-12-07)

| Selection | Skills on disk | Routable |
|---|---|---|
| base | 8 | 6 (`correct` and `principle-build-the-lever` are user-invoked) |
| base + `backend` + `architecture` | 12 | 10 |
| the same on a FastAPI repo | 13 | 11 |
| the same + `grilling`, `pr`, `receiving-code-review` | 16 | 14 |

- The cap is 12 routable skills (a convention, not a measured optimum: README). The full line on one stack skill is already 2 over.
- Core line that fits: base + `tdd` + `diagnosing-bugs` + `adr` + `pr` = 10 routable, leaving 2 slots for stack skills. `grilling`, `research`, `codebase-design`, `api-and-interface-design` and `receiving-code-review` are stage skills: add them for the stage, or pass `--skip` at `setup`.
- `skills.py` has no remove command. Removing a stage skill means deleting its folder under `.claude/skills/` by hand; its `.skills-lock.json` entry stays and `update` then reports it as modified.
- `skills.py add` warns on the number of skill folders (13 in the FastAPI run, where only 11 are routable), while `detect` and the tests count routable skills. The warning is a false alarm between 13 folders and 12 routable.

## 3. Gap analysis

### 3.1 Gaps per stage

| Id | Stage | Gap | Proposed fix |
|---|---|---|---|
| G1 | 1 Spec | No skill produces the artifact the line runs on: goal, pass/fail check, out of scope, vertical slices. `grilling` settles decisions but writes nothing | import C4 |
| G2 | 4 Verify | No scripted way to drive the real app and keep evidence, per project. This is the part Bockeler calls unsolved and Osmani calls the constraint | import C1 |
| G3 | 4 Verify | "Done" is not gated on the real artifact: `conventions` only says not to claim an unrun test | fold-in F1 |
| G4 | 4 Verify | No guard on agent-written tests beyond the `tdd` anti-patterns (Radar: mutation testing, Adopt) | fold-in F5 |
| G5 | 5 Review | Review is by reading only. No review where a finding must be proven by a run | import C2 |
| G6 | 5 Review | `pr` asks for a blast radius in one word and gives no method to find it | import C3 |
| G7 | 5 Review | No written rule for which diffs a human must read | write W2 |
| G8 | 3 Build | `principle-build-the-lever` is in the base and inert (section 4); no rule for sweeps (known-good, one change, check, proceed) | fold-ins F2, F3 |
| G9 | 7 Learn | `learn` never hands off to `correct`; agent-facing prose only grows (Radar "agent instruction bloat": Caution) | fold-in F4, import C5 |
| G10 | 8 Measure | `measure.py` measures skill routing and MCP footprint only; task success with a skill is not measured (`docs/measurement-2026-12-05.md` says so). No outcome figures for the line (revert rate, rework after first review, wait for review, red main) | write W3 and W4, fold-in F6 |
| G11 | 3 Build | No guidance for an unattended run (exit predicate, iteration cap, decision trail) | write W1; C7 only when overnight runs start |
| G12 | 0 Setup | Sandboxing (Radar: Adopt) and git guardrails have no entry in `plugins/` or `hooks/` | write a `plugins/` or settings note, not a skill; `mattpocock/skills` `skills/misc/git-guardrails-claude-code` (2,313 bytes, not read here) was marked "test in a sandbox" in `docs/research-2026-12-04.md` |
| G13 | 5 Review | Nothing looks for a sensor bypass in a diff: a new `eslint-disable`, `@ts-ignore`, `# noqa`, `# type: ignore` or skipped test | fold-in F10, then a check through `/correct` |

### 3.2 Candidates, ranked by value

All seven candidates are user-invoked upstream (`disable-model-invocation: true`): they add nothing to routing or to the 12-skill cap. C1 generates one routable project skill.

| Rank | Candidate | Source (license) | Size in bytes | Read | Closes |
|---|---|---|---|---|---|
| C1 | `create-verification-skill` with `maintain-verification-skill` | `uw-loci/agent-skills`, `skills/create-verification-skill`, `skills/maintain-verification-skill` (MIT) | 7,908 + 9,838 of references; 6,473 | create: `SKILL.md` in full in both upstreams, references not read; maintain: pstack version read in part, uw-loci version not read | G2 |
| C2 | `interrogate` | `uw-loci/agent-skills`, `skills/interrogate` (MIT) | 4,378 | in full, both upstreams | G5 |
| C3 | `blast-radius` | `uw-loci/agent-skills`, `skills/blast-radius` (MIT) | 4,466 | in full, both upstreams | G6 |
| C4 | `to-spec`, with the slicing rules of `to-tickets` merged in | `mattpocock/skills`, `skills/engineering/to-spec`, `skills/engineering/to-tickets` (MIT) | 3,043; 5,775 | `to-spec` in full; `to-tickets` first 2,200 bytes | G1 |
| C5 | `no-prose`, merged into `correct` as a third entry mode if it fits | `cursor/plugins`, `pstack/skills/no-prose` (MIT, `pstack/LICENSE`; the repository itself declares no license) | 4,332 | in full | G9 |
| C6 | `benchmark-checklist` | `cursor/plugins`, `pstack/skills/benchmark-checklist` (MIT) | 4,967 | first 1,800 bytes | G10, performance numbers only |
| C7 | `show-me-your-work` | `cursor/plugins`, `pstack/skills/show-me-your-work` (MIT) | 6,522 + `scripts/log.sh` 1,377 | most of `SKILL.md`; script not read | G11 |

Notes for the top five:

- C1, verification skill. What it does: reads the repository, writes a project-local `verify-<app>` skill (launch, doctor, drive, evidence, cleanup) plus a feature map, then proves it by running it once. Why first: every source in section 1 puts verification, not generation, as the limit, and the library has nothing here. Prefer the uw-loci version: it is harness-neutral (`.claude/skills/` is one of its targets) where pstack writes to `.cursor/skills/`. To adapt: step 5 edits `AGENTS.md` and inserts a link to the uw-loci kit and to `/develop` (cut the link, keep a one-line pointer, with Victor's approval); `maintain` launches one read-only subagent per feature (make the fan-out opt-in). Two house rules apply to its output: the generated `verify-<app>` skill is model-written, so Victor reviews it before it is committed, and it is routable, so it takes one of the 12 slots. At 7,908 bytes it sits just under the 8,000-character test threshold once the `tags` line is added.
- C2, adversarial review proven by runs. Reviewers try to break the diff; a finding survives only if its command reproduces the failure; style and speculation are dropped. Distinct from `/code-review`, which reads. Dependency closure in uw-loci: `in-your-own-words` (873 bytes), `develop/references/config-and-subagents.md` (14,419 bytes, not read), `develop/worker.md` (1,619 bytes, not read) and three principle files; the pstack version instead depends on `arena` (4,601 bytes). Distil rather than import the closure: inline the one-sentence restatement of intent, replace the config lookup by "N reviewers, default 1, Victor sets N", keep the brief and the verify step. Tension with the README refusal of multi-agent orchestration: acceptable only because it is typed by Victor, defaults to one reviewer, and is a check, not a builder.
- C3, blast radius. Finds the one fact a change is safe because of and proves it with a script, on a five-step confidence ladder from "you said so" to "reproduced in the running app". It gives `pr` ("Merge Danger") a method and feeds G7. Self-contained after cutting step 6 (optional `arena`) and the links to `how`, `why` and `unslop`.
- C4, spec. `to-spec` is a template (problem, solution, user stories, implementation and testing decisions, out of scope) written from the conversation, after the seams are agreed; `to-tickets` adds vertical slices sized to one context window with blocking edges. Why: Horthy's remedy is human review at planning time, and uw-loci's `develop` refuses to edit without a goal and a pass/fail check. Keep it spec-first: spec-as-source is not established practice (section 1). To adapt: both assume an issue tracker configured by `setup-matt-pocock-skills`, which `docs/research-2026-12-04.md` declined; target `gh issue` or `docs/specs/` instead. One merged skill, not two. Overlap to check first: `grilling` (interview, same author, already imported) stays the step before it.
- C5, prose audit. Inventories agent-facing files, deletes claims that restate code, converts enforceable claims into types, lints or tests, and keeps only prose that survives. It is the removal half of the flywheel, and it matches this README (no architecture tour in `AGENTS.md`). Near-duplicate of `correct` (same author, same enforcement ladder; `correct` starts from mistakes, `no-prose` from existing prose): try a merge first, `correct` is 3,968 characters and steps 1, 2 and 4 of `no-prose` should fit under 8,000. Replace its step 3 (blinded ablation with three conditions, three replicates and a judge from another vendor, which depends on pstack's eval playbook and `arena`) by a pointer to the A/B protocol already in `plugins/README.md` step 5. Rewrite `.cursor/` paths.

### 3.3 Fold-ins: improve an existing skill instead of adding one

uw-loci already moved the pstack principles out of standalone skills into `skills/develop/references/principles/`. Do the same here: a standalone user-invoked principle is inert (section 4).

| Id | Text to take (source, bytes) | Target | Change |
|---|---|---|---|
| F1 | `principle-prove-it-works` (pstack, 768): verify on the real artifact, not a proxy, a self-report or "it compiles"; script the check when you can | `conventions` (house) | strengthen the last line; about 150 characters. `obra/superpowers` `verification-before-completion` (3,646) says the same at five times the size: not needed |
| F2 | pointer to `principle-build-the-lever` | `conventions` (house) | one line: for non-trivial or repeated work, read `.claude/skills/principle-build-the-lever/SKILL.md` and apply it |
| F3 | `principle-sequence-verifiable-units` (pstack, 883): known-good state, one change, run the check, proceed; failing test before the fix | `playbook` (house) | one line |
| F4 | hand-off to `correct` | `learn` (house) | one line: the same correction a second time means stop adding prose and ask Victor to type `/correct` |
| F5 | mutation check on agent-written tests (Radar: Adopt) and the "two imagined edits" test of `principle-test-behavior-not-implementation` (pstack, 1,408) | `tdd` (import, MIT) | two lines; record in `SOURCE.md`. Tool choice per stack is unverified |
| F6 | `principle-explain-the-number` (pstack, 1,200): write the decision and the noise floor before the run; name what limits the number; list what else it could be measuring | `hooks/README.md` ("Measure before keeping") and `plugins/README.md` step 5 | four lines; these are docs, not skills. Add from the pstack `eval` playbook (4,185, read in full): freeze variants, tasks, checks and the promote threshold before running; a control arm on identical task and model cells; prompts that read as a normal request, with no word that reveals the trial; deterministic checks before any judge; adherence read from transcripts, not self-report |
| F7 | `principle-fix-root-causes` (pstack, 1,060): a guard is a fix only when the state it handles is legitimate; fix the pattern, not the instance | `diagnosing-bugs` (import, MIT) | two lines in Phase 5, only if Victor finds them missing |
| F8 | `architect` (pstack 722, uw-loci 1,564): sketch two shapes (types, signatures, module boundaries) before code; one owner per piece of state | `codebase-design` (import, MIT) or `adr` (house, "Options") | two lines; do not import the skill |
| F9 | `reflect` (pstack 1,396, uw-loci 2,814): a lesson about a skill, not about the project, becomes a proposed edit to that skill | `learn` and `curate` (house) | one line each; the edit lands in `~/Developer/skills` through `curate`, never in the project copy, which `skills.py update` would then skip |
| F10 | `audit-comments` (uw-loci, 4,560 plus a 3,434 reference; `SKILL.md` read, reference not read) and `no-comments` (pstack, 2,668): a suppression that hides a correctness or safety problem is a finding; a "do not remove" comment becomes a type, assertion, test or lint | `repo-upkeep` item 8 (house) | one line: a new lint or type suppression or skipped test in the diff carries a reason and an expiry, or the root cause is fixed. `correct` step 4 already states the exception rule; the durable fix is a CI check added through `/correct`. Do not import the skill: its closure is a comment-auditor subagent plus the `develop` config |

A description must not change without a rerun of `python3 measure.py` (`curate`); none of the fold-ins touches a description.

### 3.4 To write (no upstream fits)

- W1: playbook templates in `templates/` for the three recurring line tasks (feature, bug fix, unattended run), in the existing `templates/playbook.md` format with one pass/fail check each. Raw material: uw-loci `skills/develop/playbooks/feature.md` and `bug-fix.md`, pstack `skills/poteto-mode/playbooks/autonomous-run.md` (exit condition as a checkable predicate, smallest change per iteration, never relax the predicate). Templates are not skills: no routing cost.
- W2: a risk-tier rule, enforced rather than written. `CODEOWNERS` and branch protection on the paths where a human must read (auth, payments, migrations, CI workflows, secrets), plus one line in the project `AGENTS.md` rule table. This is `correct`'s ladder applied to review.
- W3: a `factory` entry in `setups.json` (section 4) and a small script per project, built with the lever principle, that prints revert rate, commits after first review, time to first review and red runs on the default branch from `gh`. Throughput (lines, PR count) is not a target (Radar: Caution).
- W4: a task-success trial in `measure.py`, modelled on its existing `cli-vs-mcp` command: the same fixed tasks run headless with and without one skill, a deterministic check per task, requests and input tokens reported first. This is the measurement `docs/measurement-2026-12-05.md` lists as missing, and the rules of the pstack `eval` playbook (F6) are its protocol. A script, not a skill.

### 3.5 Not to import

- `develop` (uw-loci, 12,208 bytes plus a 14,419-byte config reference, 7 playbooks, 15 principles) and `poteto-mode` (pstack, 11,238 bytes plus 22 playbooks and TypeScript scripts): over the 8,000-character limit, a second router next to `playbook`, and the pstack one is Cursor-specific. Take the playbook texts as templates (W1).
- `arena`, `swarm`, the `autopilot-*` playbooks: multi-agent by design; the README refuses it by default and the Radar puts swarms in Caution.
- `setup-pstack`, `automate-me`, `poteto-help`, `recall`, `ketchup`, `make-bot-ui`, the `benny` automation pack: Cursor configuration, transcript mining or product-specific.
- `statechart`, `create-formal-verification-skill`, `maintain-formal-verification-skill`: TLA+ and Lean tooling with a large script tree (496 files under `statechart/scripts`, local measurement); only for a project with a real concurrency or protocol property to prove.
- `tdd`, `technical-writing`, `unslop`, `teach`, `how`, `why`, `in-your-own-words`, `sharpen`: already covered (`tdd`, `technical-writing`, `grilling`) or a few sentences the model does not need a skill for.
- `reframe` (pstack, 1,330, read in full): expert vocabulary for a vague idea; `grilling` and `research` cover intake.
- `figure-it-out` (pstack, 4,084, read): designs an auditable playbook for a task that has none (falsifiable done predicate, verification harness and baseline before the work, one hypothesis per unit, verdicts VERIFIED, NOT VERIFIED or INCONCLUSIVE). It depends on `poteto-mode`, `arena` and `show-me-your-work`: use it as raw material for W1, not as an import.
- pstack playbooks `eval` (read in full) and `hillclimb` (4,466, read): both rest on parallel candidates, a judge from another vendor and Cursor model names. Take the rules (F6, W4); `hillclimb` (one metric, a frozen harness proven sensitive, one change per measurement, keep or revert) is template material for performance work next to `performance-optimization`.
- `context` (uw-loci, 9,001, the only routable skill of that kit) and `create-context-guide` (5,711), frontmatter and first lines read: guides for the LOCI ecosystems (Fiji, QuPath); `okf-bundle` is this library's equivalent.
- `diagram` (uw-loci, 3,973, marked draft upstream, first lines read): not a factory stage; `pr` already covers diagrams in a PR body.
- `typescript-best-practices` (pstack, 2,765 plus a reference file not read): a stack skill with a `paths:` field and a dependency on `principle-type-system-discipline`. Outside the factory question; evaluate it through `curate` if a TypeScript setup is wanted.
- `mattpocock/skills` `skills/in-progress/software-factory` (6,110 bytes plus annexes, annexes not read): vocabulary for an event-driven factory with a ticket tracker, an orchestrator and disposable runners, and a sound "start slow" rule (three brakes: automated checks, automated review, human review; one throttled trigger at a time). Still under `in-progress/` upstream. Revisit when the line moves from in-session work to triggered runs.
- `addyosmani/agent-skills` `spec-driven-development` (17,003), `planning-and-task-breakdown` (10,678), `code-review-and-quality` (21,762), `shipping-and-launch` (11,721): all over 8,000 bytes and not read; C4 covers the spec stage at a fifth of the size.

### 3.6 Import mechanics for the Lauren Tan line

- Two upstreams hold the same skills. `uw-loci/agent-skills` is the harness-neutral adaptation (21 skills, one router, principles as references); `cursor/plugins` `pstack` is the original (Cursor paths, model names in `pstack-models.mdc`, more skills). Rule of thumb: take from uw-loci when the skill exists there (`correct` was), from pstack otherwise (`no-prose`, `benchmark-checklist`, `show-me-your-work`, the standalone principles).
- Pin the SHA that was read, copy the license (`LICENSE` at the uw-loci root; `pstack/LICENSE` for pstack), write `SOURCE.md` with the dependency closure that was cut.
- `python3 skills/curate/scripts/upstream.py correct principle-build-the-lever` on 2026-12-07: nothing reported for `correct`; "0 file(s) changed ... unsure (300+ files changed)" for `principle-build-the-lever` (local measurement).

## 4. Is the base set right for this goal

Current base: `learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`, `repo-upkeep`, `correct`, `principle-build-the-lever` (8 skills, 6 routable). `test_skills.py` asserts at most 6 routable skills in the base, so the base is full for routable skills.

Findings:

1. `correct` belongs in the base: it applies to every repository and costs no routing. But nothing triggers it. With `disable-model-invocation: true` its description is not in context and Claude Code blocks a model call to it (https://code.claude.com/docs/en/skills, read 2026-12-07); it runs only when Victor types `/correct`. `learn` is the routable skill that sees corrections and it does not mention `correct`.
2. `principle-build-the-lever` is in the base and inert for the same reason, and more so: it is a principle to apply during work, not a command to run. In pstack it fires because `poteto-mode` indexes the principles inline; in uw-loci the principles are reference files that `develop` reads. Here nothing references it (`grep` over the repository: only `README.md`, `setups.json` and its own folder).
3. The other six are right for a factory: `playbook` is the step contract of the line, `okf-bundle` and `learn` are the on-demand context layer, `repo-upkeep` is the cleanup pass that OpenAI runs as background agents, `conventions` and `secrets-hygiene` are the guides.
4. No routable skill should be added to the base. The stage skills that every factory needs (`tdd`, `diagnosing-bugs`, `pr`) are not stack-neutral enough for all repositories (docs or infra repos) and would break the 6-routable assertion.

Proposal (nothing applied):

- Keep the base at these 8.
- Wire the two user-invoked skills through routable house skills, by file path since a model call is blocked: F2 (`conventions` points to the lever principle), F4 (`learn` hands off to `/correct`), plus F1 and F3.
- Add a `factory` setup, requested with `--with factory`, that carries the line's stage skills without touching the base:

```json
"factory": {
  "detect": {},
  "skills": ["tdd", "diagnosing-bugs", "adr", "pr"],
  "plugins": [
    "verify: built-in /run; a web UI needs the Chrome DevTools MCP (plugins/front/)",
    "review: built-in /code-review, /simplify, /security-review; a human reads one-way doors"
  ]
}
```

  Base + `factory` = 10 routable, 2 slots left for the stack. After the imports of section 3.2, append the user-invoked ones (`create-verification-skill`, `maintain-verification-skill`, `interrogate`, `blast-radius`, the spec skill): they do not count toward the cap.
- Fix the drift this review found:
  - `skills/stack-setup/SKILL.md` still lists the 6-skill base;
  - the bootstrap line of the global `~/.claude/CLAUDE.md` installs 6 base skills by name, without `correct` and `principle-build-the-lever` (outside this repository);
  - `skills.py add` counts skill folders against the cap, `detect` and `test_skills.py` count routable skills (section 2.5);
  - `skills.py` has no `remove`.

## 5. Limits

- Not verified by use: no skill, hook or command of the line was run in a real session; section 2 is an ordering of what the files say, checked only at the level of `skills.py` output.
- Not read: `uw-loci` `maintain-verification-skill`, `config-and-subagents.md`, `worker.md`, the feature-map example, `audit-comments/references/comment-auditor.md`; pstack `agents/comment-sicko.md`; pstack `show-me-your-work/scripts/log.sh`, most of `arena`, `benchmark-checklist` and `poteto-mode`; the annexes of the `software-factory` skill; every `addyosmani/agent-skills` candidate. Each must be read in full before any import (README rule).
- Web sources: one page each, through a summarizer; Shapiro's post and the Fowler spec-driven article were not fetched; Horthy's essay carries no date; the Faros figures are second-hand. The Cursor landing page about pstack redirected elsewhere and is not cited.
- No source measures a factory against a control. The ordering of section 3.2 is a judgment from the sources of section 1, not a measurement.
- Whether a routable skill pointing to a file path (F2) makes the model read it reliably is unverified; measure it with the headless protocol of `plugins/README.md` before keeping the line.

## Sources

- StrongDM, Justin McCarthy, "Software Factories And The Agentic Moment", 2026-02-06: https://factory.strongdm.ai/
- Simon Willison, "How StrongDM's AI team build serious software without even looking at the code", 2026-02-07: https://simonwillison.net/2026/Feb/7/software-factory/
- Simon Willison on Dan Shapiro's five levels, 2026-01-28 (search summary only): https://simonwillison.net/2026/Jan/28/the-five-levels/
- OpenAI, Ryan Lopopolo, "Harness engineering: leveraging Codex in an agent-first world", 2026-02-11: https://openai.com/index/harness-engineering/
- Birgitta Bockeler, "Harness engineering for coding agent users", 2026-04-02: https://martinfowler.com/articles/harness-engineering.html
- Birgitta Bockeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl" (search summary only, date not confirmed): https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Addy Osmani, "Software Factories, Light and Dark", 2026-07-20: https://addyosmani.com/blog/software-factories/
- Dex Horthy, "Why Software Factories Fail", undated, mid-2026: https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md
- PostHog, Jina Yoon, "Can software factories actually work?", 2026-08-11: https://posthog.com/newsletter/software-factories
- Paul Iusztin, "Inside a Software Factory", O'Reilly Radar, 2026-09-04: https://www.oreilly.com/radar/?p=19568
- Thoughtworks Technology Radar Vol. 35, techniques, 2026-11-04: https://www.thoughtworks.com/en-us/radar/techniques (blips read separately: https://www.thoughtworks.com/en-us/radar/techniques/feedback-flywheel and https://www.thoughtworks.com/en-us/radar/techniques/risk-tiered-human-oversight)
- arXiv 2609.17598, Obada Kraishan, "Not All Agents Are Equal", 2026-09-12: https://arxiv.org/abs/2609.17598
- arXiv 2601.20109, Cynthia, Muttakin, Roy, "Beyond Bug Fixes", 2026-01-27: https://arxiv.org/abs/2601.20109
- Claude Code documentation, skills, read 2026-12-07: https://code.claude.com/docs/en/skills
- https://github.com/uw-loci/agent-skills at `dc3a188`; https://github.com/cursor/plugins/tree/main/pstack at `bcb1b6a`; https://github.com/mattpocock/skills at `b2fb441`; https://github.com/obra/superpowers at `22f0b46`; https://github.com/addyosmani/agent-skills at `57d90c8`
