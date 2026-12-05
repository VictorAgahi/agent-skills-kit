---
name: ccusage
repo: https://github.com/ccusage/ccusage
license: MIT
commit: 59e1eb55ad9961dd9c9c634fd99d8eefe87978a2
installs: CLI binary (npm ccusage, Rust binaries per platform), no skill, hook, MCP, command or agent
risks: telemetry on by default (one ping per UTC day, can be disabled), download of LiteLLM/models.dev prices unless --offline, read-only access to local logs
verified: 2026-12-05
evidence: unverified
verdict: recommended
why: measures tokens and costs from local logs, outside the session so with no context cost; run it as a pinned version with DO_NOT_TRACK=1 (telemetry on by default, client code not reread).
---
## Details
Renamed repo: ryoppippi/ccusage redirects to ccusage/ccusage (gh api). Commit of 2026-12-05, not archived, about 20 000 stars, apps/ccusage/package.json version 20.1.2, MIT.

Files read: docs/guide/telemetry.md, rust/crates/ccusage-core/src/pricing/fetch.rs (URL), file listing.
- Telemetry: "Collection is on by default after the first-run notice", at most one ping per UTC day (event, random anonymousId, version, os, arch, first command), to a Cloudflare Worker whose code is in the repo. Disable: `ccusage telemetry disable`, `CCUSAGE_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1`; off in CI and with `--offline`. Local `cargo build` builds have no collection address.
- Prices: fetch.rs downloads https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json and https://models.dev/api.json; `--offline` uses the bundled prices.
- Run with a pinned version (`npx ccusage@20.1.2`), not `npx ccusage@latest`.
- It is not a plugin: no effect on context. The `statusline` subcommand exists for the status bar (local compute cost at each refresh, no tokens).

Overlap: built-in /cost and /usage give the current session; ccusage adds history by day, month, session and project. claude-hud (costs entry) covers the live display.

## Unverified
- Telemetry client code (rust/crates/ccusage/src/telemetry.rs) not reread, only the doc was.
- Accuracy of the computed costs compared with the actual bill.
