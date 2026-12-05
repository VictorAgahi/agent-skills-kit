# Source

- Repository: https://github.com/riekelt/technical-writer (MIT license, see LICENSE; copyright (c) 2026 riekelt)
- Pinned commit: d6c17be81adad54ee9b0fc90af54e3817846011d
- Original path: plugins/technical-writer/skills/technical-writing
- Read in full on 2026-12-05 before import: SKILL.md, references/truth.md and references/style.md (the two annexes, only pattern-scanned during the research, were read in full here). Checked: no script, no hook, no telemetry, no network call, no invisible Unicode (files in pure ASCII). Text resembling an injection: none; the only instruction that writes outside the target document was adding a line to the project's CLAUDE.md, removed.
- Modifications:
  - description rewritten with a "Use when" clause (the original started with "Load for any technical writing" and could over-trigger); it now excludes PR bodies (skill `pr`) and agent instructions (skills, AGENTS.md, CLAUDE.md: skill `writing-for-agents`). Original: "Load for any technical writing, editing, or review: READMEs, guides, specs, design docs, decision records, runbooks, postmortems, changelogs, tickets, API references, diagrams. When a narrower skill also matches, load both: it builds on this one's rules. Not for code, commit messages, chat replies, or marketing copy."
  - line `tags: general, knowledge` added to the frontmatter.
  - section "When to invoke": removed the sentence "then the matching document-type skill on top. These are routing hints; each skill's own body is the authority.", the instruction to write a line into the project's CLAUDE.md ("record the invocation in project memory") and the routing table to 10 skills of the same repository (writing-design-docs, recording-decisions, writing-changelogs, writing-runbooks, writing-issues, writing-postmortems, documenting-legacy-codebases, diagramming-processes, documenting-contracts, reviewing-technical-prose). Replaced by a sentence that keeps the only useful reference, to `reviewing-technical-prose` (imported with this skill).
  - LICENSE from the repository root added. references/ identical to the source; everything else is identical (checked with diff -r).
- Warnings:
  - Young single-author repository: 50 stars, created on 2026-08-19, last commit on 2026-12-01. Watch the maintenance; the install counter (33 K) is inflated by bulk installation.
  - Leftovers of the original ecosystem left as is: "Rule precedence" still cites "the active document-type skill" (point 2 and the following paragraph), with no skill of that type in the library; the rule stays readable (no exception applies).
  - Strong and personal style rules: no em dash or en dash, sentence-case headings, long list of banned phrasings. Apply them to the project's documents only if they do not contradict its conventions (the "Rule precedence" section provides for this).
  - Partial overlaps: `adr` sets the format of architecture decisions (this skill only gives the writing rules); `writing-for-agents` covers documents read by agents, excluded from the description; `conventions` already enforces zero emoji.
- Size: SKILL.md 8,641 characters (above the 8,000 warning threshold); references/style.md 9,627 and references/truth.md 6,400 characters, loaded on demand.
