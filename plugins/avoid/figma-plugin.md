---
name: figma (plugin)
repo: https://github.com/figma/mcp-server-guide
license: none
commit: 32148902b8b40873145127839ed5bd8df8d48e4f
installs: skills 18, hooks none, MCP figma (remote http https://mcp.figma.com/mcp, number of tools not verified for this form), commands 0, agents 0
risks: no license in the repo; remote server (design data sent to Figma, inherent); 18 skills alone exceed the cap of 12
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: No license and a duplicate: the official Figma MCP server plugs in on its own (or as a claude.ai connector), the plugin only adds 18 heavy skills.
---
## Details
Form: plugin version 2.2.257 (.claude-plugin/plugin.json), .mcp.json points to the official remote http server with an X-Figma-Plugin-Bundle header. No hook.
License: no LICENSE file in the clone, no license field in plugin.json, server.json, .claude-plugin/plugin.json nor in the SKILL.md frontmatters; GitHub detects no license (local measurement). Exclusion criterion of the grid.
Token cost: 18 skills, 7791 characters of descriptions (fixed cost every session) and 277 745 characters of SKILL.md in total (local measurement, counting script). The official marketplace pins 43a06ff1738935ad5c3d9b0437b5373aaf45cdc3, behind upstream.
Alternative: the claude.ai Figma connector (active on the measurement machine) (52 mcp__claude_ai_Figma__* tools in the deferred tool list, local measurement) itself serves the skills figma-use, figma-design-to-code etc. as skill://figma/... resources on demand, without loading them permanently (according to the server instructions). For another machine: add only the http MCP `https://mcp.figma.com/mcp`.
Maintenance: commit on 2026-12-03, not archived, about 2300 stars.
Overlap: frontend-design and web-design-guidelines in the library cover design in code; nothing covers access to Figma files, which only the MCP provides.
Source read: .mcp.json, .claude-plugin/plugin.json, skills/ listing, search for LICEN* and license fields.
## Unverified
Number of tools exposed by the MCP when installed by this plugin (the claude.ai connector may differ). Figma terms of use that could stand in for a license.
