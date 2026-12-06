---
name: mcpfs
repo: https://github.com/openai/mcpfs
license: Apache-2.0
commit: 48b359f59fb58b7d679594d42dadaa205fd2e62c
installs: none in Claude Code (Rust binaries to build and run by hand: a FUSE mount or a virtio-fs backend that expose MCP servers as a read-only folder; tools/ executable Bash scripts, resources/ files, skills/ SKILL.md folders, a search command)
risks: self-declared developer demo, not production ready; Linux only (FUSE3 or a VM), so not usable on macOS without a Linux VM; any process able to run a mounted tool acts with the mount's MCP credentials; a tool cut off after 5 s may already have changed remote state
verified: 2026-12-06
evidence: vendor claim
verdict: avoid
why: Not now rather than not ever: the vendor itself calls it a demo, it runs only on Linux, and the gain it would bring (tools read on demand, outputs filtered by Unix pipes) is partly covered by Claude Code's deferred MCP tools and by plain CLIs (see docs/measurement-2026-12-06.md).
---
## Details
Read: README.md in full and the repository layout at the pinned commit (single commit "Initial public release", 2026-12-01; 2,183 stars on 2026-12-06, not archived). Code not read beyond vfs/src/tool.sh (the generated tool script template).

What it does: mounts one or more MCP servers as a read-only filesystem. Each tool becomes an executable Bash script whose header comments hold its name, description and schemas (`--help`); calls take `--name value` options or JSON and print the result on stdout, with a nonzero exit on error. Resources become files, skills become folders following the MCP Skills extension (SEP-2640, spec marked "Beta"), with SHA-256 digest and size checked on open. A `search` script matches names and descriptions locally.

Guarantees the README states: read-only mount; reading a tool script never runs it; per-open consistent snapshot; digest and size checked for skill files (integrity against the server's manifest, not authenticity: the MCP Skills spec says digests are not a trust anchor); bounded catalogue (64 MiB, 262,144 nodes), cache (256 entries, 16 MiB, 30 s), arguments (8 MiB), 5 s cancellation. Not covered: prompts, sampling, elicitation, interactive OAuth; tool list refreshed only by remounting.

What the README does not claim: no word on agents, context or tokens, no benchmark. The context saving often attributed to "tools as files" is an inference, not a vendor claim.

Overlap: plain CLIs (gh, aws, kubectl) give the same "read help on demand, filter output with a pipe" pattern without a mount; Claude Code already defers MCP tool definitions behind ToolSearch. The skill folder format it serves is the one this library already uses.

Revisit when: a stable release, a macOS path, or a measurement in which a filesystem view beats both the deferred MCP tools and a CLI on the same tasks.

## Unverified
- Not built, not run: no FUSE host available (macOS). Every behaviour above is as described by the README.
- Security of the ioctl invocation path and of the virtio-fs backend: code not read.
- Whether OpenAI uses it in its own products (Codex sandboxes or other): not stated, not verified.
