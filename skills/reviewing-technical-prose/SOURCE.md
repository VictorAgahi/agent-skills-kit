# Source

- Depot : https://github.com/riekelt/technical-writer (licence MIT, voir LICENSE ; copyright (c) 2026 riekelt)
- Commit epingle : d6c17be81adad54ee9b0fc90af54e3817846011d
- Chemin d'origine : plugins/technical-writer/skills/reviewing-technical-prose
- Lu en entier le 2026-12-05 avant import : SKILL.md, seul fichier du dossier. Verifie : aucun script, aucun hook, aucune telemetrie, aucun appel reseau, aucun Unicode invisible (ASCII pur), aucun texte d'injection.
- Modifications :
  - description reecrite avec une clause "Use when" (l'originale commencait par "Load to review"). Originale : "Load to review, critique, give feedback on, edit, or rewrite existing technical text of any length, including documentation in a pull request, and as the final check before a document ships. Not for reviewing code. Builds on technical-writing: load both."
  - ligne `tags: general, knowledge` ajoutee au frontmatter.
  - LICENSE de la racine du depot ajoute. Corps de SKILL.md identique a la source (controle par diff -r).
- Avertissements :
  - Depend de `technical-writing` (section "REQUIRED BACKGROUND", references/style.md et references/truth.md de ce skill) : installer les deux ensemble.
  - Depot jeune d'un seul auteur : 50 etoiles, cree le 2026-08-19, dernier commit le 2026-12-01. Surveiller la maintenance.
  - Ne fait pas de revue de code : seulement la prose (y compris celle d'une PR).
- Poids : SKILL.md 7 211 caracteres ; aucune annexe propre.
