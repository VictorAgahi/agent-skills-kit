---
name: modern-web-guidance
repo: https://github.com/GoogleChrome/modern-web-guidance
license: Apache-2.0
commit: 9eb7c2884b645e85d6da1731fcaa96f5146f01a6
installs: skills 2, hooks none, MCP none, commands 0, agents 0
risks: no hook, no network, no writes; text only
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Light (2 skills, 1743 characters of descriptions) and published by Google Chrome, but overlaps web-perf, seo and better-accessibility with no demonstrated benefit.
---
## Details
Found in the official claude-plugins-official marketplace (pinned to the same commit as upstream, 9eb7c288..., 2026-11-30). Version 1.0.3.
Skills: modern-web-guidance (up-to-date web guides, including WebMCP) and chrome-extensions (Manifest V3, Chrome Web Store).
Token cost: 1743 characters of descriptions (fixed cost), 35 147 characters of SKILL.md (local measurement, counting script); the guides in references/ are only loaded on demand.
Maintenance: not archived, about 29 000 stars.
Overlap: strong with web-perf, seo and better-accessibility in the library for general web practices. Own contribution: chrome-extensions, and guides on recent platform APIs.
Source read: .claude-plugin/plugin.json, skills/ listing, frontmatters, search for hooks and .mcp.json (absent).
## Unverified
Actual quality and freshness of the guides compared with the existing skills; no comparative test.
