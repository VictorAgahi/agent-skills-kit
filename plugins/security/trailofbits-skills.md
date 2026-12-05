---
name: trailofbits-skills
repo: https://github.com/trailofbits/skills
license: CC-BY-SA-4.0
commit: 149d7b21f4067765b82e67029730b42d228ef4b4
installs: marketplace of 47 plugins; per chosen plugin: skills 1 to 3, no hook or MCP for static-analysis, differential-review, sharp-edges, supply-chain-risk-auditor
risks: plugins to be chosen one by one; gh-cli and modern-python set PATH shims and a PreToolUse Bash hook, fp-check a prompt (LLM) hook at every Stop, zeroize-audit runs uvx from git without a version
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Good audit content with no hook in the targeted plugins, but the marketplace mixes in plugins with intrusive hooks: install one by one, never in bulk.
---
## Details
Plugins worth it (no hook, no MCP, read):
- static-analysis: 3 skills (semgrep, codeql, sarif-parsing), 51 123 characters of SKILL.md loaded on demand, frontmatter 2 185 characters (upper bound, local measurement). The semgrep commands in the skills pass `--metrics=off` (grep in the repo).
- differential-review: 1 skill, 7 339 characters, frontmatter 559 (local measurement), plus a command and an agent.
- supply-chain-risk-auditor: 1 skill, 6 963 characters, frontmatter 455 (local measurement). sharp-edges (11 812 / 439) and insecure-defaults (commands only, 0 skill) as second choices.

Do not install:
- gh-cli: SessionStart sets PATH shims (gh) via CLAUDE_ENV_FILE, PreToolUse on WebFetch/MCP fetch and on Bash (intercept-github-curl.sh). The Bash hook only denies (permissionDecision deny, no updatedInput found by grep), so it is not a second rewriter, but it adds to RTK on PreToolUse Bash and the gh shim changes the PATH; SessionEnd deletes clones.
- modern-python: PATH shims for python, pip, pipx, uv at startup.
- fp-check: prompt-type hooks on Stop and SubagentStop (matcher *): one LLM call at the end of every turn, even outside fp-check (it answers ok:true but the call happens).
- zeroize-audit: .mcp.json runs `uvx --from git+https://github.com/oraios/serena` without a version or commit.

Fixed cost: only the frontmatter of the installed skills (a few hundred to 2 200 characters per plugin, local measurement, upper bound since the whole frontmatter block is counted). Maintenance: latest commit 2026-11-12, push 2026-12-02, not archived, 8 657 stars.
Overlap: agentic-actions-auditor (21 743 characters) overlaps gha-security-review, already present; semgrep-rule-creator partly overlaps the semgrep skills. secrets-hygiene: no direct duplicate seen.
Safe use: install static-analysis alone, semgrep locally with --metrics=off, no cloud token required.
Source read: .claude-plugin/marketplace.json, hooks.json and script names of gh-cli, modern-python, fp-check, intercept-github-curl.sh (grep), setup-shims.sh (grep), zeroize-audit/.mcp.json, SKILL.md of the cited plugins (size).
## Unverified
Actual quality of the audit results (no measurement). Content of the 40 other plugins. CC-BY-SA license (a content license, not a code license): compatibility with redistribution in the catalogue not examined.
