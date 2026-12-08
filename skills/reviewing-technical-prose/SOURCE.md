# Source

- Repository: https://github.com/riekelt/technical-writer (MIT license, see LICENSE; copyright (c) 2026 riekelt)
- Pinned commit: d6c17be81adad54ee9b0fc90af54e3817846011d
- Original path: plugins/technical-writer/skills/reviewing-technical-prose
- Read in full on 2026-12-05 before import: SKILL.md, the only file in the folder. Checked: no script, no hook, no telemetry, no network call, no invisible Unicode (pure ASCII), no injection text.
- Modifications:
  - description rewritten with a "Use when" clause (the original started with "Load to review"). Original: "Load to review, critique, give feedback on, edit, or rewrite existing technical text of any length, including documentation in a pull request, and as the final check before a document ships. Not for reviewing code. Builds on technical-writing: load both."
  - line `tags: general, knowledge` added to the frontmatter.
  - LICENSE from the repository root added. Body of SKILL.md identical to the source (checked with diff -r) until the change below.
  - 2026-12-08: one paragraph added under Overview, "Read it cold" (review by a fresh subagent given only the document, or flag a warm read), taken from `slop-cold-read` (https://github.com/DannyMac180/skills, MIT, commit 4f66c0a2bc72346b892dad464bfa994413d683e3, slop-editor/skills/slop-cold-read, read in full on 2026-12-08). Line-by-line review by Victor still to do.
- Warnings:
  - Depends on `technical-writing` (section "REQUIRED BACKGROUND", references/style.md and references/truth.md of that skill): install both together.
  - Young single-author repository: 50 stars, created on 2026-08-19, last commit on 2026-12-01. Watch the maintenance.
  - Does not review code: only prose (including that of a PR).
- Size: SKILL.md 7,562 characters; no annex of its own.
