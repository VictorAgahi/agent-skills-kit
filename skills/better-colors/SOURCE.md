# Source

- Depot : https://github.com/jakubkrehel/skills (licence MIT, "Copyright (c) 2026 Jakub Krehel", LICENSE de la racine copie dans ce dossier)
- Commit epingle : 672ae44ace6aaed65b86cbb1e2fd6fbea0e79578
- Chemin d'origine : skills/better-colors
- Lu en entier le 2026-12-05 avant import (SKILL.md, color-formats.md, color-usage.md, contrast.md, palette-generation.md, palette-structure.md, reporting.md, token-naming.md, agents/openai.yaml). Que du texte : aucun script, aucun appel reseau, aucune execution de commande, aucun hook, aucune telemetrie, aucune recuperation distante a l'execution, aucune injection de prompt. palette-generation.md recommande les bibliotheques culori, colorjs.io ou chroma.js avec un exemple d'import JS, sans commande d'installation. Detecteur evolve.suspect sans resultat sur chaque fichier ; aucun Unicode invisible ni emoji (seulement degre, tiret demi-cadratin, delta, environ egal, points de suspension). Importe parce que better-accessibility lui delegue la mesure du contraste.
- Modifications : description completee par une clause "Use when ..." (phrase d'origine gardee telle quelle) ; ligne tags ajoutee au frontmatter ; LICENSE de la racine du depot copie (le dossier n'en avait pas) ; dossier agents/ (config d'un autre outil) non copie. Le corps est identique a l'original : les renvois aux skills freres non importes (better-ui, better-interface dans reporting.md) sont laisses tels quels.
- Poids : SKILL.md 6 994 caracteres ; dossier 38 970 caracteres (tous les fichiers dont LICENSE, hors SOURCE.md), annexes chargees a la demande.
