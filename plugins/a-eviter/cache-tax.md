---
nom: cache-tax
depot: https://github.com/karanb192/cache-tax
licence: MIT
commit: dfe380cc1c552ceb1e2fe95f6682404664b3ac18
installe: skills 0, hooks (modules de fonction : session.start, session.end, prompt.submit, turn.step, turn.complete, session.compact, command.run keepwarm|cache-tax), MCP aucun, commandes /keepwarm et /cache-tax, agents 0, binaire aucun
risques: appels modele automatiques (keepwarm) actives par defaut, bandeau/statut en module de fonction (CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1 requis)
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: keepwarm envoie seul une requete au modele toutes les 50 minutes pendant 3 heures apres chaque ecriture de cache payee, sans mesure publiee montrant que ces pings coutent moins que la reecriture evitee.
---
## Detail
Code lu dans ~/.claude/plugins/cache/claude-code-mods/cache-tax/2.4.0/ (SHA installe pris dans installed_plugins.json, champ gitCommitSha).

- hooks/register.ts (50 209 octets) : constantes PING_AFTER_MS = 50 min, MIN_PING_MS = 60 s, PING_PROMPT = "Reply with the single word: warm" ; la fonction ping() appelle `$.model.fork({ prompt: PING_PROMPT })`, donc une vraie requete au modele qui relit tout le prefixe en cache. Relances avec backoff exponentiel en cas d'echec (MAX_RETRIES).
- plugin.json : option userConfig `autoWarm`, valeur par defaut "on" : apres une ecriture froide payee, keepwarm s'arme pour trois heures sans action de l'utilisateur. La description du plugin le dit elle-meme : "Warming uses model requests and costs tokens".
- hooks/hooks.json : uniquement `modules: ["./register.ts"]`, pas de hook commande classique ; ne touche pas a PreToolUse Bash (pas de conflit RTK).
- Pas d'appel reseau autre que via le modele (pas de fetch trouve par grep), pas de telemetrie trouvee.
- Partie utile : la garde qui demande confirmation avant un envoi a froid, avec estimation du cout de reecriture. Elle seule pourrait valoir quelque chose avec autoWarm=off, mais le gain n'est pas mesure.

Cout en tokens : chaque ping relit le contexte complet depuis le cache (lecture de cache facturee) plus une courte reponse ; jusqu'a environ 3 pings par fenetre de 3 h (calcul a partir des constantes, non mesure en dollars).
Recouvrement : /cost et /context integres pour l'observation ; ne pas confondre avec ccusage (fiche couts).

## Non verifie
- Depot amont karanb192/cache-tax (trouve par gh search, auteur Karan Bansal concordant, MIT, non archive) : dernier commit amont 5ae0a1d6c318c66a2d4a2c2fd8e01c25f49ad2a2 (2026-12-05) ; l'en-tete cite le SHA installe et lu. Le code amont plus recent n'a pas ete relu ; le lien entre ce depot et la marketplace claude-code-mods n'est pas confirme formellement.
- Bilan financier reel d'un ping par rapport a une reecriture de cache : non mesure, ni par l'auteur ni localement.
- status-icons.ts (29 377 octets) lu seulement en surface.
