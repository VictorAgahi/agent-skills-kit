---
name: claude-hud
repo: https://github.com/jarrodwatts/claude-hud
license: MIT
commit: 9ad5b4eff0bd0192ce005b60618a9b9555da2a0f
installs: skills 1 (hud, 2 498 bytes), hooks 0, MCP 0, commands 0, agents 0, binary none (Node scripts for the status bar)
risks: writes statusLine into the user settings.json at install time (backup first), reads ~/.claude.json (OAuth account) to display the plan, no network found in the files read
verified: 2026-12-05
evidence: unverified
verdict: optional
why: status bar with no hook or context injection that shows context, tools and cost live, useful if you want that display, but overlapping with /context, /cost and a custom statusLine.
---
## Details
Files read (gh api, commit of 2026-12-05, not archived, about 29 000 stars): .claude-plugin/plugin.json (v0.20.0, MIT), install.mjs, hud.mjs, collector.mjs (grep), src/auth.ts, src/external-usage.ts (headers), file listing.

- No hooks.json, .mcp.json or commands folder in the tree: nothing is injected into the model context; only the `hud` skill (2 498 bytes) is routable.
- install.mjs: "Plugins can't set statusLine themselves, so this writes the user's settings.json"; refuses to overwrite an existing statusLine without `--replace` (backs up first). Expect a conflict if a statusLine is already in use.
- collector.mjs writes snapshots in mode 0600 in the HUD config folder; src/auth.ts reads the oauthAccount block of ~/.claude.json (display of the plan and, optionally, the email).
- Grep for URLs and fetch in auth.ts, external-usage.ts, collector.mjs, hud.mjs, install.mjs: only one github.com URL used as a display link; no network call found.
- CLAUDE_HUD_DISABLE=1 hides the HUD for a session.

Token cost: zero on the model side (the statusLine does not enter the context); CPU cost at each refresh, not measured.
Overlap: built-in /context, /cost, /usage; ccusage statusline.

## Unverified
- Absence of network in all of src/ (only the files cited were scanned).
- Accuracy of the displayed cost (src/cost.ts, src/daily-cost.ts not reread).
