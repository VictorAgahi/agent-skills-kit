# Source

- Repository: https://github.com/uw-loci/agent-skills (MIT license, see LICENSE; copyright (c) 2026 Lauren Tan)
- Pinned commit: 7864936b6e7a64d8ed2886c808cc1cce15bc65bb
- Original path: skills/maintain-verification-skill (last commit on this folder: 2026-12-03)
- Read in full on 2026-12-08 before import: SKILL.md, the only file in the folder. Checked: no script, no hook, no telemetry, no download at run time, no injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter. User-invoked upstream (`disable-model-invocation: true`): not routable, no "Use when" clause needed.
  - step 1: check for a pointer in `AGENTS.md`/`CLAUDE.md`, not for a uw-loci link.
  - step 2: the `develop-config.md` subagent policy (file absent from this library) replaced by a sequential scan; read-only subagents only on the user's request (README: no multi-agent by default).
  - LICENSE from the repository root added. Everything else is identical to the source.
- Size: SKILL.md 5,866 characters.
- Updated on 2026-12-24 from dc3a188444ac to 7864936b6e7a (upstream diff read in full): reviewed, not taken: upstream relaxes a check on a link to its own kit, which this copy never had. SKILL.md 5,866 characters.
