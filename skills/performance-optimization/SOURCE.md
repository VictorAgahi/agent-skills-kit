# Source

- Repository: https://github.com/addyosmani/agent-skills (MIT license, see LICENSE)
- Pinned commit: 57d90c8b288b6d87787e6451f24af6e095ef4488
- Original path: skills/performance-optimization
- Read in full on 2026-12-05 before import (SKILL.md, references/optimization-patterns.md, references/shared/performance-checklist.md, long lines included): no script, no hook, no telemetry, no injection text, no emoji or invisible Unicode. Note: the skill suggests to the agent `npx` commands that download and run an npm package (`npx bundlesize`, `npx --package=@lhci/cli lhci autorun` in SKILL.md; `npx lighthouse`, `npx webpack-bundle-analyzer`, `npx vite-bundle-visualizer`, `npx bundlesize` in the checklist): kept, to run only in a project that already uses them or after approval. Snyk audit W013 "modify system services" (risk 0.10) judged a false positive: index creation and CI gate described, nothing irreversible launched by the skill. One documentation link to developer.chrome.com (CrUX Vis), no network call at run time.
- Modifications: tags line added to the frontmatter; LICENSE copied from the repository root. Nothing else: frontend half (Core Web Vitals, images, bundle, React) kept, hence the frontend tag; no reference to an absent skill. Original description kept (414 characters, above the 300 target, under 1,024).
- Size: SKILL.md of 16,747 characters; folder of 40,737 characters (LICENSE included, SOURCE.md excluded).
