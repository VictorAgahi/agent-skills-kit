---
name: supabase-plugin
repo: https://github.com/supabase-community/supabase-plugin
license: none (MIT declared in plugin.json, no LICENSE file, GitHub API: none)
commit: 016bf5b36670f7ad189ca90223513bd10406392d
installs: skills 2, hooks none, MCP supabase (remote https://mcp.supabase.com/mcp, OAuth), commands 0, agents 0
risks: MCP without read_only or project_ref: access to the whole account, execute_sql and apply_migration with write access, possibly a production database
verified: 2026-12-05
evidence: vendor claim
verdict: avoid
why: Unscoped MCP URL (neither read_only nor project_ref: write access to the whole account) and a skill already in the library; configure the official MCP yourself in read-only mode. License declared in plugin.json only.
---
## Details
The official Anthropic marketplace pins 2c6d02d4565babe784103ee4d446a93ae9b24151 (not read); entry written against HEAD (latest commit 2026-10-16).
.mcp.json (agents/claude/.mcp.json): type http, url https://mcp.supabase.com/mcp, headers X-Source-Name and X-Source-Version only; neither `read_only=true` nor `project_ref`.
Server tools: 41 tool names counted by regex in supabase-community/supabase-mcp (commit 627ee4968208b9ee8c4f3b23292b09e2c463d036, Apache-2.0), including create_project, pause_project, delete_branch, apply_migration, execute_sql, deploy_edge_function, create_edge_function_secret; what the hosted server exposes by default is not verified (local measurement on the source, not on the server).
Skills: supabase (14 307 characters) and supabase-postgres-best-practices (3 231); frontmatter 2 319 characters (upper bound, local measurement). supabase-postgres-best-practices duplicates the library.
Recommended alternative: add the official MCP yourself with `https://mcp.supabase.com/mcp?project_ref=<ref>&read_only=true&features=database,docs` (form given by the supabase-mcp README), on a dev project.
Source read: .claude-plugin/plugin.json, agents/claude/.mcp.json, git ls-files listing (no hooks.json, no LICENSE), SKILL.md (size), supabase-mcp/README.md (options) and src/tools/*.ts (grep).
## Unverified
Exact scope of the OAuth tokens granted. Number of tools exposed by default by the hosted server.
