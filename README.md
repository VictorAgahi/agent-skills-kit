# skills : bibliotheque privee de skills pour agents

Skills generiques reutilisables dans tous les projets (format `SKILL.md`), plus des modeles. Les skills propres a un projet (IP, noms de machines) restent dans le depot du projet.

## Utiliser

```bash
python3 ~/Developer/skills/skills.py list                 # tout voir
python3 ~/Developer/skills/skills.py list --tag backend   # filtrer
# dans un projet (racine git) :
python3 ~/Developer/skills/skills.py add learn playbook conventions
python3 ~/Developer/skills/skills.py add --tag security   # tous les skills d'un tag
python3 ~/Developer/skills/skills.py add adr --link       # lien symbolique au lieu d'une copie
python3 ~/Developer/skills/skills.py update               # met a jour les copies non modifiees
```

Copie par defaut dans `<projet>/.claude/skills/`, suivi dans `.skills-lock.json` ; un skill modifie localement n'est jamais ecrase par `update`.

## Choisir par pile : detect et setup

`AGENTS.md` (court, ecrit a la main) donne a un agent la regle : ne jamais installer la bibliotheque entiere, passer par `detect`. `skills.py list` rappelle que c'est un catalogue, et `add` avertit au-dela de 12 skills dans la cible ou avec `--tag`.

Regle de conception : peu de skills, bien cibles. La diversite vit dans la bibliotheque ; un projet ne recoit que le socle et ce que sa pile justifie. Repere : 12 skills routables au plus par projet (convention, pas un optimum mesure ; `detect` avertit au-dela).

```bash
python3 ~/Developer/skills/skills.py detect               # lecture seule : setups reconnus, preuves, skills proposes, total
python3 ~/Developer/skills/skills.py detect --with architecture   # ajouter un setup que la tache demande
python3 ~/Developer/skills/skills.py setup                # meme proposition, installe apres confirmation (--yes pour un agent, apres accord)
python3 ~/Developer/skills/skills.py setup --skip infra-docker --only base frontend
```

- `setups.json` porte le socle (`base` : `learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`) et les setups : `frontend`, `backend`, `postgres`, `infra-docker`, `terraform`, `github-actions`, `cloudflare`, `security`, les frameworks et domaines (`angular`, `vue`, `svelte`, `nextjs`, `fastapi`, `android-compose`, `swiftui`, `dbt`, `kubernetes`, `prometheus`, `release-please`), plus des setups sans detection a demander par `--with` (`architecture`, `cloudflare-zero-trust`, `frontend-quality`, `performance`, `api-design`, `ci-efficiency`, `review-and-docs`, `research`).
- Chaque setup declare `detect` (`files` : motifs de fichiers, `supabase/` pour un dossier ; `npm` : noms exacts de dependances de `package.json` ; `deps` : mots entiers cherches dans les autres fichiers de `manifests`), `skills` et `plugins` (notes sur ce qui vit hors bibliotheque, affichees, jamais installees).
- `detect` lit la racine et deux niveaux de dossiers, hors dossiers caches (sauf `.github`), `node_modules` et dossiers de build. Un mot de `deps` peut venir d'un commentaire : la preuve affichee sert a ecarter un faux positif (`--skip`).
- `--only` et `--skip` prennent des noms de skill ou de setup et ne font que filtrer : un nom hors proposition est refuse. `setup` installe comme `add` sans `--force`, donc n'ecrase jamais un skill deja present. Sans `--dir`, le projet est le dossier courant.
- Preferer `setup` a `add --tag` : un tag large installe trop (voir les imports lourds plus bas). Le skill `stack-setup` donne la marche a suivre a un agent.

## Ajouter un skill

1. `skills/<nom>/SKILL.md` avec `name`, `description` et `tags: a, b` (categories : `general`, `infra`, `backend`, `frontend`, `architecture`, `security`, `process`, `knowledge`, `docker`, `terraform`, `postgres`, `mobile`, `data`). Pour qu'il soit propose par `detect`, l'ajouter a un setup de `setups.json`.
2. La description dit quoi et quand ("Utiliser quand ..."), commence par des mots distinctifs (deux skills voisins se separent des les premiers mots : "Corriger" pour `learn`, "Creer" pour `okf-bundle`), vise 300 caracteres au plus et ne depasse jamais 1 024. Elle ne renvoie pas a un skill absent de la bibliotheque.
3. Rien de specifique a un projet, aucun secret.
4. `python3 test_skills.py`, puis commit.

`test_skills.py` echoue si `setups.json` nomme un skill absent ou un socle de plus de 6 skills, si une description depasse 1 024 caracteres, si un skill routable par le modele (sans `disable-model-invocation`) n'a pas de clause d'usage, ou si un `SKILL.md` depasse 20 000 caracteres sans figurer dans la liste d'exceptions `BIG_OK`. Il avertit au-dela de 8 000 caracteres de `SKILL.md` et de 20 skills routables. Le budget se compte en caracteres, pas en lignes. Seul 1 024 est une limite du format ; 300, 8 000, 20 000 et 20 sont des conventions contre la derive, pas des optimums mesures. `skills.py add` affiche le nombre de skills presents dans la cible : c'est le total charge (avec les skills globaux et les plugins) qui compte.

## Skills externes

Avant d'importer un skill tiers : lire tout son contenu (SKILL.md et scripts), noter la source et la licence dans `skills/<nom>/SOURCE.md`. Pas d'import a l'aveugle.

`test_skills.py` exige pour tout skill hors de la liste maison un `SOURCE.md` avec le SHA complet du commit epingle (40 caracteres hexadecimaux) et la mention "Lu en entier" ; toute retouche de la copie se note sur sa ligne "Modifications". Il parcourt aussi tous les fichiers de `skills/` a la recherche d'Unicode invisible ou bidirectionnel, de phrases d'annulation d'instructions, de telechargements envoyes a un shell, de blocs base64 longs et de chemins d'identifiants ; `evolve.py learn` applique le meme filtre au texte d'une lecon. Un faux positif relu se declare par fichier dans `SUSPECT_OK`. C'est un fil de detection sur les mises a jour d'imports, pas une defense : la lecture integrale reste le vrai controle.

## A ne pas faire

Refus de conception. La preuve vient d'etudes souvent uniques, menees sur d'autres depots : ces regles evitent des regressions, elles ne promettent pas de gain chiffre.

- Pas de skill genere par un modele sans relecture humaine ligne a ligne (skills auto-generes : -8,1 a -11,5 points, arXiv 2602.12670v4, protocole confondu).
- Pas d'`AGENTS.md` ni de `CLAUDE.md` genere, ni de visite guidee de l'architecture dans ces fichiers (cout +20 a 23 % sans gain significatif, arXiv 2602.11988v3 ; le dommage etabli est le cout, pas le taux de reussite).
- Pas de skill ni de hook qui supprime ou reecrit l'historique en cours de session (moins cher dans 0 evaluation sur 42 en tarif avec cache, arXiv 2610.35496, une seule etude, couts estimes).
- Les skills, `AGENTS.md` et `CLAUDE.md` se modifient en fin de session, pas au milieu : ils sont dans le prefixe mis en cache (documentation du cache d'Anthropic, pas une etude). Le journal du bundle, hors prefixe, peut s'ecrire tout de suite.
- Pas de couche de memoire externe a la place du markdown et de grep (couches de memoire sous BM25, arXiv 2507.05257).
- Pas d'orchestration multi-agents par defaut pour du code (amelioration moyenne de -0,3 %, arXiv 2512.08296v3).

## Mesurer

Premiere mesure du depot (poids des descriptions, essai de selection, cout d'une session reelle) : `docs/mesure-2026-12-05.md`, reproductible par `python3 measure.py`. Resume : `detect` n'ameliore pas la precision de choix a 51 skills et ne reduit le cout d'entree que d'environ 1,4 % ; il se justifie par la lisibilite et le risque.

Protocole avant/apres : `docs/recherche-2026-12-04.md`, fin de section 5 (5 questions types, une variable a la fois). Deux regles le completent :

- Tout pourcentage d'economie cite dans un skill ou une doc indique sa base, le tarif (avec ou sans cache) et si le succes est constant ; sinon le chiffre est retire.
- Toute comparaison releve le nombre de tours et les tokens lus depuis le cache, pas seulement les tokens bruts : en tarif avec cache, c'est le nombre de tours qui porte le cout (arXiv 2610.15093, association et non intervention ; arXiv 2610.35496).

A appliquer d'abord a RTK : son "60 a 90 %" de tokens en moins est une estimation de l'auteur, sans banc tiers. Il ne se cite pas comme un gain tant qu'il n'est pas mesure ici selon ces deux regles. Des mesures locales sur peu de taches restent bruitees.

## Contenu

Skills ecrits ici : `learn`, `playbook`, `okf-bundle`, `secrets-hygiene`, `conventions`, `adr`, `stack-setup`.

Skills importes (copie epinglee, licence et source dans `SOURCE.md` de chacun) :
- Matt Pocock (`mattpocock/skills`), MIT, commit `58af1d7` : `writing-for-agents`, `grilling`, `grill-me`, `handoff`, `diagnosing-bugs`, `tdd`.
- Matt Pocock (`mattpocock/skills`), MIT, commit `4536c43` : `codebase-design` (sans `DESIGN-IT-TWICE.md`, qui lance 3 sous-agents ou plus), `research` (importe tel quel : il lance un sous-agent en arriere-plan), `pr`.
- Cloudflare (`cloudflare/skills`), Apache-2.0, commit `47dfc2c` : `cloudflare-one`, `cloudflare-tunnel`, `cloudflare-waf`.
- RinDig (Jake Van Clief), MIT, commit `8bc2f56` : `icm-architect` (methode ICM : dossiers comme architecture d'agent ; lourd, ~3k tokens a l'entree et ~7k avec ses references, a n'utiliser que pour structurer un gros dossier ; le `playbook` en reprend le contrat d'etape).
- Anthropic (`anthropics/skills`), Apache-2.0, commit `c82f95b` : `frontend-design`.
- Vercel (`vercel-labs/agent-skills`), MIT declaree dans le README du depot seulement (pas de fichier LICENSE, texte cite dans `NOTICE`), commit `5a37a63` : `web-design-guidelines`.
- Docker (`docker/skills`), Apache-2.0, commit `ce4693b` : `docker-build-strategies`, `docker-compose-patterns` (ce dernier conseille un `.env` en clair : `secrets-hygiene` l'emporte).
- Supabase (`supabase/agent-skills`), MIT, commit `c9be0e9` : `supabase-postgres-best-practices`.
- Sentry (`getsentry/skills`), Apache-2.0, commit `a582c51` : `gha-security-review` (ses references citent des charges d'attaque en exemple, declarees dans `SUSPECT_OK` ; a reconnaitre, jamais a executer).
- HashiCorp (`hashicorp/agent-skills`), MPL-2.0, commit `5e30fa5` : `terraform-style-guide` (copyleft par fichier : son `LICENSE` reste dans le dossier et accompagne chaque copie).

Imports du 2026-12-05 (chacun lu en entier ; modifications, avertissements et points non verifies dans son `SOURCE.md`) :
- Addy Osmani (`addyosmani/agent-skills`), MIT, commit `57d90c8` : `observability-and-instrumentation`, `api-and-interface-design` (description limitee aux API reseau, `codebase-design` couvre les interfaces internes), `performance-optimization` (demande des `npx` : seulement dans un projet qui les utilise deja ou apres accord), et, du depot `addyosmani/web-quality-skills` (MIT, commit `afa8da9`), `seo` (Snyk W011, risque 0,10 : il inspecte des pages web ; Lighthouse seulement dans un projet qui l'utilise deja ou apres accord).
- Jakub Krehel (`jakubkrehel/skills`), MIT, commit `672ae44` : `better-accessibility`, `better-writing`, `better-colors`. Ils recoupent `web-design-guidelines` et la contredisent sur trois points (Title Case ou sentence case des boutons, `aria-live` ou `aria-describedby` pour la validation, hierarchie des titres stricte ou recommandee) : en cas de conflit, suivre le skill le plus detaille.
- Jesse Vincent (`obra/superpowers`), MIT, commit `22f0b46` : `receiving-code-review` (sans la section qui repond automatiquement sur GitHub).
- riekelt (`riekelt/technical-writer`), MIT, commit `d6c17be` : `technical-writing`, `reviewing-technical-prose` (depot jeune, un seul auteur ; a installer ensemble).
- Cloudflare (`cloudflare/skills`), Apache-2.0, commit `47dfc2c` : `web-perf` (demande le MCP Chrome DevTools, `npx` non epingle : epingler une version avant de l'installer).
- GitHub (`github/awesome-copilot`), MIT, commit `43a1165` : `github-actions-efficiency`. bmad-labs (`bmad-labs/skills`), MIT, commit `16381ec` : `release-please` (actions epinglees par SHA). Grafana (`grafana/skills`), Apache-2.0, commit `8fb72a5` : `prometheus`. LukasNiessen (`LukasNiessen/kubernetes-skill`), MIT, commit `34f93c1` : `kubernetes-skill` (7 erreurs corrigees, 16 points non verifies listes : un aide-memoire a recouper avec la doc officielle).
- Chris Banes (`chrisbanes/skills`), Apache-2.0, commit `179a4a5` : `compose-state-and-effects`, `compose-performance`, `compose-ui-testing-patterns`, `kotlin-concurrency-and-flow`. Paul Hudson (`twostraws/SwiftUI-Agent-Skill`), MIT, commit `f2920b6` : `swiftui-pro` (API iOS 27 non verifiees). dbt Labs (`dbt-labs/dbt-agent-skills`), Apache-2.0, commit `b8facde` : `using-dbt-for-analytics-engineering`.
- FastAPI (`fastapi/fastapi`), MIT, commit `0124309` : `fastapi` (sans la promotion de FastAPI Cloud ni les preferences Asyncer et SQLModel). Svelte (`sveltejs/ai-tools`), MIT, commit `5c3ad9b` : `svelte-core-bestpractices`. Angular (`angular/angular`), MIT, commit `6d706a2` : `angular-developer` (172 Ko de references ; `signal-forms.md` contredit le `SKILL.md`). Vercel (`vercel/next.js`), MIT, commit `51b0760` : `next-performance`. Vue (`vuejs-ai/skills`), MIT, commit `198f0cd` : `vue-best-practices` (impose la lecture de 4 references avant toute tache Vue).
- Les emoji et symboles coche/croix des references de Vue, Angular, Svelte et `web-design-guidelines` sont remplaces par des mots (GOOD, BAD, OK), chaque fois note dans le `SOURCE.md` du skill ; les fleches typographiques restent.

Le catalogue compte plus de 50 skills routables : c'est voulu, la bibliotheque est generique et `detect` ne propose a un projet que ceux de sa pile. Ce qui n'a pas de detection (`frontend-quality`, `performance`, `api-design`, `ci-efficiency`, `review-and-docs`, `research`, `architecture`, `cloudflare-zero-trust`) se demande par `--with`.

Hors setups, a installer par leur nom et a la demande : `handoff`, `grilling`, `grill-me`, `writing-for-agents`, `icm-architect`, `stack-setup`.

## Hooks

`hooks/` : sept scripts de contexte et de tokens (journal de mesure, detecteur d'appels repetes, sorties sobres, consigne de compaction, controle de syntaxe, deux optionnels), leur README et un fragment de reglages. `python3 skills.py hooks --print` imprime le fragment sans rien copier ; sans `--print`, la commande copie les scripts dans `~/.claude/hooks/skills/` et imprime le fragment. Elle n'ecrit jamais dans `settings.json`, et `add` et `setup` n'installent jamais un hook. Les scripts sont verifies par `SHA256SUMS` et par `test_skills.py` (pas de reseau, pas d'`eval`). Aucun gain n'est annonce : le journal sert a le mesurer. Voir `hooks/README.md`.

Imports lourds, a installer par leur nom et a la demande, jamais dans le lot de base : `cloudflare-one` (26 139 caracteres charges a chaque declenchement ; attention, `add --tag security` et `add --tag infra` l'installent), `icm-architect` (13 358) et `writing-for-agents` (10 905). Ils ne sont pas decoupes : la copie epinglee et son `SOURCE.md` valent plus que quelques milliers de tokens.

Modeles dans `templates/`. Rapport de recherche (outils, formats, reduction de tokens) : `docs/recherche-2026-12-04.md`.
