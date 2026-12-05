---
nom: code-simplifier
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/code-simplifier)
licence: Apache-2.0
commit: aecd4c852f10b466245f18383fa6aad8c0b10d57
installe: agents 1 (code-simplifier, model opus), skills 0, hooks 0, MCP 0, commandes 0
risques: aucun hook ni reseau ; agent force en opus
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Doublon sans apport de /simplify integre et de l agent code-simplifier de pr-review-toolkit.
---
## Detail
agents/code-simplifier.md 3129 caracteres, description 172.
Maintenance : dernier commit 2026-02-20.
Recouvrement : /simplify integre, pr-review-toolkit/agents/code-simplifier.md.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Differences de prompt avec /simplify : non comparees.
