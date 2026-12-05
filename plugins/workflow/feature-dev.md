---
nom: feature-dev
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/feature-dev)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: commandes 1 (/feature-dev), agents 3 (code-explorer, code-architect, code-reviewer, model sonnet), skills 0, hooks 0, MCP 0
risques: aucun hook, aucun reseau, aucune ecriture hors projet relevee
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Flux guide en 7 phases (Discovery a Summary, titres lus) avec agents sonnet, cout fixe modere (754 caracteres de descriptions), utile pour grosses fonctionnalites mais recouvre le mode plan et les sous-agents integres.
---
## Detail
Corps : feature-dev.md 5097 ; agents 2111 a 2992 caracteres ; descriptions 754 caracteres (~190 tokens, estimation tokens = caracteres / 4 (approximation, non mesuree avec un tokenizer)) ; mesure locale.
Agents forces en model sonnet (ignorent le modele de session).
Maintenance : dernier commit 2026-10-26.
Recouvrement : mode plan, agents Explore/Plan integres a Claude Code ; skills codebase-design et grill-me de la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Benefice compare au mode plan integre : non mesure.
