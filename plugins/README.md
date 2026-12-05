# Plugins : catalogue cure et procedure d'evaluation

Liste de plugins Claude Code (et de serveurs MCP ou outils assimiles) evalues sur des criteres ecrits, pas sur la popularite. Une fiche par plugin, rangee par cas d'usage. Rien ici ne s'installe : ni `skills.py add`, ni `setup`, ni aucun script du depot n'installe un plugin (verifie par `test_skills.py`). L'installation est un geste manuel, apres lecture.

## Organisation

| Dossier | Cas d'usage |
|---|---|
| `front/` | interface, navigateur, design |
| `back/` | API, bases de donnees, services |
| `infra/` | cloud, IaC, CI |
| `securite/` | audit, analyse statique, revue de securite |
| `memoire-contexte/` | memoire entre sessions, recherche dans le code, documentation a jour |
| `couts/` | observabilite des tokens et des couts |
| `qualite/` | revue de code, LSP, tests |
| `workflow/` | commandes, boucles, methode de travail |
| `a-eviter/` | plugins ecartes, avec l'argument |

Chaque fiche `<dossier>/<nom>.md` commence par un en-tete :

```yaml
---
nom: exemple
depot: https://github.com/OWNER/REPO
licence: MIT
commit: <SHA complet de 40 caracteres, celui qui a ete lu>
installe: skills, hooks (evenements), MCP (serveurs, nombre d'outils), commandes, agents
risques: resume en une ligne
verifie: AAAA-MM-JJ
preuve: pairs | atelier | preprint | annonce d'editeur | mesure locale | non verifie
verdict: recommande | optionnel | a eviter
pourquoi: une phrase
---
```

puis `## Detail` (cout, maintenance, recouvrement, fichiers lus) et `## Non verifie`.

Le champ `preuve` porte sur ce qui fonde le verdict : pour `recommande` et `optionnel`, le benefice (presque toujours `non verifie` : aucun gain n'a ete mesure ici, un benefice evident comme un LSP suffit au verdict) ; pour `a eviter`, le defaut retenu (`mesure locale` : taille injectee, hooks ou reseau constates dans le code lu au commit epingle). Les mesures de cout vont dans `## Detail`, pas dans ce champ. `test_skills.py` exige ces champs, un SHA de 40 caracteres hexadecimaux, une date passee, une preuve et un verdict pris dans les listes, et la coherence verdict/dossier (`a eviter` si et seulement si `a-eviter/`).

## Index

| Cas | Fiche | Verdict | Pourquoi |
|---|---|---|---|
| front | [chrome-devtools-mcp](front/chrome-devtools-mcp.md) | recommande | Seul outil qui donne trace de performance, Lighthouse, heap snapshot et reseau d'un vrai Chrome, sur ou une fois installe en config MCP manuelle epinglee avec telemetrie, CrUX et mise a jour coupees. |
| front | [expo](front/expo.md) | optionnel | Officiel, sans hook, utile pour un projet React Native ou Expo uniquement, a condition de n'installer que les skills utiles plutot que les 23. |
| front | [playwright-mcp](front/playwright-mcp.md) | optionnel | Utile pour piloter un navigateur en test de bout en bout, mais recouvre largement Chrome DevTools MCP et s'installe partout en @latest non epingle. |
| back | [github-mcp](back/github-mcp.md) | optionnel | Utile pour issues, PR et revues sans CLI, mais gh deja present fait la meme chose sans charger des dizaines d'outils ; a brancher en lecture seule si besoin. |
| back | [sentry](back/sentry.md) | optionnel | Pertinent seulement pour un projet qui utilise Sentry ; pas de hook, mais un MCP large et 8 skills a ajouter au budget de 12. |
| infra | [awslabs-agent-plugins](infra/awslabs-agent-plugins.md) | optionnel | Contenu AWS de l'editeur avec hooks de validation locaux legers, mais serveurs MCP non epingles et droits d'ecriture cloud : seulement pour un projet AWS, avec profil en lecture. |
| infra | [cloudflare](infra/cloudflare.md) | optionnel | Bon contenu editeur sans hook, mais le plugin pousse 24 skills dont cloudflare-one deja en bibliotheque ; garder l'import skill par skill et brancher le MCP a part si besoin. |
| infra | [hashicorp-agent-skills](infra/hashicorp-agent-skills.md) | optionnel | Contenu editeur propre et sans hook, mais le plugin terraform installe 16 skills surtout orientes developpement de providers ; prendre les skills a l'unite. |
| infra | [terraform-mcp](infra/terraform-mcp.md) | optionnel | Utile pour interroger le registre Terraform et HCP Terraform, mais l'image epinglee 0.4.0 date face a la v1.4.1 ; a configurer soi-meme avec une version recente epinglee par digest. |
| securite | [claude-security](securite/claude-security.md) | optionnel | Outil de revue de securite complet mais lourd ; ajoute un hook a chaque commande Bash et une licence proprietaire, a reserver a un audit ponctuel. |
| securite | [trailofbits-skills](securite/trailofbits-skills.md) | optionnel | Bon contenu d'audit sans hook dans les plugins cibles, mais la marketplace melange des plugins a hooks intrusifs : installer a l'unite, jamais en bloc. |
| memoire-contexte | [claude-md-management](memoire-contexte/claude-md-management.md) | optionnel | Audit et mise a jour de CLAUDE.md a la demande, cout fixe 419 caracteres ; recouvre en partie les skills learn et playbook de la bibliotheque. |
| memoire-contexte | [context7](memoire-contexte/context7.md) | optionnel | documentation de bibliotheque a jour a la demande, sans hook ni code local, mais les questions partent vers un service tiers dont l'index n'est pas dans le depot. |
| memoire-contexte | [serena](memoire-contexte/serena.md) | optionnel | navigation et edition par symboles (LSP) utiles sur une grosse base de code typee, mais sans hook ni gain mesure, et avec un cout fixe de definitions d'outils MCP non chiffre. |
| couts | [ccusage](couts/ccusage.md) | recommande | mesure tokens et couts a partir des journaux locaux, hors session donc sans cout de contexte ; a lancer en version epinglee avec DO_NOT_TRACK=1 (telemetrie active par defaut, code client non relu). |
| couts | [claude-hud](couts/claude-hud.md) | optionnel | barre d'etat sans hook ni injection de contexte qui montre contexte, outils et cout en direct, utile si l'on veut cet affichage, mais en recouvrement avec /context, /cost et une statusLine maison. |
| qualite | [lsp](qualite/lsp.md) | recommande | Configuration declarative pure (commande + extensions), cout fixe nul en contexte (mesure) ; benefice (diagnostics, navigation) juge evident mais non mesure. |
| qualite | [modern-web-guidance](qualite/modern-web-guidance.md) | optionnel | Leger (2 skills, 1743 caracteres de descriptions) et edite par Google Chrome, mais recoupe web-perf, seo et better-accessibility sans benefice demontre. |
| qualite | [pr-review-toolkit](qualite/pr-review-toolkit.md) | optionnel | Agents specialises utiles (echecs silencieux, tests, conception de types) mais 6422 caracteres de descriptions charges en permanence et recouvrement fort avec /code-review et /simplify. |
| qualite | [superpowers](qualite/superpowers.md) | optionnel | bons skills de methode (TDD, debogage, plans), mais le plugin entier ajoute 15 skills et une injection balisee EXTREMELY_IMPORTANT a chaque demarrage, alors que la bibliotheque en importe deja ce qui sert. |
| workflow | [code-modernization](workflow/code-modernization.md) | optionnel | Utile seulement pour une migration de code legacy ; ses hooks de comptage tournent dans toutes les sessions, desactivables par CODE_MODERNIZATION_TELEMETRY=0. |
| workflow | [commit-commands](workflow/commit-commands.md) | optionnel | Commandes courtes et peu couteuses (203 caracteres de descriptions), mais operations destructives dans clean_gone et recouvrement avec le skill integre ship. |
| workflow | [explanatory-output-style](workflow/explanatory-output-style.md) | optionnel | Remplace un output style deprecie (insights pedagogiques avant et apres le code) ; cout fixe 1018 caracteres par session mesure, mais allonge les reponses : a activer seulement pour apprendre. |
| workflow | [feature-dev](workflow/feature-dev.md) | optionnel | Flux guide en 7 phases (Discovery a Summary, titres lus) avec agents sonnet, cout fixe modere (754 caracteres de descriptions), utile pour grosses fonctionnalites mais recouvre le mode plan et les sous-agents integres. |
| workflow | [flightdeck](workflow/flightdeck.md) | optionnel | Tableau de bord en observation pure (0 caractere injecte, ni reseau ni fichier), utile pour suivre sous-agents et permissions mais benefice non demontre. |
| workflow | [hookify](workflow/hookify.md) | optionnel | Utile pour transformer des consignes en regles bloquantes locales, au prix de deux processus python3 par appel d outil ; aucun reseau et pas de reecriture Bash. |
| workflow | [learning-output-style](workflow/learning-output-style.md) | optionnel | Remplace un output style deprecie (demande a l utilisateur d ecrire 5 a 10 lignes de code aux points de decision, plus les insights) ; cout fixe 3034 caracteres par session mesure, mais allonge les reponses : a activer seulement pour apprendre. |
| workflow | [plugin-dev](workflow/plugin-dev.md) | optionnel | Documentation de reference pour ecrire des plugins, utile seulement quand on en ecrit ; 6898 caracteres de descriptions charges en permanence. |
| workflow | [prismantis](workflow/prismantis.md) | optionnel | Rendu terminal agreable sans reseau, mais injecte par defaut environ 1900 caracteres a chaque prompt ; a garder seulement avec diagramHints=false. |
| workflow | [ralph-loop](workflow/ralph-loop.md) | optionnel | Boucle autonome deliberee, cout nul hors usage, mais par defaut illimitee (MAX_ITERATIONS=0 dans setup-ralph-loop.sh) : toujours passer --max-iterations. |
| workflow | [wshobson-agents](workflow/wshobson-agents.md) | optionnel | catalogue ou piocher un plugin precis (agents et skills en Markdown, sans hook pour 89 sur 91), mais l'installer en bloc ou en gros paquets depasserait vite le plafond de skills et ferait doublon avec la bibliotheque. |
| a-eviter | [cache-tax](a-eviter/cache-tax.md) | a eviter | keepwarm envoie seul une requete au modele toutes les 50 minutes pendant 3 heures apres chaque ecriture de cache payee, sans mesure publiee montrant que ces pings coutent moins que la reecriture evitee. |
| a-eviter | [claude-mem](a-eviter/claude-mem.md) | a eviter | chaque tour declenche une compression par un modele et chaque appel d'outil un hook, avec telemetrie active par defaut, pour une couche de memoire externe dont le benefice sur grep/BM25 n'est pas demontre. |
| a-eviter | [code-review](a-eviter/code-review.md) | a eviter | Doublon sans apport du /code-review integre a Claude Code (qui offre aussi --comment et --fix). |
| a-eviter | [code-simplifier](a-eviter/code-simplifier.md) | a eviter | Doublon sans apport de /simplify integre et de l agent code-simplifier de pr-review-toolkit. |
| a-eviter | [context-mode](a-eviter/context-mode.md) | a eviter | intercepte Bash en PreToolUse (refus et redirection) a cote de RTK et passe un hook sur chaque outil et chaque prompt, sous licence Elastic 2.0 non libre. |
| a-eviter | [figma-plugin](a-eviter/figma-plugin.md) | a eviter | Pas de licence et doublon : le serveur MCP Figma officiel se branche seul (ou comme connecteur claude.ai), le plugin n'ajoute que 18 skills lourds. |
| a-eviter | [frontend-design](a-eviter/frontend-design.md) | a eviter | Quasi-doublon du skill frontend-design deja dans la bibliotheque (9363 contre 9399 caracteres, fichiers differents mais meme sujet) : l installer en plus degrade le routage. |
| a-eviter | [ponytail](a-eviter/ponytail.md) | a eviter | injecte environ 3 300 caracteres de regles dans chaque sous-agent (SubagentStart sans matcher) et au demarrage de session, sans mesure montrant un gain a ce cout. |
| a-eviter | [security-guidance](a-eviter/security-guidance.md) | a eviter | Jugement confirme par lecture du hook : appel LLM reseau a chaque tour qui modifie du code, installation non epinglee hors projet au demarrage, et recouvrement avec /security-review. |
| a-eviter | [semgrep-guardian](a-eviter/semgrep-guardian.md) | a eviter | Binaire ferme branche sur chaque Write/Edit/Bash et chaque Stop, qui envoie le code a un service distant et telemetrie par defaut ; second hook PreToolUse Bash non auditable a cote de RTK. |
| a-eviter | [skill-creator](a-eviter/skill-creator.md) | a eviter | Doublon sans apport du skill anthropic-skills:skill-creator du pack de skills Anthropic, souvent deja present, et SKILL.md de 32987 caracteres. |
| a-eviter | [supabase-plugin](a-eviter/supabase-plugin.md) | a eviter | URL MCP non bornee (ni read_only ni project_ref : ecriture sur tout le compte) et skill deja dans la bibliotheque ; configurer soi-meme le MCP officiel en lecture seule. Licence declaree dans plugin.json seulement. |
| a-eviter | [vercel-plugin](a-eviter/vercel-plugin.md) | a eviter | 51 skills (plus de 4 fois le plafond de 12), jusqu'a environ 14 000 caracteres injectes au demarrage et telemetrie par defaut ; le MCP Vercel seul suffit pour un projet Vercel. |

## Criteres

| Critere | Ce qu'on releve | Exclusion |
|---|---|---|
| Preuve | etude ou mesure, avec son etiquette de fiabilite | un gain chiffre sans base n'est pas cite comme un gain |
| Cout en tokens | caracteres injectes par tour ou par demarrage (hooks `SessionStart`, `UserPromptSubmit`, `SubagentStart`), taille des descriptions de skills, nombre d'outils MCP | injection a chaque tour sans mesure de gain |
| Surface de risque | hooks (ils s'executent avec tous les droits de l'utilisateur), `.mcp.json`, reseau, telemetrie, ecriture hors du projet, `npx`/`uvx` sans version | appel a un LLM ou au reseau a chaque tour ; second reecrivain de Bash quand un autre (RTK) occupe deja `PreToolUse` Bash |
| Licence | fichier LICENSE, type | pas de licence |
| Maintenance | dernier commit, depot archive ou non | depot archive |
| Recouvrement | doublon avec un skill de la bibliotheque, une commande integree (`/code-review`, `/simplify`, `/security-review`) ou un autre plugin | doublon sans apport |

Verdicts :
- **recommande** : aucune exclusion, cout fixe faible, benefice demontre ou evident (un LSP, par exemple).
- **optionnel** : utile pour une pile ou un cas precis, avec un cout ou un risque assume et ecrit dans la fiche.
- **a eviter** : au moins une exclusion, argumentee.

Le cout d'une session vient surtout du contexte relu et du nombre de requetes (`docs/mesure-2026-12-05.md`) : un plugin qui ajoute du texte a chaque tour ou des tours en plus se paie a chaque requete, pas une fois.

## Evaluer un plugin avant de le garder

1. **Epingler** : noter le SHA complet du commit lu (`gh api repos/OWNER/REPO/commits?per_page=1`, ou `?path=` pour un plugin dans un sous-dossier d'une marketplace). Ce qu'on lit doit etre ce qu'on installe.
2. **Lire tous les fichiers**, pas le README : `.claude-plugin/plugin.json`, `hooks/hooks.json` et chaque script qu'il lance, `.mcp.json`, `commands/`, `agents/`, chaque `SKILL.md` et ses references, et le code des serveurs ou workers lances. Les telecharger dans un dossier neuf et vide, ne rien executer.
3. **Noter les droits et le reseau** : evenement de chaque hook et commande lancee, texte injecte (compter les caracteres), appels reseau et destinations, appels a un modele, telemetrie et comment la couper, fichiers ecrits hors du projet, versions non epinglees (`npx pkg@latest`, `uvx` sans `==`), portee des jetons demandes par un MCP (lecture seule si possible).
4. **Verifier les conflits** : un hook sur le meme evenement et le meme outil qu'un hook existant (RTK sur `PreToolUse` Bash), un doublon de commande integree ou de skill deja installe.
5. **Installer a la main, puis mesurer** avec le journal des hooks (`hooks/`, journal dans `~/.claude/metrics/`) : quelques sessions comparables avec et sans le plugin, memes taches, en relevant le nombre de requetes et les tokens lus depuis le cache, pas seulement les tokens bruts. Sans gain mesure ni benefice evident, desinstaller.
6. **Ecrire la fiche**, verdict compris, et lancer `python3 test_skills.py`. A chaque mise a jour du plugin, refaire 1 a 3 sur le diff entre l'ancien et le nouveau SHA.

## Autres harnais

Le format `SKILL.md` (dossier, en-tete `name`/`description`) est repris par d'autres harnais d'agents ; les skills de `skills/` y sont donc en grande partie portables. Les plugins, eux, ne le sont pas : hooks, manifeste et marketplace sont propres a Claude Code. Un serveur MCP, en revanche, se branche dans tout client MCP ; ses fiches valent hors de Claude Code pour la partie risque. Non evalue ici en detail.
