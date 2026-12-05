# Passation du 2026-12-05 : etat de la bibliotheque skills

Ce document permet de reprendre sans relire la session. Rien de ce qui suit n'est commite.

## 1. Etat git

- HEAD : `3f9f33e` (import d'icm-architect, playbook a contrat d'etape). Poussé.
- Non commite, en deux blocs :
  1. **Garde-fous** (fichiers modifies) : `README.md`, `skills.py`, `skills/learn/SKILL.md`, `skills/learn/scripts/evolve.py`, `skills/cloudflare-one/{SKILL.md,SOURCE.md}`, `skills/writing-for-agents/SOURCE.md`, `templates/playbook.md`, `test_skills.py`.
  2. **Nouveautes** (non suivies) : `setups.json`, `skills/stack-setup/` et 10 imports : `codebase-design`, `research`, `pr`, `frontend-design`, `web-design-guidelines`, `docker-build-strategies`, `docker-compose-patterns`, `supabase-postgres-best-practices`, `gha-security-review`, `terraform-style-guide`.
- Le classifieur de permissions a refuse un `git commit` + `git push` lance par l'agent. A faire par Victor, ou a re-autoriser explicitement. Plan de commits suggere : (a) garde-fous, (b) imports, (c) stack-setup (setups.json, `skills.py detect/setup`, skill `stack-setup`, tests). `README.md`, `skills.py` et `test_skills.py` melangent plusieurs blocs : committer en un seul si la separation est trop couteuse.
- Dossier parasite a supprimer : `.playwright-mcp/` a la racine (artefact de navigateur d'un agent, 2 fichiers).
- Verifie : `python3 test_skills.py` affiche `ok` (24+ skills routables, avertissements de taille sur 8 imports lourds, attendus).

## 2. Ce qui a ete fait cette session

- Import d'`icm-architect` (RinDig, MIT, `8bc2f56`) et playbook reecrit autour du contrat d'etape ICM (entrees exactes, "Ne PAS charger", un seul check `pass`/`fail:`).
- Recherche sur les etudes (tokens, memoire persistante dont Hermes, boucles d'auto-amelioration, architectures, navigation de code). Rapport : `docs/recherche-2026-12-04.md` est l'ancien ; le nouveau est dans le scratchpad (voir section 5).
- 9 garde-fous appliques (voir le rapport) : section "A ne pas faire", `learn` en deltas avec accord humain, controle d'import (SOURCE.md + SHA 40 hex), detecteur d'injection, budget des descriptions, plafonds de taille et de nombre, supersession OKF, plafond de journal, poids des imports lourds.
- Import de 10 skills prioritaires (voir section 1), tous lus en entier.
- Couche de selection par stack : `setups.json`, `skills.py detect [--dir D]` et `skills.py setup`, skill `stack-setup`, tests. A relire avant commit (voir section 4).
- Rapport hooks ecrit (46,6 Ko) : a relire, rien n'est installe.

## 3. Decisions prises (a contester si besoin)

- `codebase-design` : `DESIGN-IT-TWICE.md` ecarte (lance 3+ sous-agents ; la recherche ne trouve aucun gain moyen au multi-agent).
- `research` : importe tel quel malgre son sous-agent en arriere-plan, note dans son SOURCE.md.
- `gha-security-review` : `allowed-tools` reduit de `Read Grep Glob Bash Task` a `Read Grep Glob`. Les 9 exceptions du detecteur (`SUSPECT_OK`) couvrent ses exemples d'attaque et les chemins de `docker-build-strategies`.
- `docker-compose-patterns` : une ligne ajoutee apres `env_file:` qui renvoie a `secrets-hygiene`.
- `supabase-postgres-best-practices` : description reecrite (834 a 299 caracteres).
- `web-design-guidelines` : licence MIT declaree dans le README du depot seulement ; fichier NOTICE ajoute.
- `terraform-style-guide` : MPL-2.0, copyleft au niveau du fichier ; LICENSE a garder avec le skill.
- Fable 5.2 reserve a l'architecture ; le reste en Opus 5.5 effort moyen (les agents Fable ont consomme 144 000 a 312 000 tokens chacun).

## 4. A faire ensuite, par ordre

1. Supprimer `.playwright-mcp/`, relancer `python3 test_skills.py`, relire `git diff`, committer.
2. Noter dans les `SOURCE.md` les audits skills.sh (pages `/security/...` lues le 2026-12-05) :
   - `docker-build-strategies` : Snyk FAIL (risque 0.10 "low"), constat sur une verification d'`evals/` qui ecrit une phrase de passe en clair ; `evals/` n'est pas dans notre copie.
   - `docker-compose-patterns` : Snyk WARN (medium 0.30), documente `down -v` et `volume prune` avec consigne de confirmation explicite.
   - `gha-security-review` : Gen FAIL critique et Socket WARN, tous les constats decrivent des attaques documentees ; audit du 2026-09-30, version possiblement differente de notre SHA `a582c51` ; on ne sait pas quel fichier FileRep signale.
3. Decider : "defanger" `hackmoltrepeat.com` (24 occurrences dans `gha-security-review`), modification de plus du texte importe.
4. Relire le rapport hooks et decider d'un dossier `hooks/` (fragment `settings.json` a imprimer par `skills.py`) ; les hooks executent des commandes arbitraires, donc supply-chain a verifier avant toute distribution.
5. Verifier la regle `references/security-rls-performance.md` ligne 50 de `supabase-postgres-best-practices` (revoque EXECUTE puis utilise la fonction ; probablement un "permission denied").
6. Relancer, en Opus effort moyen avec plafond d'environ 60 appels d'outils, les recherches approfondies qui ont ete coupees : infra/devops (Kubernetes, CI/CD, observabilite), backend/donnees/qualite, frontend/transverse. Aucun rapport n'a ete ecrit pour ces trois recherches.
7. Decider des conditionnels de la liste (non importes) : `accessibility` (addyosmani), `vercel-composition-patterns`, `domain-modeling` (conflit avec notre `adr` sur la suppression des ADR remplaces), skills Matt Pocock restants.

## 5. Ou sont les rapports

Dans le scratchpad de session (peut etre vide par un redemarrage) : `/private/tmp/claude-501/s/609450994202/scratchpad/reports/`
- `Optimiser agents mémoire et contexte.md` (rapport principal, 6 000 mots)
- `Skills et plugins par cas d'usage.md`
- `Hooks contexte et tokens.md`
- `rapport-agents-contexte.html` (version lisible du rapport principal)

Notes de recherche et verifications : `/private/tmp/claude-501/s/609450994202/scratchpad/research_notes/Optimiser agents mémoire et contexte/`. A copier dans `docs/` avant un redemarrage si on veut les garder.

## 6. Limites connues

- Les chiffres des etudes sont des resultats d'auteurs ou d'editeurs, sans replication independante ; plusieurs articles ne sont connus que par leur resume.
- Les compteurs d'installations de skills.sh sont des signaux faibles (installations en bloc, ~600 000 pour des skills de `misc` gelés).
- Les agents ont ete interrompus par la limite d'usage de 5 heures : cinq agents ont ete coupes en cours de travail (architecture, hooks, un audit d'outils de hooks, deux recherches). Leurs fichiers deja ecrits sont sur disque ; rien d'autre n'est garanti complet.
- Le detecteur d'injection est un garde-fou a motifs connus, pas une defense.
