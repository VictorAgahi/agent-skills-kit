---
name: technical-writing
description: "House style and truth rules for technical documents read by people: READMEs, guides, specs, design docs, runbooks, postmortems, changelogs, tickets, API references. Use when writing or editing such a document. Not for code, commit messages, PR bodies, chat replies, marketing copy, or agent instructions (skills, AGENTS.md, CLAUDE.md)."
tags: general, knowledge
---

# Technical writing

Core principle: **a document states current, verified behavior, conclusion first, every claim traceable to a source, every fact in exactly one place.** A thin document beats an overstated one. Documents keep their own language; the structural and truth rules apply in any language, the word lists in `references/style.md` are English-specific. These rules govern documents, not chat replies. For a review, a rewrite of someone else's text, or the final pass before delivery, also load `reviewing-technical-prose`.

Out of scope: marketing copy, social posts and UI microcopy (only `references/truth.md` binds them); deciding content (truth comes from the sources); restyling documents that follow their own conventions. A request to make a document "punchy" or "persuasive" does not change the register: the numbers persuade.

## Before drafting

1. Read up to two comparable documents in the same directory and adopt their structure and tone (fewer exist: read what there is, then repository conventions). Add the new document to the indexing `README.md` if there is one. If the topic already lives somewhere, extend that owner instead of starting a rival.
2. State in working notes, not in the document: `Kind: <normative|descriptive|historical|runbook|reference> | Audience: <the actual person> | Purpose: <the verb the reader must accomplish> | Non-goals: <...>`. Assume safely when it changes nothing; ask only when an unknown changes audience, substance or scope; never invent a fact to fill a field.

## Classify before editing

"Update docs to match code" is wrong for two of the five kinds.

| Kind | Examples | Edit rule |
|---|---|---|
| Normative | principles, contracts, style guides | Code violates the contract: record the violation, do not water the contract down. Edit only when it names deleted or renamed concepts. |
| Descriptive | flows, component docs, state machines | Match the code exactly; verify against implementations, not names. |
| Historical | changelogs, old specs, decision logs, applied migrations | Never rewrite; flag the discrepancy, supersede with a new entry. |
| Runbook | operations, troubleshooting, releases | Match reality; every step was actually run. |
| Reference | API docs, config references, indexes | Exhaustive: every key and flag, with defaults and usage. |

A whole document about something deleted is not deleted: add a one-line banner ("> NOTE: describes removed component X; see Y") and leave removal to the owner.

## Precedence

1. Truth, safety and historical integrity. 2. The hard rules below. 3. The schema and conventions of the target directory. 4. Style preferences in `references/style.md`.

Existing practice settles only what a higher rule leaves open: it never weakens sourcing, rewrites accepted history, or presents unverified work as shipped. An author's "leave my voice alone" stops the style pass, nothing else.

## Hard rules

- **No em dashes, en dashes or ` -- `.** Use commas, colons, semicolons, periods, parentheses, or ` - ` with spaces as an aside. A hyphen serves ranges (`2026-2030`). Check all three forms before delivery.
- **No changelog section or "last updated" field in a document**, and per sentence: describe current behavior, never the previous one ("this step replaced the manual check" belongs in a release note).
- **No delivery history as status** in prose, comments, names or strings: no phases, task IDs, ticket keys, SHAs or plan references describing how work was delivered. A pinned commit may appear only as claim evidence; ticket keys only as tracker metadata, commits, plans and citations, never in code comments or user-facing content.
- **Never state as fact what you cannot trace** to code at a cited path, a pinned commit, a test, a document or a primary source. "The source says nothing about this" beats a plausible guess. See `references/truth.md`.
- **One fact, one home**; everything else links to it. When an index and its source disagree, the source wins and the index is the bug.
- **Accepted decisions and applied migrations are immutable**: corrections are new dated entries.
- **Headings in sentence case**, never Title Case.

## Workflow

1. Read and classify (above), state the checkpoint.
2. Draft conclusion first at every level: document, chapter, paragraph. Problem before proposal; each chapter opens with its outcome, not its approach.
3. Ground every claim and label its confidence: `references/truth.md`.
4. Style pass over sentences, words, headings and banned constructions: `references/style.md`.
5. Verify with the `reviewing-technical-prose` checklist; follow every reference to check it.

## Traps

- Documenting what the code already shows: documents own reasoning, constraints, invariants and alternatives.
- "Faster", "better" without a number or source: add the number or cut the claim.
- Vague owners ("still needs investigation" with no name or role); proposals that list benefits but no costs.
- Writing for "users": name the reader (developers: why and what changes tomorrow; leads: trade-offs and alternatives; management: yield, cost, risk; external readers: no unexplained internal names). Several audiences: the summary reads for the broadest one. A phrase that needs a footnote needs rewriting.
- Silently trimming, reordering or restyling a host document during an edit: edits are surgical, voice, structure, numbering and IDs preserved.
- Past roughly 800 lines of prose: split, and link the parts from the main document.
