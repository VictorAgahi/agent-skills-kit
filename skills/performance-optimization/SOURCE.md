# Source

- Depot : https://github.com/addyosmani/agent-skills (licence MIT, voir LICENSE)
- Commit epingle : 57d90c8b288b6d87787e6451f24af6e095ef4488
- Chemin d'origine : skills/performance-optimization
- Lu en entier le 2026-12-05 avant import (SKILL.md, references/optimization-patterns.md, references/shared/performance-checklist.md, lignes longues comprises) : aucun script, aucun hook, aucune telemetrie, aucun texte d'injection, aucun emoji ni Unicode invisible. A noter : le skill propose a l'agent des commandes `npx` qui telechargent et executent un paquet npm (`npx bundlesize`, `npx --package=@lhci/cli lhci autorun` dans SKILL.md ; `npx lighthouse`, `npx webpack-bundle-analyzer`, `npx vite-bundle-visualizer`, `npx bundlesize` dans la checklist) : gardees, a ne lancer que dans un projet qui les utilise deja ou apres accord. Audit Snyk W013 "modify system services" (risque 0,10) juge faux positif : creation d'index et gate CI decrits, rien d'irreversible lance par le skill. Un lien documentaire vers developer.chrome.com (CrUX Vis), aucun appel reseau a l'execution.
- Modifications : ligne tags ajoutee au frontmatter ; LICENSE copie depuis la racine du depot. Rien d'autre : moitie frontend (Core Web Vitals, images, bundle, React) gardee, d'ou le tag frontend ; aucun renvoi vers un skill absent. Description d'origine gardee (414 caracteres, au-dessus de la cible de 300, sous 1 024).
- Poids : SKILL.md de 16 747 caracteres ; dossier de 40 737 caracteres (LICENSE compris, SOURCE.md exclu).
