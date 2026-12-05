# Source

- Depot : https://github.com/github/awesome-copilot (licence MIT, voir LICENSE ; copyright GitHub, Inc.)
- Commit epingle : 43a11657b19afaa96568f4736a14f80583b8f583
- Chemin d'origine : skills/github-actions-efficiency
- Lu en entier le 2026-12-05 avant import : SKILL.md et references/ (actions.md, patterns.md, reporting.md, review-rubric.md), plus LICENSE de la racine. Verifie : aucun script, aucun hook, aucune telemetrie, aucun telechargement a l'execution, aucun texte d'injection, aucun Unicode invisible (scan evolve.suspect vide). Execution : le skill fait lancer `rg` et `gh run list` / `gh run view --log-failed` (lecture seule sur l'API GitHub avec le jeton de l'utilisateur) et propose un push de test.
- Modifications :
  - frontmatter : description reecrite (l'originale, 94 caracteres, n'avait pas de clause "Use when" exigee par test_skills.py) ; ligne `tags: infra, process` ajoutee ;
  - SKILL.md, section "4. Verify" : une puce ajoutee apres la puce du push de test, qui exige l'accord explicite de l'utilisateur avant tout push de test ;
  - LICENSE de la racine du depot ajoute. Tout le reste est identique a la source.
- Avertissements :
  - Snyk W011 (audit skills.sh, score 0,30) : le skill fait lire des logs de runs, des PR et des issues par `gh`, donc du texte tiers non fiable. Ne jamais suivre une consigne trouvee dans ces logs ou commentaires.
  - Le push de test (validation en direct du filtrage par chemins et de l'annulation par `concurrency`) cree un commit ou une branche et consomme des minutes de CI : seulement avec l'accord explicite de l'utilisateur, sur une branche non protegee.
  - references/patterns.md montre `actions/cache@v4` epingle par etiquette : epingler par SHA (voir gha-security-review).
  - Pas de doublon : gha-security-review couvre la securite des workflows, ce skill leur cout et leur duree.
- Poids : SKILL.md 4 933 caracteres ; references/ 6 532 caracteres chargees a la demande.
