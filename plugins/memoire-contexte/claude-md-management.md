---
nom: claude-md-management
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/claude-md-management)
licence: Apache-2.0
commit: aecd4c852f10b466245f18383fa6aad8c0b10d57
installe: skills 1 (claude-md-improver), commandes 1 (/revise-claude-md), hooks 0, MCP 0, agents 0
risques: aucun hook ni reseau ; edite CLAUDE.md du projet a la demande
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Audit et mise a jour de CLAUDE.md a la demande, cout fixe 419 caracteres ; recouvre en partie les skills learn et playbook de la bibliotheque.
---
## Detail
SKILL.md 6028 caracteres, revise-claude-md.md 1357 ; descriptions 419 (mesure locale).
Maintenance : dernier commit 2026-02-20.
Recouvrement : commande integree /init ; skills learn, playbook, okf-bundle de la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Risque de conflit avec les conventions de CLAUDE.md propres a la bibliotheque (learn/evolve.py) : non verifie.
