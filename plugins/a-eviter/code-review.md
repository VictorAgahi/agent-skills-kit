---
nom: code-review
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/code-review)
licence: Apache-2.0
commit: 9780cf407f5593727b668bae95a0c4ae2e0de1ae
installe: commandes 1 (/code-review), skills 0, hooks 0, MCP 0, agents 0 (lance des sous-agents a la volee)
risques: aucun hook ; utilise gh (reseau GitHub) et poste des commentaires PR seulement avec --comment
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Doublon sans apport du /code-review integre a Claude Code (qui offre aussi --comment et --fix).
---
## Detail
Commande code-review.md (7329 caracteres, description 58 caracteres) : revue d une PR GitHub en pipeline multi-agents : agent haiku d eligibilite, haiku liste des CLAUDE.md, sonnet resume, 4 agents en parallele (2 sonnet conformite CLAUDE.md, 2 opus bugs), puis validation par sous-agents, et en option commentaires inline via gh / mcp__github_inline_comment__create_inline_comment.
Cout fixe : ~58 caracteres de description (mesure locale, regex sur frontmatter) ; cout par appel eleve (8+ sous-agents dont 2 opus), non mesure.
Maintenance : dernier commit 2026-10-26.
Recouvrement : la commande integree /code-review de Claude Code (niveaux d effort, --comment, --fix) couvre le meme besoin ; skill receiving-code-review et pr deja dans la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Qualite comparee des deux revues : non mesuree.
