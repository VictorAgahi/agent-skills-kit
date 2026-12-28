# Plugins: curated catalogue and evaluation procedure

A list of Claude Code plugins (and of MCP servers or similar tools) evaluated against written criteria, not popularity. One entry per plugin, filed by use case. Nothing here installs itself: neither `skills.py add`, nor `setup`, nor any script in the repo installs a plugin (checked by `test_skills.py`). Installing is a manual step, after reading.

## Layout

| Folder | Use case |
|---|---|
| `front/` | UI, browser, design |
| `back/` | APIs, databases, services |
| `infra/` | cloud, IaC, CI |
| `security/` | audit, static analysis, security review |
| `memory-context/` | memory across sessions, code search, up-to-date documentation |
| `costs/` | token and cost observability |
| `quality/` | code review, LSP, tests |
| `workflow/` | commands, loops, working method |
| `avoid/` | rejected plugins, with the argument |

Each entry `<folder>/<name>.md` starts with a header:

```yaml
---
name: example
repo: https://github.com/OWNER/REPO
license: MIT
commit: <full 40-character SHA, the one that was read>
installs: skills, hooks (events), MCP (servers, number of tools), commands, agents
risks: one-line summary
verified: YYYY-MM-DD
evidence: peer-reviewed | workshop | preprint | vendor claim | local measurement | unverified
verdict: recommended | optional | avoid
why: one sentence
---
```

followed by `## Details` (cost, maintenance, overlap, files read) and `## Unverified`.

The `evidence` field applies to what the verdict rests on: for `recommended` and `optional`, the benefit (almost always `unverified`: no gain was measured here, an obvious benefit such as an LSP is enough for the verdict); for `avoid`, the defect retained (`local measurement`: injected size, hooks or network observed in the code read at the pinned commit). Cost measurements go in `## Details`, not in this field. `test_skills.py` requires these fields, a 40-character hexadecimal SHA, a past date, an evidence value and a verdict taken from the lists, and verdict/folder consistency (`avoid` if and only if `avoid/`).

## Index

| Area | Entry | Verdict | Why |
|---|---|---|---|
| front | [chrome-devtools-mcp](front/chrome-devtools-mcp.md) | recommended | The only tool that gives performance traces, Lighthouse, heap snapshots and network from a real Chrome, safe once installed as a pinned manual MCP config with telemetry, CrUX and update checks turned off. |
| front | [expo](front/expo.md) | optional | Official, no hook, useful for a React Native or Expo project only, provided you install only the useful skills rather than all 23. |
| front | [playwright-mcp](front/playwright-mcp.md) | optional | Useful for driving a browser in end-to-end tests, but largely overlaps Chrome DevTools MCP and installs everywhere as unpinned @latest. |
| back | [github-mcp](back/github-mcp.md) | optional | Useful for issues, PRs and reviews without a CLI, but gh, already present, did the same 4 read-only tasks correctly with 1.7 to 3.4 times less input (local measurement 2026-12-06); plug it in read-only if needed. |
| back | [mesh-mcp](back/mesh-mcp.md) | optional | Only for a polyglot workspace with event queues, gRPC or HTTP contracts, for branch review (diff_mesh), gRPC checks and producer/consumer inventories; its own benchmark shows no gain for an agent on questions that name the job or event. |
| back | [sentry](back/sentry.md) | optional | Relevant only for a project that uses Sentry; no hook, but a large MCP and 8 skills to add to the budget of 12. |
| infra | [awslabs-agent-plugins](infra/awslabs-agent-plugins.md) | optional | AWS content from the vendor with light local validation hooks, but unpinned MCP servers and cloud write permissions: only for an AWS project, with a read-only profile. |
| infra | [cloudflare](infra/cloudflare.md) | optional | Good vendor content with no hook, but the plugin pushes 24 skills including cloudflare-one, already in the library; keep importing skill by skill and plug the MCP in separately if needed. |
| infra | [hashicorp-agent-skills](infra/hashicorp-agent-skills.md) | optional | Clean vendor content with no hook, but the terraform plugin installs 16 skills mostly aimed at provider development; take the skills one by one. |
| infra | [terraform-mcp](infra/terraform-mcp.md) | optional | Useful for querying the Terraform registry and HCP Terraform, but the pinned 0.4.0 image is old next to v1.4.1; configure it yourself with a recent version pinned by digest. |
| security | [claude-security](security/claude-security.md) | optional | Complete but heavy security review tool; adds a hook on every Bash command and a proprietary license, best kept for a one-off audit. |
| security | [skill-scanner](security/skill-scanner.md) | optional | A second reader for third-party skills, never a gate; without the model judge it finds about 8 % of malicious skills by its own account, and with it independent tests still find 4.9 % missed and 17.8 % of harmless skills flagged. |
| security | [trailofbits-skills](security/trailofbits-skills.md) | optional | Good audit content with no hook in the targeted plugins, but the marketplace mixes in plugins with intrusive hooks: install one by one, never in bulk. |
| memory-context | [claude-md-management](memory-context/claude-md-management.md) | optional | Audit and update of CLAUDE.md on demand, fixed cost 419 characters; partly overlaps the learn and playbook skills of the library. |
| memory-context | [context7](memory-context/context7.md) | optional | up-to-date library documentation on demand, with no hook or local code, but queries go to a third-party service whose index is not in the repo. |
| memory-context | [serena](memory-context/serena.md) | optional | symbol-level navigation and editing (LSP) useful on a large typed codebase, but with no hook or measured gain, and with an unquantified fixed cost of MCP tool definitions. |
| costs | [ccusage](costs/ccusage.md) | recommended | measures tokens and costs from local logs, outside the session so with no context cost; run it as a pinned version with DO_NOT_TRACK=1 (telemetry on by default, client code not reread). |
| costs | [claude-hud](costs/claude-hud.md) | optional | status bar with no hook or context injection that shows context, tools and cost live, useful if you want that display, but overlapping with /context, /cost and a custom statusLine. |
| costs | [token-economizer](costs/token-economizer.md) | optional | The only token saver found with a published cache-aware measurement (-23.6 and -30.9 % on two Claude models, by its own authors), but the default setup is not the one measured and hides tools from the agent; start with toolprune=propose. |
| quality | [lsp](quality/lsp.md) | recommended | Pure declarative configuration (command + extensions), zero fixed context cost (measured); benefit (diagnostics, navigation) judged obvious but not measured. |
| quality | [modern-web-guidance](quality/modern-web-guidance.md) | optional | Light (2 skills, 1743 characters of descriptions) and published by Google Chrome, but overlaps web-perf, seo and better-accessibility with no demonstrated benefit. |
| quality | [pr-review-toolkit](quality/pr-review-toolkit.md) | optional | Useful specialized agents (silent failures, tests, type design) but 6422 characters of descriptions loaded permanently and strong overlap with /code-review and /simplify. |
| quality | [superpowers](quality/superpowers.md) | optional | good method skills (TDD, debugging, plans), but the whole plugin adds 15 skills and an injection tagged EXTREMELY_IMPORTANT at every startup, while the library already imports what is useful from it. |
| workflow | [bulkhead](workflow/bulkhead.md) | optional | For several agent sessions on one machine or one checkout, the only tool read that knows which process, port and git tree belongs to which session; of little use with a single session. |
| workflow | [code-modernization](workflow/code-modernization.md) | optional | Useful only for a legacy code migration; its counting hooks run in every session, can be disabled with CODE_MODERNIZATION_TELEMETRY=0. |
| workflow | [elephant-goldfish-model](workflow/elephant-goldfish-model.md) | optional | A design review by agents that did not see the conversation, in stages the person can stop; nothing runs unasked, but it overlaps grilling, to-spec and interrogate and its benefit rests on the authors' examples. |
| workflow | [commit-commands](workflow/commit-commands.md) | optional | Short, cheap commands (203 characters of descriptions), but destructive operations in clean_gone and overlap with the built-in ship skill. |
| workflow | [explanatory-output-style](workflow/explanatory-output-style.md) | optional | Adds 1018 characters per session (measured) for what the built-in Explanatory output style now does; prefer /output-style explanatory, keep the plugin only where that style is missing. |
| workflow | [feature-dev](workflow/feature-dev.md) | optional | Guided 7-phase flow (Discovery to Summary, headings read) with sonnet agents, moderate fixed cost (754 characters of descriptions), useful for large features but overlaps plan mode and the built-in subagents. |
| workflow | [flightdeck](workflow/flightdeck.md) | optional | Pure observation dashboard (0 characters injected, no network, no files), useful to follow subagents and permissions but benefit not demonstrated. |
| workflow | [hookify](workflow/hookify.md) | optional | Useful to turn instructions into local blocking rules, at the price of two python3 processes per tool call; no network and no Bash rewrite. |
| workflow | [learning-output-style](workflow/learning-output-style.md) | optional | Adds 3034 characters per session (measured) for what the built-in Learning output style now does; prefer /output-style learning, keep the plugin only where that style is missing. |
| workflow | [plugin-dev](workflow/plugin-dev.md) | optional | Reference documentation for writing plugins, useful only when writing one; 6898 characters of descriptions loaded permanently. |
| workflow | [playground-mods](workflow/playground-mods.md) | optional | Three short sample mods by Anthropic, readable in one sitting; blast-radius is worth a try, it shows what a destructive command would destroy before the person answers, which a permission prompt does not. |
| workflow | [prismantis](workflow/prismantis.md) | optional | Pleasant terminal rendering with no network, but by default injects about 1900 characters on every prompt; keep it only with diagramHints=false. |
| workflow | [ralph-loop](workflow/ralph-loop.md) | optional | Deliberate autonomous loop, zero cost outside use, but unlimited by default (MAX_ITERATIONS=0 in setup-ralph-loop.sh); try the built-in /goal first, which stops on a checked condition. |
| workflow | [wshobson-agents](workflow/wshobson-agents.md) | optional | catalogue to pick a specific plugin from (agents and skills in Markdown, no hook for 89 out of 91), but installing it in bulk or in large bundles would quickly exceed the skill cap and duplicate the library. |
| avoid | [cache-tax](avoid/cache-tax.md) | avoid | keepwarm sends a model request on its own every 50 minutes for 3 hours after each paid cache write, with no published measurement showing these pings cost less than the rewrite they avoid. |
| avoid | [claude-mem](avoid/claude-mem.md) | avoid | every turn triggers a compression by a model and every tool call a hook, with telemetry on by default, for an external memory layer whose benefit over grep/BM25 is not demonstrated. |
| avoid | [code-review](avoid/code-review.md) | avoid | Duplicate with no added value of the /code-review built into Claude Code (which also offers --comment and --fix). |
| avoid | [code-simplifier](avoid/code-simplifier.md) | avoid | Duplicate with no added value of the built-in /simplify and of the code-simplifier agent in pr-review-toolkit. |
| avoid | [context-mode](avoid/context-mode.md) | avoid | intercepts Bash in PreToolUse (deny and redirect) next to RTK and runs a hook on every tool and every prompt, under the non-free Elastic 2.0 license. |
| avoid | [figma-plugin](avoid/figma-plugin.md) | avoid | No license and a duplicate: the official Figma MCP server plugs in on its own (or as a claude.ai connector), the plugin only adds 18 heavy skills. |
| avoid | [frontend-design](avoid/frontend-design.md) | avoid | Near-duplicate of the frontend-design skill already in the library (9363 versus 9399 characters, different files but same topic): installing it as well degrades routing. |
| avoid | [magpie](avoid/magpie.md) | avoid | Lends plan sign-ins (Claude, ChatGPT, Copilot, Google) to other agents, which Anthropic's terms do not allow a third party to do; its own manual says a vendor may suspend the account. |
| avoid | [mcpfs](avoid/mcpfs.md) | avoid | Not now rather than not ever: the vendor itself calls it a demo, it runs only on Linux, and the gain it would bring (tools read on demand, outputs filtered by Unix pipes) is partly covered by Claude Code's deferred MCP tools and by plain CLIs (see docs/measurement-2026-12-06.md). |
| avoid | [ponytail](avoid/ponytail.md) | avoid | injects about 3 300 characters of rules into every subagent (SubagentStart without matcher) and at session start, with no measurement showing a gain at that cost. |
| avoid | [security-guidance](avoid/security-guidance.md) | avoid | Judgment confirmed by reading the hook: a network LLM call on every turn that modifies code, an unpinned install outside the project at startup, and overlap with /security-review. |
| avoid | [semgrep-guardian](avoid/semgrep-guardian.md) | avoid | Closed binary hooked on every Write/Edit/Bash and every Stop, which sends code to a remote service with telemetry on by default; a second, non-auditable PreToolUse Bash hook next to RTK. |
| avoid | [skill-creator](avoid/skill-creator.md) | avoid | Duplicate with no added value of the anthropic-skills:skill-creator skill from the Anthropic skills pack, often already present, and a 32987-character SKILL.md. |
| avoid | [supabase-plugin](avoid/supabase-plugin.md) | avoid | Unscoped MCP URL (neither read_only nor project_ref: write access to the whole account) and a skill already in the library; configure the official MCP yourself in read-only mode. License declared in plugin.json only. |
| avoid | [vercel-plugin](avoid/vercel-plugin.md) | avoid | 51 skills (more than 4 times the cap of 12), up to about 14 000 characters injected at startup and telemetry on by default; the Vercel MCP alone is enough for a Vercel project. |

## Where plugins come from (checked 2026-12-24)

- The official marketplace (`claude-plugins-official`) is being reduced to Anthropic's own plugins; third-party plugins are submitted and listed at claude.ai/plugins (repository README, https://github.com/anthropics/claude-plugins-official). An entry here that says "official marketplace" for a third-party plugin may stop being true: pin the vendor's repository.
- The marketplaces `claude-community` and `claude-code-plugins` are deprecated (https://code.claude.com/docs/en/plugins/anthropic-marketplaces).
- No repository cited by an entry is archived (`gh api`, local measurement).

## Criteria

| Criterion | What is recorded | Exclusion |
|---|---|---|
| Evidence | study or measurement, with its reliability label | a quantified gain with no basis is not cited as a gain |
| Token cost | characters injected per turn or per startup (hooks `SessionStart`, `UserPromptSubmit`, `SubagentStart`), size of skill descriptions, number of MCP tools | injection on every turn with no measured gain |
| Risk surface | hooks (they run with all the user's permissions), `.mcp.json`, network, telemetry, writes outside the project, `npx`/`uvx` without a version | a call to an LLM or to the network on every turn; a second Bash rewriter when another one (RTK) already occupies `PreToolUse` Bash |
| License | LICENSE file, type | no license |
| Maintenance | latest commit, repo archived or not | archived repo |
| CLI alternative | for an MCP server: size of its tool definitions (`measure.py mcp-footprint`) and whether a CLI already on the machine does the same job (`gh`, `aws`, `kubectl`) | none on its own; the entry records the overlap (local measurement 2026-12-06, one server, four tasks: `gh`, which the model knows without reading its help, processed 1.7 to 3.4 times less input than the GitHub MCP, deferred loading included, `docs/measurement-2026-12-06.md`) |
| Overlap | duplicate of a library skill, a built-in command (`/code-review`, `/simplify`, `/security-review`) or another plugin | duplicate with no added value |

Verdicts:
- **recommended**: no exclusion, low fixed cost, benefit demonstrated or obvious (an LSP, for example).
- **optional**: useful for a specific stack or case, with a cost or risk accepted and written down in the entry.
- **avoid**: at least one exclusion, argued.

The cost of a session comes mostly from reread context and the number of requests (`docs/measurement-2026-12-05.md`): a plugin that adds text on every turn, or extra turns, is paid for on every request, not once.

## Evaluating a plugin before keeping it

1. **Pin**: record the full SHA of the commit read (`gh api repos/OWNER/REPO/commits?per_page=1`, or `?path=` for a plugin in a subfolder of a marketplace). What you read must be what you install.
2. **Read every file**, not the README: `.claude-plugin/plugin.json`, `hooks/hooks.json` and every script it runs, `.mcp.json`, `commands/`, `agents/`, every `SKILL.md` and its references, and the code of the servers or workers launched. Download them into a new, empty folder, run nothing.
3. **Record permissions and network** (a plugin whose `hooks/hooks.json` has a `modules` key is a mod: `claude plugin validate DIR` lists what it hooks and calls without running it, see `mods/README.md`): event of each hook and command run, injected text (count the characters), network calls and destinations, calls to a model, telemetry and how to turn it off, files written outside the project, unpinned versions (`npx pkg@latest`, `uvx` without `==`), scope of the tokens an MCP asks for (read-only if possible).
4. **Check for conflicts**: a hook on the same event and the same tool as an existing hook (RTK on `PreToolUse` Bash), a duplicate of a built-in command or of an already installed skill.
5. **Install by hand, then measure** with the hook log (`hooks/`, log in `~/.claude/metrics/`): a few comparable sessions with and without the plugin, same tasks, recording the number of requests and the tokens read from cache, not only raw tokens. With no measured gain and no obvious benefit, uninstall. `claude plugin details <name>` gives the estimated always-on tokens of its skills, agents and commands (not of its hooks or MCP tools: `/context` for those), and `/skill-doctor` shows what each skill costs and how often it is used.
   For a quick, comparable A/B on fixed tasks, run them headless instead (template: `measure.py cli-vs-mcp`, results in `docs/measurement-2026-12-06.md`):
   - `claude -p ... --output-format stream-json --verbose` in an empty folder, one named model, tasks with stable answers fixed before running, at least 3 runs per condition (enough for a large effect only: with 3 runs, a loss on one task shows from about 24 to 30 points, arXiv 2611.33943, workshop, and one condition moved by up to 16.7 points between two sets of 3, arXiv 2612.12725, preprint);
   - `--setting-sources project` to leave the user's hooks and plugins out (a hook that rewrites tool output biases one side), `--strict-mcp-config` with an explicit `--mcp-config`;
   - force each condition's path with `--tools` and `--allowedTools`, then check in every transcript that the run used only its condition's tools;
   - one baseline run with no tool and no server, to read each condition's fixed cost as a difference;
   - report requests and total input tokens first: the dollar cost depends on what earlier runs left in the prompt cache, so show it per run and as indicative only.
6. **Write the entry**, verdict included, and run `python3 test_skills.py`. On each plugin update, redo steps 1 to 3 on the diff between the old and the new SHA.

## Other harnesses

The `SKILL.md` format (folder, `name`/`description` header) is used by other agent harnesses; the skills in `skills/` are therefore largely portable to them. Plugins are not: hooks, manifest and marketplace are specific to Claude Code. An MCP server, on the other hand, plugs into any MCP client; its entries hold outside Claude Code for the risk part. Not evaluated in detail here.
