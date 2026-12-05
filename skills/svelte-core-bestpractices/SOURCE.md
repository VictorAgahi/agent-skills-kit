# Source

- Depot : https://github.com/sveltejs/ai-tools (licence MIT, voir LICENSE ; copyright 2026 Svelte Contributors ; skill officiel de l'equipe Svelte)
- Commit epingle : 5c3ad9bac30f332e3e539d0a36a2c7822c44def2
- Chemin d'origine : tools/skills/svelte-core-bestpractices (copie identique publiee dans plugins/claude/)
- Lu en entier le 2026-12-05 avant import : SKILL.md et les 9 fichiers de references/ (attach, await-expressions, bind, each, hydratable, inspect, render, snippet, svelte-reactivity), qui sont des extraits de la documentation Svelte. Verifie : aucun script, aucun hook, aucune telemetrie, aucun telechargement envoye a un shell, aucun texte d'annulation d'instructions, aucun pilotage vers un produit ou un service. Reseau : seulement des liens vers svelte.dev (fichiers llms.txt de la doc) et MDN, a lire au besoin ; les exemples importent tippy.js et `my-database-library` a titre d'illustration.
- Modifications : ligne `tags: frontend` ajoutee au frontmatter ; dans la description, "Load this skill whenever in a Svelte project" devient "Use when in a Svelte project" (clause d'usage exigee par test_skills.py) ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - references/snippet.md contient un emoji (fusee) dans un exemple de code de la doc Svelte, garde tel quel pour rester fidele a la source.
  - Svelte 5 uniquement (runes). `await` dans les composants et `hydratable` exigent l'option `experimental.async` ; references/attach.md contient des phrases tronquees ("(demo:") heritees de la doc, sans effet.
  - Le depot propose aussi `svelte-code-writer`, qui pilote le MCP Svelte : non importe.
- Poids : SKILL.md 7 628 caracteres ; references/ 30 593 caracteres (9 fichiers), charges a la demande.

Modification supplementaire (2026-12-05, regle zero emoji) : coche verte remplacee par GOOD, croix rouge par BAD, fusee par Go, coche simple par OK dans : references/snippet.md.
