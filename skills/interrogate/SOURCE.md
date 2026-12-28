# Source

- Repository: https://github.com/uw-loci/agent-skills (MIT license, see LICENSE; copyright (c) 2026 Lauren Tan)
- Pinned commit: dc3a188444ac32fa60eb796af89082b81475646c
- Original path: skills/interrogate (last commit on this folder: 2026-12-03)
- Read in full on 2026-12-08 before import: SKILL.md, the only file in the folder. The upstream `develop/references/config-and-subagents.md` it links to was not imported and is no longer referenced. Checked: no script, no hook, no telemetry, no download at run time, no injection text.
- Modifications:
  - line `tags: general, process` added to the frontmatter. User-invoked upstream (`disable-model-invocation: true`): not routable, no "Use when" clause needed.
  - fan-out: 1 adversary by default, N subagents only when the user asks (was `parallel_subagents`, default 2, from `develop-config.md`); description adjusted to match.
  - links to `in-your-own-words`, `prove-it-works`, `verify-against-ground-truth`, `separate-before-serializing-shared-state` (not in this library) replaced by one inline sentence each; `/audit-comments` pointer and the model-fallback output removed.
  - LICENSE from the repository root added. Everything else is identical to the source.
  - 2026-12-24: section "After the fixes" (one resumed pass on the delta, two rounds at most) and the "Unstated" output line written here. Reasons and evidence: docs/software-factory-2026-12-24.md, section 4.
- Size: SKILL.md 3,951 characters (3,332 at import).
