---
name: terraform
repo: https://github.com/anthropics/claude-plugins-official
license: Apache-2.0 (plugin); hashicorp/terraform-mcp-server image not verified
commit: ba3a4e0702cc2fe04c01fd636a9a7a3008b34296
installs: skills 0, hooks none, MCP terraform (local, docker run hashicorp/terraform-mcp-server:0.4.0), commands 0, agents 0
risks: requires Docker, passes TFE_TOKEN to the container (possible writes on HCP Terraform depending on the token), image pinned by tag but far behind
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: Useful for querying the Terraform registry and HCP Terraform, but the pinned 0.4.0 image is old next to v1.4.1; configure it yourself with a recent version pinned by digest.
---
## Details
Path external_plugins/terraform; latest commit of the folder 2026-03-26.
.mcp.json: `docker run -i --rm -e TFE_TOKEN=${TFE_TOKEN} hashicorp/terraform-mcp-server:0.4.0`. Pinned by tag (mutable), not by digest. Latest server release: v1.4.1 of 2026-10-23 (GitHub API).
Network: public Terraform registry and HCP Terraform if TFE_TOKEN is provided.
Overlap: terraform-style-guide (library) covers style, not the search for providers and modules.
Safe use: without TFE_TOKEN (public registry only) or with a read-only team token; up-to-date image pinned by digest.
Source read: external_plugins/terraform/.mcp.json and plugin.json, releases of hashicorp/terraform-mcp-server (API).
## Unverified
Number of tools exposed by 0.4.0 and by 1.4.1, image license, server telemetry.
