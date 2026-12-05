---
nom: learning-output-style
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/learning-output-style)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: hooks (SessionStart : bash hooks-handlers/session-start.sh), skills 0, MCP 0, commandes 0, agents 0
risques: injecte 3034 caracteres d additionalContext a chaque demarrage de session ; pas de reseau, pas de LLM, pas d ecriture
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Remplace un output style deprecie (demande a l utilisateur d ecrire 5 a 10 lignes de code aux points de decision, plus les insights) ; cout fixe 3034 caracteres par session mesure, mais allonge les reponses : a activer seulement pour apprendre.
---
## Detail
Le script est un heredoc statique (cat << EOF) : aucun calcul, aucun fichier lu. additionalContext mesure a 3034 caracteres (~758 tokens, estimation tokens = caracteres / 4 (approximation, non mesuree avec un tokenizer)) ; mesure locale par json.load du heredoc.
Le texte contient des caracteres Unicode decoratifs (etoile, traits) que le modele reproduit dans ses reponses : conflit avec une politique zero emoji / ASCII.
Maintenance : dernier commit 2026-10-26.
Recouvrement : output styles natifs de Claude Code (/output-style) ; aucun skill de la bibliotheque.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Re-declenchement sur resume, clear ou compact (SessionStart a plusieurs sources) : non verifie.
- Hausse des tokens de sortie induite : non mesuree.
