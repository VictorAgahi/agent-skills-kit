# agent-skills-kit

Bibliotheque de skills pour agents de code (format `SKILL.md`, Claude Code et harnais compatibles), avec un selecteur par pile technique, des hooks de mesure et un catalogue de plugins evalues. Chaque choix est argumente et chaque chiffre porte son niveau de preuve.

[![CI](https://github.com/VictorAgahi/agent-skills-kit/actions/workflows/test.yml/badge.svg)](https://github.com/VictorAgahi/agent-skills-kit/actions) Licence : MIT pour le code ecrit ici, licence d'origine pour chaque import.

## Pourquoi ce depot

Installer beaucoup de skills coute du contexte, ajoute du texte tiers a chaque session et, selon plusieurs preprints, degrade le choix du bon skill au-dela de 20 a 30. Ce depot prend le parti inverse :

- **Un catalogue, pas un paquet.** La bibliotheque contient plus de 50 skills, mais un projet n'en recoit que le socle et ce que sa pile justifie (12 au plus, par convention).
- **Imports epingles et lus.** Tout skill tiers est copie a un commit precis (SHA de 40 caracteres), lu en entier, avec sa source, sa licence et ses modifications dans `SOURCE.md`.
- **Mesure plutot qu'annonce.** Les gains se mesurent (`measure.py`, journal des hooks) ; ceux qui ne le sont pas sont marques comme tels.
- **Rien d'implicite.** Aucune commande n'installe de hook ni de plugin comme effet de bord.

## Demarrage rapide

Le chemin `~/Developer/skills` est celui qu'attendent le skill `stack-setup` et `AGENTS.md`.

```bash
git clone https://github.com/VictorAgahi/agent-skills-kit.git ~/Developer/skills
cd mon-projet
python3 ~/Developer/skills/skills.py detect        # lecture seule : piles reconnues, preuves, skills proposes
python3 ~/Developer/skills/skills.py setup         # installe la proposition apres confirmation
```

Aucune dependance : Python 3 standard. Les skills sont copies dans `<projet>/.claude/skills/` et suivis dans `.skills-lock.json`.

## Contenu

| Dossier | Role |
|---|---|
| `skills/` | 7 skills ecrits ici et plus de 40 imports epingles |
| `skills.py` | selecteur : `list`, `add`, `update`, `detect`, `setup`, `hooks` |
| `setups.json` | detection par pile (fichiers, dependances npm, manifestes) et skills associes |
| `hooks/` | scripts de mesure du contexte et des tokens, jamais installes automatiquement |
| `plugins/` | catalogue de plugins Claude Code evalues sur criteres ecrits, et procedure d'evaluation |
| `templates/` | modeles (bundle de connaissance OKF, playbook) |
| `docs/` | recherche, mesures, notes de travail |
| `AGENTS.md` | mode d'emploi court pour un agent |
| `test_skills.py`, `measure.py` | controles (CI) et mesures reproductibles |

## Selecteur

```bash
python3 ~/Developer/skills/skills.py list                        # le catalogue
python3 ~/Developer/skills/skills.py detect --with architecture  # ajouter un setup sans detection
python3 ~/Developer/skills/skills.py setup --skip infra-docker --only base frontend
python3 ~/Developer/skills/skills.py add adr grilling            # un skill hors proposition, par son nom
python3 ~/Developer/skills/skills.py add adr --link              # lien symbolique au lieu d'une copie
python3 ~/Developer/skills/skills.py update                      # met a jour les copies non modifiees
```

- Socle (`base`) : `learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`.
- Setups detectes : `frontend`, `backend`, `postgres`, `infra-docker`, `terraform`, `github-actions`, `cloudflare`, `security`, `angular`, `vue`, `svelte`, `nextjs`, `fastapi`, `android-compose`, `swiftui`, `dbt`, `kubernetes`, `prometheus`, `release-please`.
- Setups a demander par `--with` : `architecture`, `cloudflare-zero-trust`, `frontend-quality`, `performance`, `api-design`, `ci-efficiency`, `review-and-docs`, `research`.
- Chaque setup de `setups.json` declare `detect` (`files` : motifs de fichiers, `supabase/` pour un dossier ; `npm` : noms exacts de dependances de `package.json` ; `deps` : mots entiers cherches dans les autres manifestes), `skills` et `plugins` (notes affichees, jamais installees).
- `detect` lit la racine et deux niveaux de dossiers (hors dossiers caches sauf `.github`, `node_modules` et builds) et affiche la preuve de chaque detection, pour ecarter un faux positif par `--skip`.
- `setup` installe comme `add` sans `--force` : un skill deja present, ou modifie localement, n'est jamais ecrase. `--only` et `--skip` ne font que filtrer la proposition.
- Eviter `add --tag` : un tag installe tout, y compris hors pile (`add` avertit au-dela de 12 skills).
- A installer par leur nom, a la demande : `handoff`, `grilling`, `grill-me`, `writing-for-agents`, `icm-architect`, `stack-setup`. Imports lourds, jamais dans un lot : `cloudflare-one` (26 139 caracteres a chaque declenchement), `icm-architect` (13 358), `writing-for-agents` (10 905).

## Plugins

`plugins/` classe des plugins Claude Code et des serveurs MCP par cas d'usage (front, back, infra, securite, memoire et contexte, couts, qualite, workflow), avec un dossier `a-eviter/` argumente. Chaque fiche donne le depot, la licence, le commit lu, ce que le plugin installe (skills, hooks, MCP, commandes), ses risques, son niveau de preuve et un verdict. Criteres et procedure d'evaluation : `plugins/README.md`. Rien ne s'y installe automatiquement.

## Hooks

`hooks/` contient sept scripts de contexte et de tokens (journal de mesure, detecteur d'appels repetes, sorties sobres, consigne de compaction, controle de syntaxe, deux optionnels). `skills.py hooks --print` imprime le fragment de reglages sans rien copier ; sans `--print`, la commande copie les scripts dans `~/.claude/hooks/skills/`. Elle n'ecrit jamais dans `settings.json`. Les scripts sont verifies par `SHA256SUMS` et par les tests (ni reseau, ni `eval`). Aucun gain n'est annonce : le journal sert a le mesurer. Voir `hooks/README.md`.

## Ce que disent les mesures

Premiere mesure (`docs/mesure-2026-12-05.md`, reproductible par `python3 measure.py`) :

- A 51 skills aux descriptions distinctes, le choix du bon skill n'est pas moins bon qu'avec la liste de `detect` (31/32 dans les deux cas, 16 taches, un modele : mesure locale, petite).
- Retirer le catalogue de la session ne reduit le cout d'entree que d'environ 1,4 % : le cout vient de la longueur du contexte et du nombre de requetes. `detect` se justifie par la lisibilite et le risque, pas par une economie de tokens.

Regles pour tout chiffre cite ici : un pourcentage d'economie indique sa base, le tarif (avec ou sans cache) et si le succes est constant ; une comparaison releve le nombre de tours et les tokens lus depuis le cache. Protocole avant/apres : `docs/recherche-2026-12-04.md`, section 5. A appliquer d'abord a RTK : son "60 a 90 %" de tokens en moins est une estimation de l'auteur de l'outil, sans banc tiers, et ne se cite pas comme un gain tant qu'il n'est pas mesure selon ces regles.

## Principes de conception

Refus argumentes. La preuve vient d'etudes souvent uniques, sur d'autres depots : ces regles evitent des regressions, elles ne promettent pas de gain.

- Pas de skill genere par un modele sans relecture ligne a ligne (skills auto-generes : -8,1 a -11,5 points, arXiv 2602.12670v4, pairs : poster NeurIPS 2026, protocole confondu).
- Pas d'`AGENTS.md` ni de `CLAUDE.md` genere, ni de visite guidee de l'architecture (cout +20 a 23 % sans gain significatif, arXiv 2602.11988v3, atelier : poster d'atelier ICLR 2026).
- Pas de skill ni de hook qui supprime ou reecrit l'historique en cours de session (moins cher dans 0 evaluation sur 42 avec cache, arXiv 2610.35496, preprint lu en resume, une seule etude).
- Skills, `AGENTS.md` et `CLAUDE.md` se modifient en fin de session : ils sont dans le prefixe mis en cache (documentation d'Anthropic).
- Pas de couche de memoire externe a la place du markdown et de grep (arXiv 2507.05257, pairs : poster ICLR 2026).
- Pas d'orchestration multi-agents par defaut pour du code (-0,3 % en moyenne, arXiv 2512.08296v3, preprint).

## Contribuer

Ajouter un skill :

1. `skills/<nom>/SKILL.md` avec `name`, `description` et `tags: a, b` (categories : `general`, `infra`, `backend`, `frontend`, `architecture`, `security`, `process`, `knowledge`, `docker`, `terraform`, `postgres`, `mobile`, `data`). Pour qu'il soit propose par `detect`, l'ajouter a un setup de `setups.json`.
2. La description dit quoi et quand ("Utiliser quand ..."), commence par des mots distinctifs, vise 300 caracteres et ne depasse jamais 1 024.
3. Rien de specifique a un projet, aucun secret.
4. `python3 test_skills.py` doit finir sur `ok`.

Importer un skill tiers : lire tout son contenu (SKILL.md, references, scripts), le copier a un commit precis et ecrire `skills/<nom>/SOURCE.md` (depot, SHA de 40 caracteres, licence, mention "Lu en entier", modifications). Garder son fichier de licence.

Les tests avertissent au-dela de 8 000 caracteres de `SKILL.md` et de 20 skills routables (conventions contre la derive, pas des optimums mesures ; seul 1 024 est une limite du format). Ils echouent si un import n'a pas de `SOURCE.md` complet, si une description depasse 1 024 caracteres ou n'a pas de clause d'usage, si un `SKILL.md` depasse 20 000 caracteres hors exception, si une fiche de plugin est incomplete, ou si un fichier contient un motif suspect (faux positif relu : a declarer par fichier dans `SUSPECT_OK`) (Unicode invisible, phrase d'annulation d'instructions, telechargement envoye a un shell, base64 long, chemin d'identifiants). Ce detecteur est un fil d'alarme sur les mises a jour d'imports, pas une defense : la lecture integrale reste le vrai controle.

## Credits

Imports epingles (commit abrege ici, SHA complet dans chaque `SOURCE.md`, avec la source, les modifications et les points non verifies) :

| Auteur | Depot | Commit | Licence | Skills |
|---|---|---|---|---|
| Matt Pocock | `mattpocock/skills` | `58af1d7`, `4536c43` (`codebase-design`, `research`, `pr`) | MIT | `writing-for-agents`, `grilling`, `grill-me`, `handoff`, `diagnosing-bugs`, `tdd`, `codebase-design`, `research`, `pr` |
| Cloudflare | `cloudflare/skills` | `47dfc2c` | Apache-2.0 | `cloudflare-one`, `cloudflare-tunnel`, `cloudflare-waf`, `web-perf` |
| Jake Van Clief | `RinDig` | `8bc2f56` | MIT | `icm-architect` |
| Anthropic | `anthropics/skills` | `c82f95b` | Apache-2.0 | `frontend-design` |
| Vercel | `vercel-labs/agent-skills`, `vercel/next.js` | `5a37a63`, `51b0760` | MIT | `web-design-guidelines`, `next-performance` |
| Docker | `docker/skills` | `ce4693b` | Apache-2.0 | `docker-build-strategies`, `docker-compose-patterns` |
| Supabase | `supabase/agent-skills` | `c9be0e9` | MIT | `supabase-postgres-best-practices` |
| Sentry | `getsentry/skills` | `a582c51` | Apache-2.0 | `gha-security-review` |
| HashiCorp | `hashicorp/agent-skills` | `5e30fa5` | MPL-2.0 | `terraform-style-guide` |
| Addy Osmani | `addyosmani/agent-skills`, `addyosmani/web-quality-skills` | `57d90c8`, `afa8da9` | MIT | `observability-and-instrumentation`, `api-and-interface-design`, `performance-optimization`, `seo` |
| Jakub Krehel | `jakubkrehel/skills` | `672ae44` | MIT | `better-accessibility`, `better-writing`, `better-colors` |
| Jesse Vincent | `obra/superpowers` | `22f0b46` | MIT | `receiving-code-review` |
| riekelt | `riekelt/technical-writer` | `d6c17be` | MIT | `technical-writing`, `reviewing-technical-prose` |
| GitHub | `github/awesome-copilot` | `43a1165` | MIT | `github-actions-efficiency` |
| bmad-labs | `bmad-labs/skills` | `16381ec` | MIT | `release-please` |
| Grafana | `grafana/skills` | `8fb72a5` | Apache-2.0 | `prometheus` |
| Lukas Niessen | `LukasNiessen/kubernetes-skill` | `34f93c1` | MIT | `kubernetes-skill` |
| Chris Banes | `chrisbanes/skills` | `179a4a5` | Apache-2.0 | `compose-state-and-effects`, `compose-performance`, `compose-ui-testing-patterns`, `kotlin-concurrency-and-flow` |
| Paul Hudson | `twostraws/SwiftUI-Agent-Skill` | `f2920b6` | MIT | `swiftui-pro` |
| dbt Labs | `dbt-labs/dbt-agent-skills` | `b8facde` | Apache-2.0 | `using-dbt-for-analytics-engineering` |
| FastAPI | `fastapi/fastapi` | `0124309` | MIT | `fastapi` |
| Svelte | `sveltejs/ai-tools` | `5c3ad9b` | MIT | `svelte-core-bestpractices` |
| Angular | `angular/angular` | `6d706a2` | MIT | `angular-developer` |
| Vue | `vuejs-ai/skills` | `198f0cd` | MIT | `vue-best-practices` |

Points d'attention notes dans les `SOURCE.md` : `terraform-style-guide` est sous MPL-2.0 (copyleft par fichier, son `LICENSE` accompagne chaque copie) ; `web-design-guidelines` declare MIT dans le README de son depot seulement (texte cite dans `NOTICE`) ; `docker-compose-patterns` conseille un `.env` en clair, `secrets-hygiene` l'emporte ; plusieurs skills frontend se contredisent sur des points mineurs, le plus detaille l'emporte.

## Licence

MIT pour le code et les textes ecrits ici (`LICENSE`). Chaque skill importe reste sous sa licence d'origine.
