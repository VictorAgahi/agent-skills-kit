---
nom: hookify
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/hookify)
licence: Apache-2.0
commit: 30202c767cfaf325212b3921ab484f83adaec850
installe: hooks (PreToolUse, PostToolUse, Stop, UserPromptSubmit, sans matcher), commandes 4, agents 1, skills 1 (writing-rules), MCP 0
risques: lance python3 a chaque appel d outil (pre et post), a chaque prompt et a chaque Stop ; pas de reseau ni LLM ; peut bloquer (deny) mais ne reecrit pas Bash
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Utile pour transformer des consignes en regles bloquantes locales, au prix de deux processus python3 par appel d outil ; aucun reseau et pas de reecriture Bash.
---
## Detail
hooks.json : 4 evenements, tous sans matcher, timeout 10 s, commande python3 hooks/<evt>.py. Chaque script lit .claude/hookify.*.local.md (glob relatif au cwd), evalue les regles (regex), renvoie decision block ou permissionDecision deny. grep sur hooks/*.py et core/*.py : aucune occurrence de updatedInput, urllib, subprocess (mesure locale) : pas de second reecrivain Bash, pas de reseau. Lecture du transcript possible dans rule_engine (condition sur transcript).
Cout en tokens : 0 sans regle ; un systemMessage par regle declenchee. Cout CPU : 2 demarrages python3 par appel d outil (non mesure en ms).
Descriptions : 1044 caracteres ; SKILL.md writing-rules 8413 caracteres ; /hookify 7663.
Maintenance : dernier commit 2026-10-26.
Recouvrement : les hooks natifs de settings.json (skill integre update-config) font la meme chose sans couche python ; hookify apporte la syntaxe markdown et la creation depuis la conversation.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Latence ajoutee par appel d outil : non mesuree.
- Comportement si python3 absent : non verifie (le script sort 0 sur erreur d import).
