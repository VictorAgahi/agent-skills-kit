# Source

- Repository: https://github.com/sveltejs/ai-tools (MIT license, see LICENSE; copyright 2026 Svelte Contributors; official skill of the Svelte team)
- Pinned commit: 5c3ad9bac30f332e3e539d0a36a2c7822c44def2
- Original path: tools/skills/svelte-core-bestpractices (identical copy published in plugins/claude/)
- Read in full on 2026-12-05 before import: SKILL.md and the 9 files of references/ (attach, await-expressions, bind, each, hydratable, inspect, render, snippet, svelte-reactivity), which are excerpts from the Svelte documentation. Checked: no script, no hook, no telemetry, no download piped to a shell, no instruction-override text, no steering toward a product or a service. Network: only links to svelte.dev (llms.txt files of the docs) and MDN, to read as needed; the examples import tippy.js and `my-database-library` for illustration.
- Modifications: line `tags: frontend` added to the frontmatter; in the description, "Load this skill whenever in a Svelte project" becomes "Use when in a Svelte project" (usage clause required by test_skills.py); LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - references/snippet.md contains an emoji (rocket) in a code example of the Svelte docs, kept as is to stay faithful to the source.
  - Svelte 5 only (runes). `await` in components and `hydratable` require the `experimental.async` option; references/attach.md contains truncated sentences ("(demo:") inherited from the docs, harmless.
  - The repository also offers `svelte-code-writer`, which drives the Svelte MCP: not imported.
- Size: SKILL.md 7,628 characters; references/ 30,593 characters (9 files), loaded on demand.

Additional modification (2026-12-05, zero emoji rule): green check mark replaced by GOOD, red cross by BAD, rocket by Go, plain check mark by OK in: references/snippet.md.
