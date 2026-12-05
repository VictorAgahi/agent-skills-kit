---
nom: commit-commands
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/commit-commands)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: commandes 3 (/commit, /commit-push-pr, /clean_gone), skills 0, hooks 0, MCP 0, agents 0
risques: aucun hook ; /commit-push-pr pousse et ouvre une PR (reseau GitHub) ; /clean_gone fait git branch -D et git worktree remove --force
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Commandes courtes et peu couteuses (203 caracteres de descriptions), mais operations destructives dans clean_gone et recouvrement avec le skill integre ship.
---
## Detail
Corps : commit.md 624, commit-push-pr.md 796, clean_gone.md 1865 caracteres ; descriptions 203 caracteres au total (mesure locale).
allowed-tools restreints a git add/status/commit (commit) et git checkout --branch/add/status/push/commit + gh pr create (commit-push-pr, frontmatter lu).
clean_gone supprime de force les branches [gone] et leurs worktrees (git worktree remove --force) : perte possible de travail non commite dans un worktree.
Maintenance : dernier commit 2026-10-26.
Recouvrement : skill integre ship (commit, push, PR) et skill pr de la bibliotheque. Les regles de messages de commit de l utilisateur (zero emoji, attribution) ne sont pas portees par ces commandes.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Format exact des messages de commit produits (attribution, conventions) : non verifie.
