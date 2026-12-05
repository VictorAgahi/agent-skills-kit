# Source

- Depot : https://github.com/addyosmani/agent-skills (licence MIT, voir LICENSE)
- Commit epingle : 57d90c8b288b6d87787e6451f24af6e095ef4488
- Chemin d'origine : skills/observability-and-instrumentation
- Lu en entier le 2026-12-05 avant import (SKILL.md, references/shared/observability-checklist.md) : aucun script, aucun hook, aucune telemetrie, aucun appel reseau ni telechargement a l'execution, aucun texte d'injection, aucun emoji ni Unicode invisible. Exemples TypeScript seulement (pino, prom-client, OpenTelemetry), a ecrire par l'agent dans le projet, jamais executes par le skill.
- Modifications : ligne tags ajoutee au frontmatter ; renvois vers des skills absents remappes ou retires : `debugging-and-error-recovery` remplace par `diagnosing-bugs` (SKILL.md, section NOT for), `security-and-hardening` remplace par `secrets-hygiene` (SKILL.md section 3 et checklist, section Structured Logging), puce "Launch-day monitoring ... `shipping-and-launch`" retiree de la section NOT for et derniere phrase de la checklist qui renvoyait a `shipping-and-launch` retiree (pas d'equivalent en bibliotheque) ; le renvoi a `performance-optimization` est garde (importe en meme temps) ; LICENSE copie depuis la racine du depot. Description d'origine gardee (307 caracteres, dit quoi et quand).
- Poids : SKILL.md de 13 742 caracteres ; dossier de 19 812 caracteres (LICENSE compris, SOURCE.md exclu).
