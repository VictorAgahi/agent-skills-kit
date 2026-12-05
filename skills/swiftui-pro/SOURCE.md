# Source

- Repository: https://github.com/twostraws/SwiftUI-Agent-Skill (MIT license, see LICENSE; copyright 2026 Paul Hudson)
- Pinned commit: f2920b63995263f57b3e198674e89a602efba6d2
- Original path: swiftui-pro (version 2.0.0 in the frontmatter)
- Read in full on 2026-12-05 before import: SKILL.md, the 12 files of references/ (accessibility, api, data, design, hygiene, localization, navigation, performance, performance-plus, resizability, swift, views), agents/openai.yaml and assets/swiftui-pro-icon.svg (vector icon with no script or external link); assets/swiftui-pro-icon.png not opened (binary, not copied). Checked: no script, no network call, no telemetry, no hook, no remote loading, no text resembling an injection. Non-ASCII characters: dashes, typographic quotes, a few non-breaking spaces (references/performance.md, references/data.md), no invisible Unicode. Steering: three references to other skills by the author (see Modifications).
- Modifications: line `tags: mobile` added to the frontmatter; in SKILL.md, a "Library note" added at the top of "Core Instructions" to date the version claims (iOS 27, Xcode 27.1, Swift 6.4, iPhone Duo); removed the three references to the author's other skills: references/swift.md (final sentence "Swift Concurrency Pro agent skill"), references/views.md (second sentence of the bullet on view models, "Swift Testing Pro agent skill"), references/data.md (sentence "SwiftData Pro agent skill" of the SwiftData section); agents/openai.yaml (config of another tool) and assets/ (icons) not copied. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Dated claims not verified by the importer: iOS 27 targeted by default, Xcode 27.1 and 27.2, Swift 6.4, a foldable iPhone named "iPhone Duo" and its APIs (reservedRegions, ArrangementView, toolbarVerticalEdge...). Recheck at each Apple release.
  - references/hygiene.md advises, if the Xcode MCP is configured, to prefer its tools (RenderPreview, DocumentationSearch). Apple tool, conditional, kept as is.
  - Strong positions of the author (one type per file, never GCD, avoid UIKit): to weigh against the project's conventions.
- Size: SKILL.md 6,271 characters; references/ 61,781 characters, loaded on demand (SKILL.md asks to load only the useful files for a partial review).
