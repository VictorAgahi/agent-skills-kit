---
name: hashicorp-agent-skills
repo: https://github.com/hashicorp/agent-skills
license: MPL-2.0
commit: 5e30fa5c867ba6777c37e4206babfd08049c396f
installs: marketplace of 2 plugins; terraform: skills 16, packer: skills 4; hooks none, MCP none, commands 0, agents 0
risks: no hook or network; only risk: 16 routable skills for the terraform plugin, above the cap of 12
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Clean vendor content with no hook, but the terraform plugin installs 16 skills mostly aimed at provider development; take the skills one by one.
---
## Details
Latest commit 2026-11-04, not archived, 948 stars.
terraform: 16 skills, SKILL.md 172 054 characters, frontmatter 8 328 characters (upper bound, local measurement), i.e. about 2 100 fixed tokens (estimate chars/4). Nine skills target provider writing (provider-resources, provider-actions, provider-test-patterns...), useful only to a provider author. For an infra project: terraform-style-guide, terraform-test, refactor-module, terraform-search-import, terraform-stacks.
packer: 4 skills, 17 317 characters, frontmatter 869.
Overlap: terraform-style-guide is already in the library (same source); installing the plugin would duplicate it.
Safe use: do not install the whole plugin; add terraform-test or refactor-module as library skills if a Terraform project calls for it.
Source read: .claude-plugin/marketplace.json, plugins/*/.claude-plugin/plugin.json, git ls-files (no hooks.json or .mcp.json), SKILL.md (size and frontmatter).
## Unverified
Technical accuracy of the skills (not checked against the Terraform docs).
