---
name: learning-output-style
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/learning-output-style)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: hooks (SessionStart: bash hooks-handlers/session-start.sh), skills 0, MCP 0, commands 0, agents 0
risks: injects 3034 characters of additionalContext at every session start; no network, no LLM, no writes
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Replaces a deprecated output style (asks the user to write 5 to 10 lines of code at decision points, plus the insights); fixed cost of 3034 characters per session, measured, but lengthens answers: enable only for learning.
---
## Details
The script is a static heredoc (cat << EOF): no computation, no file read. additionalContext measured at 3034 characters (~758 tokens, estimate tokens = characters / 4 (approximation, not measured with a tokenizer)); local measurement by json.load of the heredoc.
The text contains decorative Unicode characters (star, rules) that the model reproduces in its answers: conflict with a zero emoji / ASCII policy.
Maintenance: latest commit 2026-10-26.
Overlap: native Claude Code output styles (/output-style); no library skill.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Re-triggering on resume, clear or compact (SessionStart has several sources): not verified.
- Resulting increase in output tokens: not measured.
