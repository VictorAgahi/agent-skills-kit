# Source

- Depot : https://github.com/RinDig/icm-architect (licence MIT, voir LICENSE)
- Commit epingle : 8bc2f5610d3843b3ffa31a142effe6b6337fef3c (2026-10-23)
- Chemin d'origine : racine du depot
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/ (4 fichiers), assets/templates/ (14 fichiers), scripts/ (index.py, links.py, quotes.py, viz.py). Les scripts n'utilisent que la bibliotheque standard, sans reseau ni sous-processus ; viz.py genere un HTML qui charge cytoscape et marked depuis jsDelivr (affichage seulement). links.py, lance en lecture seule sur ce depot et sur un workspace de test, fonctionne.
- Modifications : ligne `tags:` ajoutee au frontmatter de SKILL.md ; README.md du depot source conserve tel quel.
- Limites connues : `links.py` ignore les dossiers caches (donc `.claude/knowledge/`) et signale comme casses les liens OKF `/chemin.md` (racine du bundle) car il impose des liens relatifs. Poids : SKILL.md ~3,3k tokens, avec core.md et forms.md ~7k, tout le skill ~26k ; ne charger que ce que l'etape demande.
