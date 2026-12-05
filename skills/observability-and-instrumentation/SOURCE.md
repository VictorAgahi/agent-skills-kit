# Source

- Repository: https://github.com/addyosmani/agent-skills (MIT license, see LICENSE)
- Pinned commit: 57d90c8b288b6d87787e6451f24af6e095ef4488
- Original path: skills/observability-and-instrumentation
- Read in full on 2026-12-05 before import (SKILL.md, references/shared/observability-checklist.md): no script, no hook, no telemetry, no network call or download at run time, no injection text, no emoji or invisible Unicode. TypeScript examples only (pino, prom-client, OpenTelemetry), to be written by the agent into the project, never executed by the skill.
- Modifications: tags line added to the frontmatter; references to absent skills remapped or removed: `debugging-and-error-recovery` replaced by `diagnosing-bugs` (SKILL.md, NOT for section), `security-and-hardening` replaced by `secrets-hygiene` (SKILL.md section 3 and checklist, Structured Logging section), bullet "Launch-day monitoring ... `shipping-and-launch`" removed from the NOT for section and last sentence of the checklist that pointed to `shipping-and-launch` removed (no equivalent in the library); the reference to `performance-optimization` is kept (imported at the same time); LICENSE copied from the repository root. Original description kept (307 characters, says what and when).
- Size: SKILL.md of 13,742 characters; folder of 19,812 characters (LICENSE included, SOURCE.md excluded).
