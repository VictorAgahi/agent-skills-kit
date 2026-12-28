# Source

- Repository: https://github.com/uw-loci/agent-skills (MIT license, see LICENSE; copyright (c) 2026 Lauren Tan)
- Pinned commit: 7864936b6e7a64d8ed2886c808cc1cce15bc65bb
- Original path: skills/create-verification-skill (last commit on this folder: 2026-12-03)
- Read in full on 2026-12-08 before import: SKILL.md and the three files of references/feature-map-example/ (fictional sample app). Checked: no script, no hook, no telemetry, no download at run time, no injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter. User-invoked upstream (`disable-model-invocation: true`): not routable, no "Use when" clause needed.
  - target folder: `.claude/skills/` by default instead of the list of other assistants' folders.
  - step 5 rewritten: propose one line for `AGENTS.md` with the user's approval (rule of skill `learn`), instead of editing it with a link to uw-loci and to `/develop` (not in this library); states that the generated skill is model-written, reviewed by the user, and routable (one of the 12 slots).
  - LICENSE from the repository root added. Everything else is identical to the source.
- Size: SKILL.md 7,486 characters.
- Updated on 2026-12-24 from dc3a188444ac to 7864936b6e7a (upstream diff read in full): reviewed, not taken: upstream now asks before editing AGENTS.md, this copy already does. SKILL.md 7,486 characters.
