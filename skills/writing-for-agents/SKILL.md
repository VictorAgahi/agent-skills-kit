---
name: writing-for-agents
description: Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md.
tags: general, process
---

Reference for any document an agent consumes: a skill, an `AGENTS.md` / `CLAUDE.md`, a doc reached by a pointer. The packaging differs, the writing does not: the same levers make the agent take the same _process_ every run, rather than produce the same output. For a skill, also read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) (frontmatter, invocation, router skills).

## Context pointers

A **context pointer** sits in the agent's context, names out-of-context material and encodes when to reach it: a skill description, an `AGENTS.md` line naming a doc. Its _wording_, not its target, decides when and how reliably the agent reaches the material. A must-have target behind a weak pointer is a variance bug: sharpen the wording first, inline only if that fails.

A pointer states what the material is and lists the **branches** (distinct cases, different paths through the document) that should trigger it. An always-loaded pointer costs on every turn, so prune it hardest: front-load the leading word; one trigger per branch (synonyms of one branch collapse into one); cut identity the body already carries.

## The two loads

- **Context load**: always-loaded material (an `AGENTS.md` line, a description) spends tokens and attention every turn, whether or not it fires.
- **Cognitive load**: the human as index, knowing which documents exist and when to reach for each. Not something to minimise: spend it where human judgement matters, remove it where it does not.

Material behind a pointer escapes context load at the price of the pointer's line; material with no pointer rides entirely on cognitive load.

A prescribed command spends context load through its **output**, re-read on every later turn: prescribe commands that print only what the step needs (`--json` with `--jq`, `--format`, `head`, `grep`), and a CLI the model knows over an MCP tool. Local measurement (2026-12-06, one server, four read-only tasks, `docs/measurement-2026-12-06.md` of the skills library): `gh --jq` returned 4 to 65 characters where the GitHub MCP tools returned 1,900 to 9,300, with 1.7 to 3.4 times less input processed and the same answers.

## Information hierarchy

A document holds **steps** (ordered actions) and **reference** (rules and facts consulted on demand), in any mix. Each piece sits on a ladder ranked by how immediately the agent needs it:
1. **In-file step**: what the agent does, in order.
2. **In-file reference**: consulted on demand; a flat peer-set (every rule of a review on one rung) is fine.
3. **Disclosed reference**: a separate file behind a pointer, from a sibling file to fully external material.

Push too little down and the top bloats; too much and you hide what the agent needs. **Progressive disclosure** (moving down the ladder) protects the hierarchy more than it saves tokens. The cleanest test is branching: inline what every branch needs, disclose what only some reach. Undisclosed reference buries steps and makes attending to them a coin-flip.

**Co-location**: keep a concept's definition, rules and caveats under one heading, so reading one part brings its neighbours; the document should read like documentation written for the agent. (Scattering fragments one meaning; duplication repeats it.)

**Sprawl**: a document too long even when every line is live and unique; attention thins. The cure is the ladder: disclose, and split by branch or sequence.

## Steps and completion criteria

Every step ends on a **completion criterion**. Two properties:
- **Clarity**: can the agent tell done from not-done? A vague bound ("understanding reached") invites **premature completion**, pulled by the visible **post-completion steps**. Sharpen the bound first; only if it is irreducibly fuzzy _and_ you see the rush, hide later steps by splitting, which works only across a real context boundary (hand-off, subagent; an inline call clears nothing).
- **Demand**: "every modified model accounted for" forces thorough work where "produce a change list" does not. Demand drives **legwork**, and binds reference too ("every rule applied").

The strongest criteria are checkable and exhaustive.

## When to split

A split spends one of the two loads; split only when it earns it. **By sequence**: when later steps tempt the agent to rush the current one (merging sequences does the reverse). **By invocation** (skills): see [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md).

## Leading words

A **leading word** is a compact concept already in pretraining that the agent thinks with (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never as a sentence, it anchors a region of behaviour in the fewest tokens by recruiting existing priors. A coined word recruits none: you pay its definition; reach for an existing word first. It anchors execution in the body (the same behaviour each time it appears, a class of thing to look for in flat reference) and invocation in a pointer (shared language across prompts, docs and code makes the material easier to reach).

Hunt for restatements to collapse: "fast, deterministic, low-overhead" becomes _tight_; "a loop you believe in" becomes _red_, a binary observable state. Fewer tokens and a sharper hook.

**Negation** steers badly: a prohibition makes the forbidden behaviour more available (_don't think of an elephant_). State the positive target ("write one-line comments"); keep a prohibition only as a hard guardrail with no positive phrasing, and pair it with the target.

## Pruning

- **Single source of truth** per meaning: one place to edit. **Duplication** costs maintenance and tokens and inflates a meaning's rank (the accidental inverse of a leading word, which repeats a token, never the meaning).
- The **environment** is a source of truth too (`package.json` scripts, config, directory layout, `--help`); restating it is a **cache**, worth it only when the lookup is expensive. Cache what looking cannot find: the unwritten convention, the reason behind a choice, the gotcha no config confesses.
- Check every line for **relevance**: it bears on the task and is not stale. Without pruning, **sediment** settles, because adding feels safe and removing risky.
- Hunt **no-ops**: an instruction the model already follows pays load to say nothing. The test (does it change behaviour versus the default?) is model-relative; settle disagreements by running the document. Delete the whole failing sentence. A leading word too weak to beat the default (_be thorough_) is a no-op too: use a stronger word (_relentless_).
