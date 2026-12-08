# Source

- Repository: https://github.com/uw-loci/agent-skills (MIT license, see LICENSE; copyright (c) 2026 Lauren Tan)
- Pinned commit: dc3a188444ac32fa60eb796af89082b81475646c
- Original path: skills/create-verification-skill (last commit on this folder: 2026-12-03)
- Read in full on 2026-12-08 before import: SKILL.md and the three files of references/feature-map-example/ (fictional sample app). Checked: no script, no hook, no telemetry, no download at run time, no injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter. User-invoked upstream (`disable-model-invocation: true`): not routable, no "Use when" clause needed.
  - target folder: `.claude/skills/` by default instead of the list of other assistants' folders.
  - step 5 rewritten: propose one line for `AGENTS.md` with the user's approval (rule of skill `learn`), instead of editing it with a link to uw-loci and to `/develop` (not in this library); states that the generated skill is model-written, reviewed by the user, and routable (one of the 12 slots).
  - LICENSE from the repository root added. Everything else is identical to the source.
- Size: SKILL.md 7,486 characters.
