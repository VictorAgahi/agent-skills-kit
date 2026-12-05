---
name: context7
repo: https://github.com/upstash/context7
license: MIT
commit: 864b5aaa70c18658aa052de12e7d19ef9ba49cc4
installs: skills 0 (Claude plugin), hooks 0, MCP (context7, remote HTTP https://mcp.context7.com/mcp), commands 0, agents 0, binary none
risks: every query (library name and topic) goes to an Upstash third-party service; no hook; no call on every turn
verified: 2026-12-05
evidence: unverified
verdict: optional
why: up-to-date library documentation on demand, with no hook or local code, but queries go to a third-party service whose index is not in the repo.
---
## Details
Files read (gh api, commit of 2026-12-04, not archived, about 66 000 stars): plugins/claude/context7/.claude-plugin/plugin.json (v1.0.4, MIT), plugins/claude/context7/.mcp.json, repo file listing.

- The Claude plugin contains only two useful files: plugin.json and .mcp.json `{"type":"http","url":"https://mcp.context7.com/mcp?client=claude-code-plugin"}`. No hook, no skill, no command in plugins/claude/context7/.
- The repo also contains skills (skills/context7-mcp, find-docs, context7-cli) not included in the Claude plugin.
- No unversioned npx on the plugin side (remote server). Without an API key: rate limits on the service side (according to the docs, not verified).
- Fixed cost: MCP tool definitions loaded into context (size not measured); with Claude Code deferred tool search, this cost may be deferred (not verified here).

Overlap: built-in WebFetch and WebSearch, and the Claude Docs MCP server for Anthropic docs.
Claimed gains (fewer hallucinated APIs): vendor claim, not verified.

## Unverified
- Query retention policy on the Upstash side.
- Size of the tool definitions.
- Actual quality and freshness of the index.
