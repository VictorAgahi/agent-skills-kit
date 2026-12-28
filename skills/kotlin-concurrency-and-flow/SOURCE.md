# Source

- Repository: https://github.com/chrisbanes/skills (Apache-2.0 license, see LICENSE copied from the repository root; no NOTICE file in the repository)
- Pinned commit: 0403f21e9da6f84eec7440737909bf4f24c0a4b7
- Original path: skills/kotlin-concurrency-and-flow
- Read in full on 2026-12-05 before import: SKILL.md, references/structured-concurrency.md, references/flow-state-events.md. Checked: no script, no network call, no telemetry, no hook, no remote loading, no text resembling an injection, no steering toward a vendor or a service; only non-ASCII characters: em dashes.
- Modifications: line `tags: mobile` added to the frontmatter; row "Running Gradle to validate a change" of the "Topic router" table removed (it pointed to the gradle-run skill, a 45 KB Python script not imported, with the instruction "never raw ./gradlew"); LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Dead link: references/flow-state-events.md points to kotlin-control-flow, absent from the library. compose-state-and-effects is imported.
  - Android-oriented (ViewModel, viewModelScope, ContentProvider), but the scope and cancellation rules apply to any Kotlin code.
- Size: SKILL.md 3,072 characters; references/ 10,705 characters, loaded on demand.
- Updated on 2026-12-24 from 179a4a5f89c7 to 0403f21e9da6 (upstream diff read in full): reviewed, not taken: upstream removed the rule on a one-consumer navigation handoff, kept here because it is a real rule. SKILL.md 3,072 characters.
