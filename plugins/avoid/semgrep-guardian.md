---
name: semgrep-guardian
repo: https://github.com/semgrep/mcp-marketplace
license: proprietary (Semgrep, All rights reserved, refers to the terms of service)
commit: 5157454928232cebb4a9af69d6b422d6b30e67c2
installs: skills 6, hooks (PreToolUse and PostToolUse Write|Edit|Bash, SessionStart x3, Stop x3, SessionEnd), MCP guardian (local binary), precompiled binaries of 6 to 7 MB
risks: opaque binary on PreToolUse Bash, content of modified files sent to scanner.semgrep.ai, telemetry on by default, binary self-update at startup
verified: 2026-12-05
evidence: vendor claim
verdict: avoid
why: Closed binary hooked on every Write/Edit/Bash and every Stop, which sends code to a remote service with telemetry on by default; a second, non-auditable PreToolUse Bash hook next to RTK.
---
## Details
Version 2.10.94. The official Anthropic marketplace pins b58f407c6ac0f5fe47dee8301602f2e290a8ecfb (not read); entry written against HEAD.
hooks.json: PreToolUse and PostToolUse (async) on Write|Edit|Bash|PowerShell|apply_patch; SessionStart SessionStatus, SessionStart async, Update async (download from semgrep.dev/dist/guardian, signature verified according to PRIVACY.md); synchronous Stop (35 s), StopRewake and ShadowReview async with asyncRewake (up to 980 s); SessionEnd. All run scripts/hook -> precompiled Go binary.
Network (PRIVACY.md): scanner.semgrep.ai receives the content of scanned files and their previous version, plus lockfiles; telemetry.semgrep.dev receives traces and metrics (opt-out: telemetry: false in ~/.semgrep/guardian.yml or DO_NOT_TRACK). Writes outside the project: ~/.semgrep/.
Fixed cost: frontmatter of the 6 skills 3 185 characters (upper bound, local measurement); per-turn injection not measured (binary output).
Alternative: the semgrep/mcp server (MIT) has been archived since 2025-10-28; for local use, the semgrep CLI with --metrics=off and the trailofbits static-analysis plugin are enough.
Source read: plugin/.claude-plugin/plugin.json, plugin/.mcp.json, plugin/hooks/hooks.json, plugin/scripts/hook.sh, plugin/LICENSE, plugin/PRIVACY.md, strings of the darwin-arm64 binary (URLs).
## Unverified
Whether the PreToolUse Bash hook returns an updatedInput (closed binary; no updatedInput string found by strings, which proves nothing). Size of what is injected at Stop. Number of MCP tools exposed by guardian.
