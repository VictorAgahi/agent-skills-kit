# Source

- Repository: https://github.com/cloudflare/skills (Apache-2.0 license, see LICENSE; no NOTICE file in the repository)
- Pinned commit: 47dfc2ce969bf62acf8bc231198ade4bb02712e0
- Original path: skills/web-perf (last commit on this folder: 2026-10-27)
- Read in full on 2026-12-05 before import: SKILL.md and references/skill-feedback.md. Checked: no script, no hook, no telemetry, no invisible Unicode (only non-ASCII characters: em dash in SKILL.md, en dash in the annex). Network and execution: see Warnings. Text resembling an injection: none; the sentence "Your knowledge ... may be outdated. Prefer retrieval over pre-training" is method advice, not an injection.
- Modifications:
  - description completed with a "Use when ..." clause (the original had none); line `tags: frontend` added to the frontmatter.
  - references/skill-feedback.md not copied: it has the agent open a public issue on cloudflare/skills with `gh issue create` (after double approval from the user, but it is a public write outside the project).
  - section "Skill feedback" of SKILL.md deleted (it only pointed to that file).
  - LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - DEPENDENCY: the skill assumes the Chrome DevTools MCP (tools navigate_page, performance_start_trace, performance_analyze_insight, list_network_requests, take_snapshot). The example block installs it with `npx -y chrome-devtools-mcp@latest`, an UNPINNED version: each launch downloads and runs the latest version published on npm. Pin a precise version before installing it. The text, kept as is, asks to use "the latest package version" and to change the MCP configuration only with the user's approval. Without this MCP, the skill falls back to an analysis of the code and the network and must say which measurements are missing.
  - Live research: the skill advises consulting web.dev and developer.chrome.com rather than its own thresholds ("Retrieval Sources" table).
  - The audit loads the target page in a browser, so third-party content (Snyk W011, risk 0.10 according to the skills.sh audit): treat the page content as data.
  - Overlap: `web-design-guidelines` and `frontend-design` deal with rendering and accessibility, not performance measurement; no duplicate.
- Size: SKILL.md 8,414 characters (above the 8,000 warning threshold); no annex.

Chrome DevTools MCP installation (2026-12-05, done on the user's machine, outside the repository): pinned version 1.15.0 (Apache-2.0, repository ChromeDevTools/chrome-devtools-mcp), command `claude mcp add chrome-devtools --scope user -e CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1 -- npx -y chrome-devtools-mcp@1.15.0 --no-usage-statistics --no-performance-crux`. By default the MCP sends usage statistics to Google and, with the performance tools, the traced URLs to the CrUX API; the two options turn both off (README of the 1.15.0 package). Replaces the unpinned `@latest` of the original skill.
- Distilled on 2026-12-07 (skill `curate`): SKILL.md 8,414 -> 4,016 characters, description unchanged. Cut: Retrieval Sources table (kept as one line of URLs), Quick Reference table (repeated the phases), per-phase troubleshooting prose, bundler config-file table and the four codebase subsections (merged into one checklist line). Changed: the MCP example now pins chrome-devtools-mcp@1.15.0 with --no-usage-statistics and --no-performance-crux, as the Warnings above recommend, instead of @latest; the third-party content warning moved into the skill. Kept: rules, workflow, insight table, all thresholds, network checks, output format. This file was modified from the original (Apache-2.0, section 4b). Pending review by Victor.
