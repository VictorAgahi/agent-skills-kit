# agent-skills-kit

A skills library for coding agents (`SKILL.md` format, Claude Code and compatible harnesses), with a per-stack selector, measurement hooks and a catalogue of evaluated plugins. Every choice is argued and every figure carries its level of evidence.

[![CI](https://github.com/VictorAgahi/agent-skills-kit/actions/workflows/test.yml/badge.svg)](https://github.com/VictorAgahi/agent-skills-kit/actions) License: MIT for the code written here, original license for each import.

## Why this repository

Installing many skills costs context, adds third-party text to every session and, according to one preprint on GPT-4o models (arXiv 2601.04748), degrades the choice of the right skill beyond 20 to 30. Claude Code also drops skill descriptions once their listing exceeds a budget, 1 % of the context window by default (https://code.claude.com/docs/en/skills, read 2026-12-24). This repository takes the opposite approach:

- **A catalogue, not a bundle.** The library holds more than 50 skills, but a project only receives the base set and what its stack justifies (12 at most, by convention).
- **Pinned and read imports.** Every third-party skill is copied at a specific commit (40-character SHA), read in full, with its source, license and modifications in `SOURCE.md`.
- **Measurement over claims.** Gains are measured (`measure.py`, hook log); those that are not are labelled as such.
- **Nothing implicit.** No command installs a hook or a plugin as a side effect.

## Quick start

`~/Developer/skills` is the path expected by the `stack-setup` skill and by `AGENTS.md`.

```bash
git clone https://github.com/VictorAgahi/agent-skills-kit.git ~/Developer/skills
cd my-project
python3 ~/Developer/skills/skills.py detect        # read-only: stacks found, evidence, proposed skills
python3 ~/Developer/skills/skills.py setup         # install the proposal after confirmation
```

No dependencies: standard Python 3. Skills are copied into `<project>/.claude/skills/` and tracked in `.skills-lock.json`.

## Contents

| Path | Role |
|---|---|
| `skills/` | 11 skills written here and 56 pinned imports |
| `skills.py` | selector: `list`, `add`, `update`, `detect`, `setup`, `hooks` |
| `setups.json` | per-stack detection (files, npm dependencies, manifests) and associated skills |
| `hooks/` | context and token measurement scripts, never installed automatically |
| `plugins/` | catalogue of Claude Code plugins evaluated against written criteria, and the evaluation procedure |
| `mods/` | changes to Claude Code's own interface: the rules for keeping one, and one small mod |
| `templates/` | templates (OKF knowledge bundle, playbook) |
| `docs/` | research and measurements |
| `AGENTS.md` | short instructions for an agent |
| `test_skills.py`, `measure.py` | checks (CI) and reproducible measurements |

## Selector

```bash
python3 ~/Developer/skills/skills.py list                        # the catalogue
python3 ~/Developer/skills/skills.py detect --with architecture  # add a setup that has no detection
python3 ~/Developer/skills/skills.py setup --skip infra-docker --only base frontend
python3 ~/Developer/skills/skills.py add adr grilling            # a skill outside the proposal, by name
python3 ~/Developer/skills/skills.py add adr --link              # symlink instead of a copy
python3 ~/Developer/skills/skills.py update                      # refresh unmodified copies
python3 ~/Developer/skills/skills.py remove adr                  # delete an installed skill (a local change is kept without --force)
```

- Base set (`base`): `learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`, `repo-upkeep`, `correct`, `principle-build-the-lever`.
- Detected setups: `frontend`, `backend`, `postgres`, `infra-docker`, `terraform`, `github-actions`, `cloudflare`, `security`, `angular`, `vue`, `svelte`, `nextjs`, `fastapi`, `android-compose`, `swiftui`, `dbt`, `kubernetes`, `prometheus`, `release-please`, `renovate`.
- Setups requested with `--with`: `architecture`, `cloudflare-zero-trust`, `frontend-quality`, `performance`, `api-design`, `ci-efficiency`, `review-and-docs`, `research`, `homelab`, `factory` (software factory line: design rules in `docs/software-factory-2026-12-24.md`, stage table and history in `docs/software-factory-2026-12-07.md`).
- Each setup in `setups.json` declares `detect` (`files`: file patterns, `supabase/` for a folder; `npm`: exact `package.json` dependency names; `deps`: whole words searched in the other manifests), `skills` and `plugins` (notes displayed, never installed).
- `detect` reads the root and two folder levels (excluding hidden folders except `.github`, `node_modules` and build folders) and shows the evidence for each detection, so a false positive can be dropped with `--skip`.
- `setup` installs like `add` without `--force`: a skill already present, or modified locally, is never overwritten. `--only` and `--skip` only filter the proposal.
- Avoid `add --tag`: a tag installs everything, including outside the stack (`add` warns beyond 12 skills).
- Installed by name, on demand: `handoff`, `grilling`, `grill-me`, `be-delusional`, `move-37`, `writing-for-agents`, `icm-architect`, `stack-setup`. Heavy import, never in a batch: `cloudflare-one` (26 139 characters on every trigger).

## Plugins

`plugins/` sorts Claude Code plugins and MCP servers by use case (front, back, infra, security, memory and context, costs, quality, workflow), with an argued `avoid/` folder. Each entry gives the repository, license, commit read, what the plugin installs (skills, hooks, MCP, commands), its risks, its level of evidence and a verdict. Criteria and evaluation procedure: `plugins/README.md`. Nothing there installs automatically.

## Hooks

`hooks/` holds eight scripts (measurement log, repeated-call detector, quiet outputs, compaction instruction, syntax check, three optional ones including a version-pinning check). `skills.py hooks --print` prints the settings fragment without copying anything; without `--print`, the command copies the scripts into `~/.claude/hooks/skills/`. It never writes `settings.json`. The scripts are checked by `SHA256SUMS` and by the tests (no network, no `eval`). No gain is claimed: the log is there to measure it. See `hooks/README.md`.

## Mods

A mod runs inside Claude Code with the account's full rights. `mods/` says when a native setting is enough, what a mod kept here may call, and holds one: `last-check`, a status line that tells the person when code changed after the last check that passed. It calls nothing but `$.ui.status`. Nothing installs it: `claude --plugin-dir ~/Developer/skills/mods/last-check` tries it for one session. See `mods/README.md`.

## What the measurements say

First measurement (`docs/measurement-2026-12-05.md`, reproducible with `python3 measure.py`, rerun after the translation to English):

- At 51 skills with distinct descriptions, choosing the right skill is no worse than with the `detect` list (31/32 in both cases with the French descriptions, 32/32 in both after the translation to English; 16 tasks, one model: local measurement, small).
- Removing the catalogue from the session cuts input cost by only about 1.4 %: cost comes from context length and the number of requests. `detect` is justified by readability and risk, not by token savings.

Rules for any figure quoted here: a savings percentage states its baseline, the pricing (with or without cache) and whether success is constant; a comparison records the number of turns and the tokens read from cache. Before/after protocol: `docs/research-2026-12-04.md`, section 5. RTK shows why: its author announces "60 to 90 %" fewer tokens on command outputs, while the first outside measurement found a total cost of -1.1 % (+/- 2.9) on Claude Code with Sonnet 5 and -3.6 % (+/- 3.5) with Opus 4.8, and a higher cost in 12 of 30 pairs of repository and agent (RTK 0.45.0, arXiv 2610.22732, preprint by the authors of a competing tool). No local measurement yet.

## Design principles

Argued refusals. The evidence comes from studies that are often single, on other repositories: these rules avoid regressions, they do not promise gains.

- No model-generated skill without line-by-line human review (self-generated skills: -8.1 to -11.5 points, arXiv 2602.12670v4, peer-reviewed: NeurIPS 2026 poster, confounded protocol; agents that review instruction files find 1.3 to 3.9 % of what human reviewers raise, arXiv 2611.18582, preprint).
- No generated `AGENTS.md` or `CLAUDE.md`, and no architecture tour in them (cost +20 to 23 % with no significant gain, arXiv 2602.11988v3, workshop: ICLR 2026 workshop poster).
- No skill or hook that deletes or rewrites history mid-session (cheaper in 0 of 42 evaluations with caching, arXiv 2610.35496, preprint; clearing old results at once pays 1.6 to 2.3 times as much for input at equal success, arXiv 2612.28038, preprint; both read as abstracts only).
- Skills, `AGENTS.md` and `CLAUDE.md` change at the end of a session: they sit in the cached prefix (Anthropic documentation).
- No external memory layer in place of markdown and grep (arXiv 2507.05257, peer-reviewed: ICLR 2026 poster).
- No multi-agent orchestration by default for code (-0.3 % on average with a very wide spread, arXiv 2512.08296v3, preprint; on Sonnet 5 and Gemini 3.8 Flash a tuned single agent matched or beat every multi-agent system tested, arXiv 2612.28759, preprint). Claude Code now ships the machinery (workflows, subagents that spawn subagents): available is not a reason to use it.

## Contributing

Add a skill:

1. `skills/<name>/SKILL.md` with `name`, `description` and `tags: a, b` (categories: `general`, `infra`, `backend`, `frontend`, `architecture`, `security`, `process`, `knowledge`, `docker`, `terraform`, `postgres`, `mobile`, `data`). For `detect` to propose it, add it to a setup in `setups.json`.
2. The description says what and when ("Use when ..."), starts with distinctive words, aims for 300 characters and never exceeds 1 024.
3. Nothing project-specific, no secrets.
4. `python3 test_skills.py` must end with `ok`.

Curate before adding: improve or merge an existing skill first, distil an import instead of copying it whole, and track upstream changes with `python3 skills/curate/scripts/upstream.py`. Procedure: `skills/curate/SKILL.md`.

Import a third-party skill: read all of its content (SKILL.md, references, scripts), copy it at a specific commit and write `skills/<name>/SOURCE.md` (repository, 40-character SHA, license, the words "Read in full", modifications). Keep its license file.

The tests fail beyond 8 000 characters of `SKILL.md` outside the `LONG_OK` list (skills not yet distilled; the list only shrinks), warn for the listed ones and beyond 20 routable skills (conventions against drift, not measured optima; only 1 024 is a format limit). They fail if an import has no complete `SOURCE.md`, if a description exceeds 1 024 characters or has no usage clause, if a `SKILL.md` exceeds 20 000 characters outside the exception list, if a plugin entry is incomplete or missing from the index, if a skill runs a command while it loads or pre-approves tools outside the reviewed list, if a file is not plain UTF-8, if a mod calls more than its README allows, or if a file contains a suspicious pattern (invisible Unicode, instruction-override phrase, download piped to a shell, long base64, credentials path; a reviewed false positive is declared per file in `SUSPECT_OK`). This detector is a tripwire on import updates, not a defense: reading in full remains the real control.

## Credits

Pinned imports (short commit here, full SHA in each `SOURCE.md`, with the source, modifications and unverified points):

| Author | Repository | Commit | License | Skills |
|---|---|---|---|---|
| Matt Pocock | `mattpocock/skills` | `58af1d7`, `688f28b` (`grilling`, `tdd`), `b2fb441` (`handoff`, `to-spec`), `4536c43` (`codebase-design`, `research`, `pr`) | MIT | `writing-for-agents`, `grilling`, `grill-me`, `handoff`, `diagnosing-bugs`, `tdd`, `codebase-design`, `research`, `pr`, `to-spec` (with `to-tickets`) |
| Cloudflare | `cloudflare/skills` | `47dfc2c`, `632f781` (`cloudflare-one`, `cloudflare-tunnel`) | Apache-2.0 | `cloudflare-one`, `cloudflare-tunnel`, `cloudflare-waf`, `web-perf` |
| Jake Van Clief | `RinDig` | `8bc2f56` | MIT | `icm-architect` |
| Anthropic | `anthropics/skills` | `c82f95b` | Apache-2.0 | `frontend-design` |
| Vercel | `vercel-labs/agent-skills`, `vercel/next.js` | `5a37a63`, `f4e2a01` | MIT | `web-design-guidelines`, `next-performance` |
| Docker | `docker/skills` | `80c327c` (`docker-build-strategies`), `ce4693b` (`docker-compose-patterns`) | Apache-2.0 | `docker-build-strategies`, `docker-compose-patterns` |
| Supabase | `supabase/agent-skills` | `c9be0e9` | MIT | `supabase-postgres-best-practices` |
| Sentry | `getsentry/skills` | `a582c51` | Apache-2.0 | `gha-security-review` |
| HashiCorp | `hashicorp/agent-skills` | `5e30fa5` | MPL-2.0 | `terraform-style-guide` |
| Addy Osmani | `addyosmani/agent-skills`, `addyosmani/web-quality-skills` | `702dac3` (`api-and-interface-design`, `performance-optimization`), `57d90c8` (`observability-and-instrumentation`), `afa8da9` (`seo`) | MIT | `observability-and-instrumentation`, `api-and-interface-design`, `performance-optimization`, `seo` |
| Jakub Krehel | `jakubkrehel/skills` | `2c72762` | MIT | `better-accessibility`, `better-writing`, `better-colors` |
| Jesse Vincent | `obra/superpowers` | `22f0b46` | MIT | `receiving-code-review` |
| riekelt | `riekelt/technical-writer` | `d6c17be` | MIT | `technical-writing`, `reviewing-technical-prose` |
| GitHub | `github/awesome-copilot` | `72b50b3` | MIT | `github-actions-efficiency` |
| bmad-labs | `bmad-labs/skills` | `c8de4cb` | MIT | `release-please` |
| Grafana | `grafana/skills` | `8fb72a5` | Apache-2.0 | `prometheus` |
| Lukas Niessen | `LukasNiessen/kubernetes-skill` | `34f93c1` | MIT | `kubernetes-skill` |
| Chris Banes | `chrisbanes/skills` | `0403f21` | Apache-2.0 | `compose-state-and-effects`, `compose-performance`, `compose-ui-testing-patterns`, `kotlin-concurrency-and-flow` |
| Paul Hudson | `twostraws/SwiftUI-Agent-Skill` | `f2920b6` | MIT | `swiftui-pro` |
| Lauren Tan | `uw-loci/agent-skills` | `4eec612` (`correct`), `7864936` (`create-verification-skill`, `maintain-verification-skill`), `dc3a188` (`interrogate`, `blast-radius`) | MIT | `correct`, `create-verification-skill`, `maintain-verification-skill`, `interrogate`, `blast-radius` |
| Dan McAteer | `DannyMac180/skills` | `5f9885d` (`be-delusional`), `4f66c0a` (the others) | MIT | `be-delusional` (with `be-ambitious`), `move-37`; rules taken into `curate` (`earn-your-tokens`) and `reviewing-technical-prose` (`slop-cold-read`) |
| Lauren Tan | `cursor/plugins` (pstack) | `200f831` (`principle-build-the-lever`), `ecaecf2` (`no-prose`) | MIT | `principle-build-the-lever`, `no-prose` (merged into `correct`) |
| dbt Labs | `dbt-labs/dbt-agent-skills` | `b8facde` | Apache-2.0 | `using-dbt-for-analytics-engineering` |
| FastAPI | `fastapi/fastapi` | `7cc661e` | MIT | `fastapi` |
| Svelte | `sveltejs/ai-tools` | `5c3ad9b` | MIT | `svelte-core-bestpractices` |
| Angular | `angular/angular` | `313f128` | MIT | `angular-developer` |
| Vue | `vuejs-ai/skills` | `198f0cd` | MIT | `vue-best-practices` |
| David A. Wheeler | `david-a-wheeler/secure-dependencies` | `ec00d7a` | MIT | `secure-dependencies` |

Points of attention recorded in the `SOURCE.md` files: `terraform-style-guide` is MPL-2.0 (file-level copyleft, its `LICENSE` travels with every copy); `web-design-guidelines` declares MIT in its repository README only (text quoted in `NOTICE`); `docker-compose-patterns` recommends a plaintext `.env`, `secrets-hygiene` takes precedence; several frontend skills contradict each other on minor points, the most detailed one takes precedence.

## License

MIT for the code and text written here (`LICENSE`). Each imported skill stays under its original license.
