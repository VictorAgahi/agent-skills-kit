---
name: lsp
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/<language>-lsp (12 plugins))
license: Apache-2.0 (LICENSE per plugin)
commit: cb421c81df4274fd28fd1ead817bc6ffea723fed
installs: skills 0, hooks 0, MCP 0, commands 0, agents 0; one LSP server declared (lspServers) per plugin
risks: no hook or network in the plugin; runs a local LSP binary that the user must install themselves
verified: 2026-12-05
evidence: unverified
verdict: recommended
why: Pure declarative configuration (command + extensions), zero fixed context cost (measured); benefit (diagnostics, navigation) judged obvious but not measured.
---
## Details
Existing plugins (all at the same commit cb421c81df4274fd28fd1ead817bc6ffea723fed, 2026-11-06, repo not archived) and binary launched:
- typescript-lsp: typescript-language-server --stdio (.ts .tsx .js .jsx .mts .cts .mjs .cjs)
- pyright-lsp: pyright-langserver --stdio (.py .pyi)
- rust-analyzer-lsp: rust-analyzer (.rs)
- swift-lsp: sourcekit-lsp (.swift)
- gopls-lsp: gopls (.go)
- clangd-lsp: clangd --background-index (C/C++; writes a .cache/clangd index in the project, known clangd behavior, not verified here)
- csharp-lsp: csharp-ls; jdtls-lsp: jdtls (startupTimeout 120000); kotlin-lsp: kotlin-lsp --stdio (startupTimeout 120000)
- lua-lsp: lua-language-server; php-lsp: intelephense --stdio; ruby-lsp: ruby-lsp
- liquid-lsp appears in marketplace.json but has no internal folder (external entry, see _externes.md).

Content: .claude-plugin/plugin.json (lspServers key), README.md, LICENSE. No hook, no .mcp.json, no command. The same config is duplicated in the marketplace.json entry (strict: false).
Token cost: 0 characters injected at startup by the plugin (local measurement: no prompt file). The real cost comes from the diagnostics that Claude Code reports after an edit (not measured).
Maintenance: latest commit 2026-11-06; plugins version 1.0.0.
Overlap: none with /code-review, /simplify, /security-review; no library skill provides an LSP.
Install only the plugin for the stack's language (one per project), never the whole family.
Nearest published evidence (added 2026-12-28): a tool that writes LSP symbol identifiers into the agent's Bash output cut API cost by 10.1 to 21.3 % on SWE-bench Multilingual at equal success (arXiv 2612.29124, peer-reviewed: accepted at ICLR 2027). It is another integration than this plugin, and the paper notes that offering navigation tools does not make an agent use them.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Volume of diagnostics injected after each edit and their token cost.
- Possible telemetry of the LSP binaries themselves (e.g. intelephense, kotlin-lsp): outside the plugin, not read.
- Index writes outside the project by the servers (clangd, jdtls workspace) not verified.
