---
name: security-guidance
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/security-guidance)
license: Apache-2.0
commit: 0222014ee4c005916dd3662a736fa3d0409b89ab
installs: hooks (SessionStart, UserPromptSubmit, PostToolUse Edit|Write|MultiEdit|NotebookEdit, PostToolUse Bash git commit/push/gt and PowerShell, Stop asyncRewake), skills 0, MCP 0, commands 0, agents 0
risks: LLM review (Opus via api.anthropic.com) at every Stop where the diff is non-empty and at every commit/push; unpinned pip install claude-agent-sdk in ~/.claude/security; git snapshot at every prompt; telemetry metrics
verified: 2026-12-05
evidence: local measurement
verdict: avoid
why: Judgment confirmed by reading the hook: a network LLM call on every turn that modifies code, an unpinned install outside the project at startup, and overlap with /security-review.
---
## Details
hooks.json read: SessionStart runs ensure_agent_sdk.py (timeout 180 s) which, if claude_agent_sdk is not importable, creates a venv in ~/.claude/security/agent-sdk-venv and runs pip install "claude-agent-sdk" without a version (lines 661 and 950: bare name, no specifier): PyPI network and writes outside the project.
UserPromptSubmit (holdsTools): snapshot of the working tree via git commit-tree with a temporary index (GIT_INDEX_FILE), author security-guidance@localhost; according to the comment in diffstate.py (~line 570), the commit object lands in .git/objects without a reference (prunable); older mechanism: git stash create.
PostToolUse Edit/Write: local regex rules (patterns.py, crypto_patterns.py).
PostToolUse Bash on git commit, git push or gt: commit review in asyncRewake.
Stop (asyncRewake): git diff against the baseline; if the diff is empty, exit without a call (line ~3409 "no changes since baseline"); otherwise LLM review. llm.py: _PINNED_REVIEW_MODEL = "claude-opus-5-5", fallback claude-sonnet-5-5, base https://api.anthropic.com (or ANTHROPIC_BASE_URL), auth ANTHROPIC_API_KEY or ANTHROPIC_AUTH_TOKEN passed by Claude Code.
Telemetry: emit_metrics writes metrics (tok_*, cost_usd, pv, counters) as JSON that Claude Code records when its telemetry is on; no telemetry network call of its own found.
Hook code size: ~827 KB of python (14 files), local measurement wc -c.
Token cost: a billed Opus call per turn with modifications, diff size plus system prompt (llm.py contains pages of vulnerability categories); not measured. The asyncRewake return reinjects the findings into the conversation.
Maintenance: very active, latest commit 2026-12-05 (the same day).
Overlap: built-in /security-review (on demand, no hook); skills gha-security-review and secrets-hygiene in the library.
Switches: SECURITY_GUIDANCE_DISABLE=1, ENABLE_CODE_SECURITY_REVIEW=0, ENABLE_COMMIT_REVIEW=0, ENABLE_PATTERN_RULES=0 (read in the hook docstring).

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Actual cost per review (tokens, dollars): not measured.
- False positive rate and recall: not verified.
- Snapshot mechanism read in the comments only, capture code not read in full.
- Other files in hooks/ (diffstate, reporesolve, extensibility): read by grep only.
