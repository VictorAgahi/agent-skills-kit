---
nom: pr-review-toolkit
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/pr-review-toolkit)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: commandes 1 (/review-pr), agents 6 (code-reviewer, silent-failure-hunter, code-simplifier, comment-analyzer, pr-test-analyzer, type-design-analyzer), skills 0, hooks 0, MCP 0
risques: aucun hook, aucun reseau propre ; 2 agents forces en model opus (code-reviewer, code-simplifier)
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Agents specialises utiles (echecs silencieux, tests, conception de types) mais 6422 caracteres de descriptions charges en permanence et recouvrement fort avec /code-review et /simplify.
---
## Detail
Corps : review-pr.md 4997 ; agents 3633 a 7807 caracteres chacun. Descriptions (cout fixe, listees au modele a chaque session) : 6422 caracteres au total, soit ~1600 tokens (estimation tokens = caracteres / 4 (approximation, non mesuree avec un tokenizer)) ; mesure locale par regex sur le frontmatter. La seule description de code-simplifier fait 2335 caracteres (exemples inclus).
Maintenance : dernier commit 2026-10-26.
Recouvrement : code-reviewer et code-simplifier doublonnent /code-review et /simplify integres ; silent-failure-hunter, pr-test-analyzer, type-design-analyzer, comment-analyzer n ont pas d equivalent integre direct.
A reserver aux projets ou la revue de PR approfondie est frequente.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Benefice mesure des agents specialises : non verifie.
- Cout reel en tokens par /review-pr : non mesure.
