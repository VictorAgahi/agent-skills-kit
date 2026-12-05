---
nom: frontend-design
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/frontend-design)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: skills 1 (frontend-design), hooks 0, MCP 0, commandes 0, agents 0
risques: aucun
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Quasi-doublon du skill frontend-design deja dans la bibliotheque (9363 contre 9399 caracteres, fichiers differents mais meme sujet) : l installer en plus degrade le routage.
---
## Detail
SKILL.md 9363 caracteres, description 204. Aucun script, aucun hook.
Maintenance : dernier commit 2026-10-26.
Recouvrement : ~/Developer/skills/skills/frontend-design/SKILL.md (9399 caracteres, diff non vide) ; garder la copie de la bibliotheque.
Si le plugin est prefere pour suivre les mises a jour d Anthropic, retirer alors la copie locale : jamais les deux.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Nature des differences entre les deux SKILL.md : diff non analyse.
