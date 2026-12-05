---
name: commit-commands
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/commit-commands)
license: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installs: commands 3 (/commit, /commit-push-pr, /clean_gone), skills 0, hooks 0, MCP 0, agents 0
risks: no hook; /commit-push-pr pushes and opens a PR (GitHub network); /clean_gone runs git branch -D and git worktree remove --force
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Short, cheap commands (203 characters of descriptions), but destructive operations in clean_gone and overlap with the built-in ship skill.
---
## Details
Bodies: commit.md 624, commit-push-pr.md 796, clean_gone.md 1865 characters; descriptions 203 characters in total (local measurement).
allowed-tools restricted to git add/status/commit (commit) and git checkout --branch/add/status/push/commit + gh pr create (commit-push-pr, frontmatter read).
clean_gone force-deletes [gone] branches and their worktrees (git worktree remove --force): possible loss of uncommitted work in a worktree.
Maintenance: latest commit 2026-10-26.
Overlap: built-in ship skill (commit, push, PR) and the library's pr skill. The user's commit message rules (zero emoji, attribution) are not carried by these commands.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Unverified
- Exact format of the commit messages produced (attribution, conventions): not verified.
