---
name: prismantis
repo: https://github.com/NahumLitvin/prismantis
license: MIT
commit: 62d7174184954b8c2bab367264bf585cc7eb12c4
installs: skills 0, hooks (mod: prompt.submit, session.start, tool.call, turn.*, ui.render), MCP none, commands 1 (/prismantis), agents 0
risks: injects 1908 characters on every prompt by default; no network; writes to TMPDIR only if latex is enabled
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Pleasant terminal rendering with no network, but by default injects about 1900 characters on every prompt; keep it only with diagramHints=false.
---
## Details
Form: Claude Code mod (hooks/hooks.json = `{ "modules": ["./register.tsx"] }`), version 0.43.0, active on the measurement machine. No gitCommitSha in installed_plugins.json: the cited commit is the HEAD of the local marketplace clone, whose plugin.json does say 0.43.0. Upstream: a49aa81d41cc7df5cd389182ce0cdac03441db0b on 2026-12-01, not archived, about 540 stars.
Injection (register.tsx:855-866, hintsFor line 692): on prompt.submit originating from composer, bridge or plugin, adds to `context`:
- HINT 914 characters + FIGURE_HINT 994 characters = 1908 characters per prompt if diagramHints (default true);
- + 252 characters if the pane is narrower than 100 columns (narrowHint, measured at 80 columns);
- + 208 characters if latex is on (default false);
- + 142 characters on one prompt in ten if issueHint (default true).
Character figures: local measurement by extracting the static strings. The vendor claims about 630 tokens per prompt (vendor claim, plugin.json).
Settings on the measurement machine: ~/.claude/settings.json has no pluginConfigs for prismantis, so default values presumed (diagramHints and issueHint on).
session.start: terminal probe, registration of /prismantis, no injection. turn.step and tool.call: display effects only.
Network: no fetch or URL called in hooks/*.ts* and hooks/vendor/*.js (grep). Processes: osascript for clipboard copy (user action), ratex-render if latex is on. Writes: $TMPDIR/prismantis-* for latex; otherwise state via the host's $.state. No Bash rewrite.
Safe install: set diagramHints=false and issueHint=false; the injection then drops to 0 (hintsFor empty).
Source read: .claude-plugin/plugin.json, hooks/hooks.json, hooks/register.tsx (handlers), hooks/help.ts, hooks/figure.tsx, hooks/clipboard.ts and hooks/latex.ts (excerpts), LICENSE.
## Unverified
Whether the added context accumulates in the history or is only present for the current turn. Where the host stores $.state. Full reading of render.tsx (145 KB).
