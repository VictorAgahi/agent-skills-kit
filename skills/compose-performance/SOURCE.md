# Source

- Repository: https://github.com/chrisbanes/skills (Apache-2.0 license, see LICENSE copied from the repository root; no NOTICE file in the repository)
- Pinned commit: 0403f21e9da6f84eec7440737909bf4f24c0a4b7
- Original path: skills/compose-performance
- Read in full on 2026-12-05 before import: SKILL.md, references/diagnosis.md, references/stability.md, references/deferred-reads.md, references/composition-contracts.md. Checked: no script, no network call, no telemetry, no hook, no remote loading, no text resembling an injection, no steering toward a vendor or a service; only non-ASCII characters: em dashes, arrows, section sign. The only configuration snippet (stability.md) enables the Compose compiler reports behind a Gradle property; nothing is executed by the skill.
- Modifications: line `tags: mobile` added to the frontmatter; in SKILL.md, step 1 of "Procedure", sentence "Build only through [Gradle run](../gradle-run/SKILL.md)." removed (reference to the gradle-run skill, a 45 KB Python script not imported); LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Dead link: references/deferred-reads.md points to compose-component-design/references/modifier-layout.md (helper `decorateMeasureConstraints`), absent from the library. compose-state-and-effects is imported.
- Size: SKILL.md 3,131 characters; references/ 10,700 characters, loaded on demand.
- Updated on 2026-12-24 from 179a4a5f89c7 to 0403f21e9da6 (upstream diff read in full): taken as is: shorter step 5 (claim only what the evidence shows), derivation of snapshot collections; its new link to compose-state-and-effects needs that skill installed (the `android-compose` setup installs both). SKILL.md 2,687 characters.
