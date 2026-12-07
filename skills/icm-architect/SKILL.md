---
name: icm-architect
description: Design a process, idea or body of knowledge into an ICM (Interpretable Context Methodology) workspace, where folder structure is the agent architecture, or restructure an existing folder, repo or vault into one. Use for "make this an ICM", "ICM this", "build me a workspace", "structure this for agents", "map this repo", "audit this folder", "what would a change hit", a second brain, team brain or context map, or turning transcripts and research into material for lectures, scripts or docs.
license: MIT
tags: architecture, knowledge, process
---

# ICM architect

Folder structure does the orchestration: one agent reading the right files at the right moment replaces a multi-agent framework. Numbered folders carry sequence, hierarchy scopes context, plain markdown holds state anyone can open. Method: Interpretable Context Methodology (Van Clief & McDermott, arXiv:2603.16021, MIT), for any agent that reads files.

## The invariants

Defaults: break one on purpose only, and write why in the nearest `CONTEXT.md` or `AGENTS.md`.

1. **One folder, one job** (Unix, Parnas), stating its purpose in a file inside it. The structure is the documentation.
2. **Small, stable entry file**: root `AGENTS.md` answers "where am I, where does everything live, where do I go for task X", under ~60 lines, routes and holds no content. A tool expecting another file name gets a one-line pointer, never a copy ([core.md](references/core.md), Naming).
3. **Numbering encodes order** (`01_`, `02_`).
4. **Every working folder has a contract**, a `CONTEXT.md`: inputs, process, outputs, check ([template](assets/templates/stage-CONTEXT.md)).
5. **Factory vs product** (continuous delivery): stable reference (rules, voice, schemas, templates) apart from run artifacts (outputs, drafts). References constrain, inputs are worked on.
6. **Every step ends at a check** (Horvitz, Shneiderman): each output is a plain file a person can edit, and nothing moves on until it passes the check named under `## Check` (a person, a script, a small model). A non-human check writes `check.md` beside the output, first line `pass` or `fail: <why>`; a fail stops the run there, before the error is amplified downstream.
7. **Load only what the step needs**: its contract, references and inputs, under about 8,000 tokens. Prevent, don't compress.
8. **Plain text, linkable, queryable** (Kernighan, Pike): markdown and YAML frontmatter; one home per fact, a link beats a copy; relative links and input paths that resolve (wikilinks only in a declared Obsidian vault); the first heading names the file and its job, so `grep -rm1 '^# ' .` lists any tree.
9. **Status lives on disk**: what exists, or one status line in the file it describes. Generated indexes (`_index.md`, file maps) are rebuilt by script, never hand-edited.
10. **Instantiate by copying** a template from `_templates/`; scripts live in `_tools/`.

## Primitives and forms

Three primitives: **sequence** (numbered folders, each step's `output/` the next one's input), **shelf** (same-shaped files from one template), **catalog** (a small file that points down and stores nothing: `AGENTS.md`, a `CONTEXT.md`, a generated index). Forms are recipes over them, nested freely, each level with its own small catalog (an Umbrella: one catalog over several pipelines and their shared shelf). No form fits: build from the primitives and name the recipe in the entry file.

| Form | Built from | Reach for it when |
|---|---|---|
| **Pipeline** | a sequence | the same steps run again, a deliverable each run |
| **Record library** | a shelf of records, one status line each | the unit accumulates (person, client, session) |
| **Knowledge bundle** | shelves of linked notes, often filled from sources | the product is the knowledge itself |
| **Context map** | shelves of teams, processes, data linked by `consumes:`/`produces:` | the subject is an organization |
| **System map** | nouns, verbs and an impact index, filled by a gated sequence | a tree later agents will edit |

Details, moves and failure modes: [forms.md](references/forms.md). System map and Knowledge bundle from sources bring their own pipeline ([system-map.md](references/system-map.md), [bundle-from-sources.md](references/bundle-from-sources.md)).

## Build mode (from a described process, idea or problem)

1. **Extract the structure from dialogue**, theirs not yours. Ask a few at a time: the repeating unit? one run end to end, and where do you stop to check? what is stable vs new each run? what artifact leaves? who needs to find what? Pauses become stages, "I always check X" a check, "it must follow Z" factory material.
2. **Pick the form** (table above, [forms.md](references/forms.md)).
3. **Scaffold the smallest structure that carries the work**: copy starters from [assets/templates/](assets/templates/) and needed scripts from [scripts/](scripts/) into `_tools/`. No folders for stages that do not exist yet, no "misc", no speculative depth: three real stages beat seven imagined. If one saved prompt does the job, say so and build nothing.
4. **Write the contracts**: root `AGENTS.md` from `assets/templates/entry.md` (identity and routing), a one-line pointer for each agent the owner uses that reads another name, the one you run in included; root `CONTEXT.md` (pipeline or schema); one `CONTEXT.md` per working folder; `setup/questionnaire.md` if the factory is configured per user. Inputs are exact backticked paths, split into working (this run) and reference (every run).
5. **Walk test** (below).

## Restructure mode (an existing folder, repo or vault)

Read [references/restructure.md](references/restructure.md) before touching anything: inventory, hidden form, file roles, referrer search, proposal, copy-verify-remove migration with case-collision checks, walk test. Never move or delete before the owner approves the migration map.

## The walk test

Walk it cold, as an agent with no memory:
- From the root, *where am I* and *where do I go for the current task* within the entry file plus at most two reads?
- Does any working folder's contract lack exact input paths, the job, the output or the check?
- Can status be read purely from disk, `check.md` verdicts included?
- Does any routing file carry content (move it to a shelf, leave a pointer), or any fact live in two places (one home, link the other)?
- Does `python -I _tools/links.py` pass (without Python, does every link followed resolve)? After a restructure it proves in-tree links and inputs; outside consumers are the owner's list from the referrer search.
- Does one contract plus inputs stay under about 8,000 tokens? Is every broken invariant explained where it breaks?

Then the form's own checks. Fix failures by moving or splitting files, not by explaining more.

## Guardrails

- **Don't over-structure**: chat, then a saved prompt or skill, then folders and one agent; climb only when the rung below truly repeats. A workspace for something done twice is scaffolding.
- **Let it harden**: a step that is code names its command, run from the root (`` Run `python _tools/count_rows.py stages/03_tally/output/rows.csv` ``). A stage may keep `examples/` (one real input, one good output) listed under Inputs. Fold a stage nobody edits, script a check that never fails, split a contract that keeps growing.
- **Know where ICM loses**: real-time multi-agent collaboration, high-concurrency serving and automated mid-pipeline branching need framework code.

Resources: [core.md](references/core.md) (context hierarchy, contract format, naming, library rules: read when writing contracts or settling a structural call); starters in [assets/templates/](assets/templates/) (`entry.md`, `CONTEXT.md`, `stage-CONTEXT.md`, `questionnaire.md`, plus per-form templates named in each form's reference); standard-library scripts in [scripts/](scripts/): `links.py` (links resolve, `--graph`), `viz.py`, `index.py` (`_index.md`), `quotes.py` (quotes vs sources).
