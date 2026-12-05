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

## Ajouter un skill

1. `skills/<nom>/SKILL.md` avec `name`, `description` (quand l'utiliser) et `tags: a, b` (categories : `general`, `infra`, `backend`, `architecture`, `security`, `process`, `knowledge`).
2. Rien de specifique a un projet, aucun secret.
3. `python3 test_skills.py`, puis commit.

## Skills externes

Avant d'importer un skill tiers : lire tout son contenu (SKILL.md et scripts), noter la source et la licence dans `skills/<nom>/SOURCE.md`. Pas d'import a l'aveugle.

## Contenu

Skills ecrits ici : `learn`, `playbook`, `okf-bundle`, `secrets-hygiene`, `conventions`, `adr`.

Skills importes (copie epinglee, licence et source dans `SOURCE.md` de chacun) :
- Matt Pocock, MIT, commit `58af1d7` : `writing-for-agents`, `grilling`, `grill-me`, `handoff`, `diagnosing-bugs`, `tdd`.
- Cloudflare, Apache-2.0, commit `47dfc2c` : `cloudflare-one`, `cloudflare-tunnel`, `cloudflare-waf`.
- RinDig (Jake Van Clief), MIT, commit `8bc2f56` : `icm-architect` (methode ICM : dossiers comme architecture d'agent ; lourd, ~3k tokens a l'entree et ~7k avec ses references, a n'utiliser que pour structurer un gros dossier ; le `playbook` en reprend le contrat d'etape).

Modeles dans `templates/`. Rapport de recherche (outils, formats, reduction de tokens) : `docs/recherche-2026-12-04.md`.
