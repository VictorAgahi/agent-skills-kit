---
name: cloudflare
repo: https://github.com/cloudflare/skills
license: Apache-2.0
commit: 47dfc2ce969bf62acf8bc231198ade4bb02712e0
installs: skills 24, hooks none, MCP cloudflare (remote https://mcp.cloudflare.com/mcp, OAuth), commands 0, agents 0
risks: 24 routable skills (twice the cap of 12), remote MCP that can act on the Cloudflare account depending on OAuth permissions
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Good vendor content with no hook, but the plugin pushes 24 skills including cloudflare-one, already in the library; keep importing skill by skill and plug the MCP in separately if needed.
---
## Details
The official Anthropic marketplace pins cbf893b954222276bf1af57e5f2337923 (truncated in the output read, not read); entry written against HEAD (2026-12-02), not archived, 3 602 stars.
Skills: 24 (workers, durable-objects, wrangler, agents-sdk, cloudflare-one, web-perf...), SKILL.md 231 162 characters, frontmatter 6 243 characters (upper bound, local measurement), about 1 600 fixed tokens (estimate chars/4).
MCP: .mcp.json type http, url https://mcp.cloudflare.com/mcp, OAuth authentication on first call.
Overlap: cloudflare-one (same repo) already present in the library, with tunnel and waf; web-perf has the same name as a library skill (source to compare).
Safe use: test Cloudflare account, OAuth with minimal permissions; or skills alone without the MCP.
Source read: .claude-plugin/plugin.json, .mcp.json, git ls-files (no hooks.json), skills/ listing, SKILL.md (size).
## Unverified
Number of tools exposed by the remote MCP and OAuth scope. Whether web-perf in this repo and the one in the library have the same source.
