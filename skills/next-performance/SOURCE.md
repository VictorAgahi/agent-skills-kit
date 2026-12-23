# Source

- Repository: https://github.com/vercel/next.js (MIT license, file license.md at the repository root, copied here as LICENSE; copyright 2025 Vercel, Inc.; official skill of the Next.js team)
- Pinned commit: f4e2a0146342763467ae273d4413cf6896e30f71
- Original path: skills/next-performance
- Read in full on 2026-12-05 before import: SKILL.md, the only file in the folder. Checked: no script, no hook, no telemetry, no invisible Unicode, no instruction-override text. Execution: the skill has the agent run the local command `next experimental-request-insights list` / `get` on the running development server, and asks for approval before adding `experimental.requestInsights: true` to `next.config` and then restarting the server. Vendor steering found then removed: installation of another Vercel skill with `npx skills add` (download and execution of an npm package).
- Modifications: line `tags: frontend` added to the frontmatter; folded description (YAML `>` block over 4 lines) put back on a single quoted line, text unchanged (the frontmatter reader of skills.py only reads the first line); in "Route the bottleneck", bullet "Browser", the sentence "If unavailable, ask before installing it:" and the block `npx skills add vercel/next.js --skill next-bundle-optimizer` are replaced by "if it is available."; LICENSE added from license.md at the repository root. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Points to the skill `next-bundle-optimizer`, absent from the library: without it, measure client JavaScript with the browser tools.
  - The description is directive ("load as the first step, before measuring anything yourself"): broad triggering on any slowness of a Next.js app, kept as is (only the install line had to change).
  - By default the skill diagnoses and only modifies code on explicit request.
- Size: SKILL.md 1,511 characters; no annex.
- Updated on 2026-12-24 from 51b0760161fe to f4e2a0146342 (upstream diff read in full): taken as is: `--json` output and the `get <request-id>` form of the request-insights commands, when to pass `--url`. SKILL.md 1,875 characters.
