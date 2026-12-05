---
name: pr-review-toolkit
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/pr-review-toolkit)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: commands 1 (/review-pr), agents 6 (code-reviewer, silent-failure-hunter, code-simplifier, comment-analyzer, pr-test-analyzer, type-design-analyzer), skills 0, hooks 0, MCP 0
risks: no hook, no network of its own; 2 agents forced to model opus (code-reviewer, code-simplifier)
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Useful specialized agents (silent failures, tests, type design) but 6422 characters of descriptions loaded permanently and strong overlap with /code-review and /simplify.
---
## Details
Bodies: review-pr.md 4997; agents 3633 to 7807 characters each. Descriptions (fixed cost, listed to the model every session): 6422 characters in total, i.e. ~1600 tokens (estimate tokens = characters / 4 (approximation, not measured with a tokenizer)); local measurement by regex on the frontmatter. The code-simplifier description alone is 2335 characters (examples included).
Maintenance: latest commit 2026-10-26.
Overlap: code-reviewer and code-simplifier duplicate the built-in /code-review and /simplify; silent-failure-hunter, pr-test-analyzer, type-design-analyzer, comment-analyzer have no direct built-in equivalent.
Reserve for projects where in-depth PR review is frequent.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Measured benefit of the specialized agents: not verified.
- Actual token cost per /review-pr: not measured.
