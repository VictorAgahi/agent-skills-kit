---
name: magpie
repo: https://github.com/yetone/magpie
license: MIT
commit: 7bd28cd9a6fa1233b3228c48c83625528b6298b3
installs: a desktop application or command line tool (not a plugin), a local gateway on 127.0.0.1:3425, and changes to the configuration of every agent it is turned on for
risks: reads and refreshes the sign-ins of Claude Code, Codex and Copilot (files and system keychain) by default, every prompt and reply goes through it, usage ping once a day by default
verified: 2026-12-28
evidence: local measurement
verdict: avoid
why: Lends plan sign-ins (Claude, ChatGPT, Copilot, Google) to other agents, which Anthropic's terms do not allow a third party to do; its own manual says a vendor may suspend the account.
---
## Details
The most starred newcomer of the last three months in this area (created 2026-09-23, about 53 000 stars), hence this entry.

- Credentials: `internal/provider/account.go` reads Claude Code's OAuth tokens from the keychain or `~/.claude/.credentials.json` and writes the refreshed ones back; discovery is on by default (`magpie accounts discovery off`).
- Terms: "Anthropic does not permit third-party developers to offer Claude.ai login into their own applications, or to route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users" (https://code.claude.com/docs/en/legal-and-compliance, read 2026-12-28).
- Its own manual (docs/reference.md): requests on a Claude plan go through the local `claude` binary with the other agent's instructions placed in the user context, so that they stay "out of Anthropic's system-prompt classifier"; and for a Google sign-in, "use an account you can afford to lose".
- Telemetry: a daily ping with a random identifier and the agents, providers and models in use, on by default, off with `DO_NOT_TRACK=1` (README).
- Paid partners are listed first when a provider is added (README).

What is legitimate in it, a local gateway for several API keys, exists without the plan sign-ins; Claude Code alone needs none.

## Unverified
- Code read: account.go in part and account_suspended.go; the gateway itself was not read. No request was sent, nothing was installed.
- No figure on how many accounts were suspended.
