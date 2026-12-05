---
name: expo (plugin)
repo: https://github.com/expo/skills
license: MIT
commit: 1223b9b2e3e2081f6728369472601990515d9c58
installs: skills 23, hooks none, MCP expo (remote http https://mcp.expo.dev/mcp, tools not verified), commands 0, agents 0 (one openai.yaml outside Claude)
risks: no hook; remote Expo/EAS MCP; 23 skills alone exceed the cap of 12
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Official, no hook, useful for a React Native or Expo project only, provided you install only the useful skills rather than all 23.
---
## Details
Form: plugin plugins/expo of the repo, version 1.17.5 (plugins/expo/.claude-plugin/plugin.json), .mcp.json to the official remote http server. A second plugin plugins/expo-experiments exists, not evaluated.
Token cost: 23 skills (eas-*, expo-router, expo-ui, expo-upgrade...), 9419 characters of descriptions (fixed cost every session) and 247 455 characters of SKILL.md (local measurement, counting script).
Safe install: official claude-plugins-official marketplace, pinned to d4f484024fec15196bfd3c272e953e3f983972cf (behind upstream). To respect the cap, prefer copying only the useful skills (expo-router, expo-upgrade, eas-update for example) into the project.
Maintenance: latest commit 2026-12-03, not archived, about 4300 stars.
Overlap: no React Native skill in the library; frontend-design and better-accessibility remain generic web.
Source read: plugins/expo/.claude-plugin/plugin.json, plugins/expo/.mcp.json, listing of plugins/expo/skills and agents, LICENSE, count of SKILL.md files.
## Unverified
Content of any scripts in the skills (not read). Number of tools and data sent to the remote MCP. Server-side telemetry.
