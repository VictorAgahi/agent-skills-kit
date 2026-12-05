---
nom: ralph-loop
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/ralph-loop)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: hooks (Stop : bash hooks/stop-hook.sh), commandes 3 (/ralph-loop, /cancel-ralph, /help), skills 0, MCP 0, agents 0
risques: Stop hook inerte sans .claude/ralph-loop.local.md ; en boucle, renvoie le meme prompt a chaque arret (decision block), boucle infinie si aucune promesse ni max-iterations ; depend de jq et perl
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Boucle autonome deliberee, cout nul hors usage, mais par defaut illimitee (MAX_ITERATIONS=0 dans setup-ralph-loop.sh) : toujours passer --max-iterations.
---
## Detail
ralph-wiggum n existe pas dans la marketplace : ralph-loop est le plugin correspondant.
stop-hook.sh (lu en entier) : sort 0 si le fichier d etat .claude/ralph-loop.local.md (dans le projet) est absent ou si session_id differe ; sinon lit les 100 dernieres lignes assistant du transcript avec jq, cherche <promise>...</promise>, sinon incremente iteration et emet {"decision":"block","reason":<prompt>,"systemMessage":...}. Si max_iterations vaut 0 et aucune promesse : boucle infinie (message explicite du script).
Cout en tokens : 0 hors boucle ; par iteration, le prompt d origine reinjecte (taille du prompt utilisateur) plus un tour complet (non mesure).
Pas de reseau, pas de LLM, ecriture limitee a .claude/ralph-loop.local.md.
Maintenance : dernier commit 2026-10-26.
Recouvrement : skill integre loop (intervalle) ; pas d equivalent exact.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- scripts/setup-ralph-loop.sh lu par grep seulement (defauts MAX_ITERATIONS=0, COMPLETION_PROMISE=null, aide : default unlimited).
