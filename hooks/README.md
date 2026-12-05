# Hooks de contexte et de tokens

Sept petits scripts (bibliotheque standard, sans reseau, sans appel a un modele). Source : `docs/passation-2026-12-05.md` et le rapport sur les hooks (arXiv cites dedans). Rien ici ne s'installe tout seul.

## Ce que la preuve soutient, et ce qu'elle ne soutient pas

- Le nombre de tours explique 84 % de la variance du cout contre 4 % pour la taille des observations (atelier, arXiv 2610.15093). Un hook qui economise des caracteres mais provoque un tour de plus fait perdre de l'argent.
- Supprimer ou reecrire l'historique casse le cache : 0 configuration sur 42 moins chere en tarif avec cache (preprint, arXiv 2610.35496). Aucun de ces hooks ne le fait.
- Aucun gain en pourcentage n'est annonce ici : le premier hook (journal) sert a le mesurer. Ne garder un hook que si le cout avec cache baisse a reussite egale.

## Les hooks

| Fichier | Evenement | Defaut | Role |
|---|---|---|---|
| `scripts/metrics_log.py` | `Stop` (asynchrone) | actif | ecrit `~/.claude/metrics/<session>.json` : requetes, tokens, cache lu et ecrit. Rien n'est envoye au modele. |
| `scripts/loop_guard.py` | `PreToolUse` Bash, Read, Grep, Glob, WebFetch | actif | signale un appel identique repete (3e et 6e fois dans les 8 derniers appels). Ne bloque jamais. |
| `scripts/quiet_env.sh` | `SessionStart` | actif | variables de sortie sobre (`NO_COLOR`, pas de barre de progression). N'ecrit rien dans le contexte. |
| `scripts/precompact.sh` | `PreCompact` | actif | consigne de compaction : garder objectif, decisions, commandes de test, erreurs, fichiers modifies. |
| `scripts/edit_check.py` | `PostToolUse` Edit, Write | par pile | controle de syntaxe (py, json, sh, js) apres edition ; muet si tout va bien. Seul hook qui appelle un programme (`bash -n`, `node --check`, qui n'executent rien). |
| `optional/test_tail.py` | `PreToolUse` Bash | non branche | garde la fin de la sortie des tests, conserve le code de sortie, ecrit la sortie complete dans un fichier. **Jamais avec RTK** (deux reecrivains de commande Bash : combinaison non documentee). |
| `optional/read_window.py` | `PreToolUse` Read | eteint | borne la lecture d'un long fichier. Actif seulement avec `SKILLS_HOOK_READ_WINDOW=1`. Gain marginal, preuve ancienne. |

Tous echouent en silence (sortie 0) et ne renvoient jamais `allow`. Interrupteur global : `SKILLS_HOOKS_OFF=1` dans l'environnement du shell qui lance `claude`. Interrupteurs par hook : `SKILLS_HOOK_LOOP=0`, `SKILLS_HOOK_EDIT_CHECK=0`, `SKILLS_HOOK_TEST_TAIL=0`.

## Installer (geste humain)

```bash
python3 ~/Developer/skills/skills.py hooks          # copie les scripts dans ~/.claude/hooks/skills/ et imprime le fragment
python3 ~/Developer/skills/skills.py hooks --stack  # ajoute le fragment par pile (edit_check)
python3 ~/Developer/skills/skills.py hooks --print  # imprime seulement, ne copie rien
```

La commande verifie `SHA256SUMS`, copie, puis **imprime** le fragment avec des chemins absolus. Elle n'ecrit jamais dans `settings.json` : fusionner a la main dans `~/.claude/settings.json` (ou dans `.claude/settings.json` d'un projet pour `--stack`), en **ajoutant** aux tableaux `Stop` et `PreToolUse` existants sans les remplacer, puis verifier dans `/hooks`.

## Mesurer avant de garder

1. Choisir cinq taches rejouables avec un critere de reussite.
2. Lancer chacune deux fois par variante (`SKILLS_HOOKS_VARIANT=base`, puis le nom du hook), un hook a la fois.
3. Lire `~/.claude/metrics/*.json` et calculer le cout avec cache (lecture a 0,1 fois le prix d'entree, ecriture a 1,25 ou 2 fois). Ne jamais conclure sur les tokens bruts.
4. Dix executions restent bruitees : un ecart de quelques pour cent n'est pas un resultat.

## Securite

- Un hook est du code qui tourne avec tous les droits du compte, a chaque session, sans confirmation. Un hook ajoute ici suit la regle des skills importes : lecture integrale, somme dans `SHA256SUMS`, relecture du diff a chaque modification. `test_skills.py` echoue si une somme differe ou si un script contient `curl`, `wget`, `urllib`, `socket`, `import requests`, `http`, `eval(` ou `base64`.
- Le fragment ne reference que des chemins absolus sous `~/.claude/hooks/skills/` : un depot clone ne peut pas substituer le script.
- Ne pas mettre ces hooks dans le `.claude/settings.json` d'un depot partage sans accord : `claude -p` et le SDK les executent comme deja approuves.
- `skills.py add` n'installe jamais un hook. Ajouter un skill et activer un hook sont deux decisions.
- Non verifie : les scripts ont ete executes sur des entrees JSON factices, pas branches sur une vraie session. A confirmer a l'installation (fusion des tableaux, affichage dans `/hooks`).

## A ne pas ajouter

Reecriture ou suppression de l'historique, second reecrivain Bash a cote de RTK, injection de texte a chaque prompt, gros bloc de contexte au demarrage, refus de relecture, porte `Stop` generique du type "lance les tests", hooks de type `prompt` ou `agent` sur les evenements frequents, hooks `http` ou telemetrie. Raisons et sources : rapport sur les hooks, section "Hooks a ne pas utiliser".
