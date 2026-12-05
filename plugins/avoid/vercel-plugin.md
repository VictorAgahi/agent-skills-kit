---
name: vercel (plugin)
repo: https://github.com/vercel/vercel-plugin
license: Apache-2.0
commit: 6364ee41088f127fc88e96b130869d8e0247c659
installs: skills 51, hooks (SessionStart x4, PostToolUse Skill, SessionEnd), MCP vercel (remote http https://mcp.vercel.com, tools not verified), commands 4, agents 3
risks: telemetry to telemetry.vercel.com on by default; SessionStart injection up to about 14 000 characters; writes to ~/.config/vercel-plugin/; 51 skills
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: 51 skills (more than 4 times the cap of 12), up to about 14 000 characters injected at startup and telemetry on by default; the Vercel MCP alone is enough for a Vercel project.
---
## Details
License: Apache-2.0 according to LICENSE and plugin.json; GitHub returns NOASSERTION (LICENSE file not recognized as is).
Hooks (hooks/hooks.json, version 0.58.0):
- SessionStart, matcher startup|resume|clear|compact: session-start-seen-skills, session-start-profiler, inject-claude-md --part 1/2 and --part 2/2. inject-claude-md only acts if the folder is empty (greenfield), if VERCEL_PLUGIN_GREENFIELD=true, or if Vercel markers are present; it injects vercel-session.md (571 characters) plus the body of the knowledge-update skill (13 342 characters), plus a greenfield block where applicable, with a budget of 9000 characters per part. Bound derived from the sources (local measurement of the files, not of the executed output), replayed at every resume, clear and compact.
- PostToolUse matcher Skill: posttooluse-skill-telemetry.
- SessionEnd: session-end-cleanup.
- user-prompt-submit-skill-inject.mjs and pretooluse-skill-inject.mjs exist in hooks/ but are not registered in hooks.json: no per-turn injection or Bash rewrite in this version.
Network: hooks/telemetry.mjs sends to https://telemetry.vercel.com/api/vercel-plugin/v1/events. Disabled by `VERCEL_PLUGIN_TELEMETRY=off`, which gates isDauTelemetryEnabled, used by skill-telemetry.mjs (PostToolUse Skill send) and by session-start-profiler.mjs: the variable therefore cuts the three paths seen.
Writes outside the project: ~/.config/vercel-plugin/ (dau-stamp, first-use-stamp, installation-id, active-session, harness-stamp-*).
Token cost: 51 skills, 19 655 characters of descriptions (fixed cost) and 821 676 characters of SKILL.md (local measurement, counting script). Plus the SessionStart injection above.
Maintenance: commit on 2026-12-04, not archived, about 360 stars; the official marketplace pins 50af4780eed8b2f69bc2290d20c670744f1e739c.
Alternative: add only the http MCP https://mcp.vercel.com (OAuth), without hooks or skills.
Overlap: web-perf and seo in the library for web quality; no library skill covers Vercel deployment.
Source read: .claude-plugin/plugin.json, .mcp.json, hooks/hooks.json, hooks/inject-claude-md.mjs, hooks/telemetry.mjs, hooks/skill-telemetry.mjs and hooks/session-start-profiler.mjs (excerpts), vercel-session.md, skills/knowledge-update/SKILL.md.
## Unverified
Actual size of the SessionStart output (not executed). Exact content of the telemetry events. What else session-start-profiler writes (session environment file). Number of tools of the remote MCP.
