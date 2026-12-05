---
nom: plugin-dev
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/plugin-dev)
licence: Apache-2.0
commit: 43fd1f9db0941b2b83cb62268e35970d4a67c202
installe: skills 7, agents 3, commandes 1 (/create-plugin), hooks 0, MCP 0
risques: aucun hook, aucun reseau ; scripts d exemple et de validation dans les skills (non executes ici)
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Documentation de reference pour ecrire des plugins, utile seulement quand on en ecrit ; 6898 caracteres de descriptions charges en permanence.
---
## Detail
SKILL.md : command-development 19061, skill-development 22535, plugin-settings 12073, plugin-structure 13444, hook-development 16220, mcp-integration 12486, agent-development 11108 caracteres. create-plugin.md 15835. Agents 6132 a 7488.
Descriptions totales 6898 caracteres (~1700 tokens, estimation tokens = caracteres / 4 (approximation, non mesuree avec un tokenizer)) ; mesure locale par regex.
Maintenance : dernier commit 2026-11-10.
Recouvrement : skill integre plugin-authoring et skill-creator ; skill writing-for-agents de la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Exactitude de la doc par rapport a la version courante de Claude Code : non verifiee.
- Scripts des skills (validation, exemples) : non lus en detail.
