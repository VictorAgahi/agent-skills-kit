---
name: wshobson-agents
repo: https://github.com/wshobson/agents
license: MIT
commit: e66c24f24d475dff3d34cc3042038b4003ced44e
installs: marketplace of 91 plugins (199 agents, 185 skills, 103 commands in total); hooks only in 2 plugins (protect-mcp, review-agent-governance: PreToolUse and PostToolUse matcher .*); MCP 0 found; binary none
risks: depends on the chosen plugin; the two plugins with hooks run on every tool call and launch `npx protect-mcp@0.32.5` (pinned version); the rest is Markdown
verified: 2026-12-05
evidence: unverified
verdict: optional
why: catalogue to pick a specific plugin from (agents and skills in Markdown, no hook for 89 out of 91), but installing it in bulk or in large bundles would quickly exceed the skill cap and duplicate the library.
---
## Details
Files read (gh api, commit of 2026-12-02, not archived, about 43 000 stars): .claude-plugin/marketplace.json (name "claude-code-workflows", v1.7.1), plugins/protect-mcp/hooks/hooks.json, plugins/protect-mcp/hooks/evaluate.sh, full tree with counts.

- Count over the tree: 91 plugin.json under plugins/, 199 agent files, 185 SKILL.md, 103 commands.
- Only protect-mcp and review-agent-governance have hooks: PreToolUse ".*" -> evaluate.sh (Cedar policy, `npx protect-mcp@0.32.5 evaluate`, deny on failure: fail-closed only if a policy exists), PostToolUse ".*" -> sign.sh (signing of calls). Cost: one npx process per tool call, not measured. Does not rewrite Bash.
- 2 plugins have an external source in marketplace.json (non-local "source" object), not audited.
- Quality varies from one plugin to another: not evaluated plugin by plugin.

Overlap: many general-purpose agents (review, debugging, architecture) duplicating the built-in /review, /code-review, /security-review and the library skills.

## Unverified
- Content and quality of the 91 plugins individually.
- The 2 plugins with an external source.
- sign.sh known only by its size (3 458 bytes).
