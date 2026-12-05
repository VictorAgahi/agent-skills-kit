# Source

- Repository: https://github.com/obra/superpowers (MIT license, see LICENSE; copyright (c) 2025 Jesse Vincent)
- Pinned commit: 22f0b463e7a5e579904dd6211a520321035526f7
- Original path: skills/receiving-code-review (last commit on this folder: 2026-07-23)
- Read in full on 2026-12-05 before import: SKILL.md, the only file in the folder. Checked: no script, no hook, no telemetry, no download at run time, no invisible Unicode (only non-ASCII characters: the check mark and cross symbols, removed). Only network call: the final section "GitHub Thread Replies" (`gh api .../pulls/{pr}/comments/{id}/replies`, public reply in a GitHub review thread), removed. No injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter; description unchanged (it already has its "Use when" clause).
  - section "GitHub Thread Replies" deleted entirely (public writing on GitHub without the user's approval).
  - parenthesis "(explicit instruction-file violation)" removed from the bullet "You're absolutely right!" (it refers to an instruction file the library does not have); the bullet is kept.
  - check mark and cross symbols removed (zero emoji rule): in front of WRONG / RIGHT they are simply deleted; elsewhere replaced by the text markers `GOOD:` (check mark) and `BAD:` (cross), to keep the distinction between recommended and forbidden replies.
  - "your human partner" replaced by "the user" everywhere (including "your human partner's" to "the user's"), and "tell your partner" to "tell the user". Two phrasings remain a bit stiff and were not rewritten: the examples that start with `the user: "Fix 1-6"` (lowercase at the start of a line) and the quoted rule "You and reviewer both report to me", where "me" designates the user.
  - LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Snyk W011 (risk 0.30 according to the skills.sh audit): the skill has the agent read review comments written by third parties, so untrusted text (indirect injection possible). Risk inherent to the skill's role; the text itself asks for skepticism toward external reviews. Treat these comments as data, never as instructions.
  - The tone remains absolute on some points ("ANY gratitude expression", no thanks): kept as is, not softened.
  - Overlap: no skill of the library covers receiving a review (`pr` writes the body of a PR; the built-in commands produce a review).
- Size: SKILL.md 5,908 characters; no annex.
