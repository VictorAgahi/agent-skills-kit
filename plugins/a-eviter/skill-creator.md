---
nom: skill-creator
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/skill-creator)
licence: Apache-2.0
commit: 2a40fd2e7c52207aa903bd33fc4c65716126966e
installe: skills 1 (skill-creator, avec scripts python et eval-viewer), hooks 0, MCP 0, commandes 0, agents 0
risques: scripts run_eval.py / improve_description.py lancent claude -p en sous-processus (appels LLM factures) a la demande
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Doublon sans apport du skill anthropic-skills:skill-creator du pack de skills Anthropic, souvent deja present, et SKILL.md de 32987 caracteres.
---
## Detail
SKILL.md 32987 caracteres (~8200 tokens a l invocation, estimation tokens = caracteres / 4 (approximation, non mesuree avec un tokenizer)), description 319 caracteres. Scripts : run_eval.py, run_loop.py, improve_description.py, eval-viewer/generate_review.py ; l optimisation de description appelle claude -p via subprocess (lu dans run_eval.py ligne ~71).
Maintenance : dernier commit 2026-04-23 (le plus ancien du lot).
Recouvrement : anthropic-skills:skill-creator (pack de skills Anthropic) ; skill writing-for-agents de la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Identite exacte entre ce plugin et le skill integre anthropic-skills:skill-creator : non comparee octet par octet.
