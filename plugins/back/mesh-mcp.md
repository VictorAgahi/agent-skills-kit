---
name: mesh-mcp
repo: https://github.com/VictorAgahi/mesh-mcp
license: Apache-2.0 OR MIT
commit: b42335f22e3c9dddb419890e0df9290df9c5f179
installs: skills 0, hooks none, MCP mesh-mcp (local stdio binary, 10 tools), commands 0, agents 0; `init --write-ide-config` also writes .mcp.json entries and a managed section in CLAUDE.md / AGENTS.md
risks: about 31,500 characters of tool definitions plus 2,076 of server instructions, no readOnlyHint annotations, a local daemon (up to several GB of RAM on a large repo) and a parse cache of up to 2 GB per repository; no network in the runtime binaries
verified: 2026-12-07
evidence: vendor claim
verdict: optional
why: Only for a polyglot workspace with event queues, gRPC or HTTP contracts, for branch review (diff_mesh), gRPC checks and producer/consumer inventories; its own benchmark shows no gain for an agent on questions that name the job or event.
---
## Details
Conflict of interest: the library's author also wrote mesh-mcp. The verdict rests on the project's own published measurements (README, "What we measured", docs/quality.md), labelled vendor claim here, plus the local measurements below; no independent A/B was run for this entry.

Stack: Rust workspace of four crates (mesh-core, mesh-parsers, mesh-server, mesh-daemon), about 176,000 lines of Rust, about 2,200 tests, strict Clippy (`unwrap_used = "deny"`, `panic = "deny"`), determinism and golden-corpus gates on every PR (Linux; macOS and Windows weekly, non-blocking). Release v1.0.0 published 2026-12-06 with prebuilt binaries and a `.sha256` per asset, checked by install.sh.

Measured 2026-12-07 (local measurement, `measure.py mcp-footprint -- mesh-mcp run --standalone`, binary 1.0.0, two-file workspace): 10 tools, 31,551 characters of name + description + input schema (about 7,900 tokens), plus 2,076 characters of `instructions` returned by initialize. Largest: visualize_mesh 4,984, trace_flow 5,787, export_asyncapi 4,169, analyze_impact 4,078. With Claude Code's deferred tools the definitions are fetched on demand; loaded up front they cost about as much as the read-only GitHub MCP (28,022 characters).

Project's own figures (vendor claim, method in docs/quality.md): unprompted use 0 of 27 runs with the routing text installed; forced use gave no gain in recall, time or cost on PostHog, Twenty and Squidex; zero-configuration extraction recall 53 % on 30 public repositories (43 % held out); gRPC golden 1.0 precision and recall on 27 hand-written edges (regression gate, not blind).

Overlap: plain grep for named jobs and events (measured equal by the project); serena / LSP for symbol navigation in one language; none for cross-language contract diffs or `.proto` wire-format checks against a Git base.

Safe use: install a pinned release (`MESH_VERSION=v1.0.0`), write `.agents/mesh-mcp.toml` with only the needed `roots`, run `mesh-mcp doctor`, add it to the project's `.mcp.json` by hand rather than with `--write-ide-config` if CLAUDE.md is kept short. Keep `cryptographic_audit_trail` in mind: every call is logged to `~/.cache/mesh-mcp/audit.db`.

Not useful for this library itself: the skills repository has no services, queues or contracts to map.

Source read: README.md, Cargo.toml, install.sh (download and checksum), crates/mesh-server/src/cli/init.rs (managed CLAUDE.md section), .github/workflows/ci.yml, tools/list output of the binary.
## Unverified
The benefit of diff_mesh in review or CI on a real branch (no measurement here or in the project). Memory and cache behaviour beyond the project's single-machine runs. The full source was not read line by line; the 32 `unsafe` sites (sockets, seccomp, process locks) were listed, not audited.
