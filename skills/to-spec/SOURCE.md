# Source

- Repository: https://github.com/mattpocock/skills (MIT license, see LICENSE; copyright (c) 2026 Matt Pocock)
- Pinned commit: b2fb44151ea2afdfc7a15b5928eff495285e2dc4
- Original path: skills/engineering/to-spec and skills/engineering/to-tickets (last commit on this folder: 2026-08-19 and 2026-11-29)
- Read in full on 2026-12-08 before import: both SKILL.md files and their agents/openai.yaml (config of another tool, not copied). Checked: no script, no hook, no telemetry, no download at run time, no injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter. User-invoked upstream (`disable-model-invocation: true`): not routable, no "Use when" clause needed.
  - merged with `to-tickets`: its vertical-slice rules, blocking edges, expand-contract rule for wide refactors, quiz step and ticket template became the section "Tickets"; description extended to say so.
  - tracker: `/setup-matt-pocock-skills` and the `ready-for-agent` label removed (not in this library); output goes to `docs/specs/<slug>.md` by default, GitHub issues only on request and shown first.
  - non-ASCII characters of to-tickets (arrows, en dash, ellipsis) replaced or removed.
  - LICENSE from the repository root added. Everything else is identical to the source.
  - 2026-12-24: section "Entry filter" written here (need, implicit requirements, proofs by rule, size), "Start from" and a proof line added to the ticket template. Reasons and evidence: docs/software-factory-2026-12-24.md, section 3.
- Size: SKILL.md 7,211 characters (5,455 at import).
