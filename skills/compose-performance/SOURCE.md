# Source

- Depot : https://github.com/chrisbanes/skills (licence Apache-2.0, voir LICENSE copie de la racine du depot ; pas de fichier NOTICE dans le depot)
- Commit epingle : 179a4a5f89c7f67d1bf065d92e5773847d155cc8
- Chemin d'origine : skills/compose-performance
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/diagnosis.md, references/stability.md, references/deferred-reads.md, references/composition-contracts.md. Verifie : aucun script, aucun appel reseau, aucune telemetrie, aucun hook, aucun chargement distant, aucun texte proche d'une injection, aucun pilotage vers un editeur ou un service ; seuls caracteres non ASCII : tirets longs, fleches, signe de section. Le seul extrait de configuration (stability.md) active les rapports du compilateur Compose derriere une propriete Gradle ; rien n'est execute par le skill.
- Modifications : ligne `tags: mobile` ajoutee au frontmatter ; dans SKILL.md, etape 1 de "Procedure", phrase "Build only through [Gradle run](../gradle-run/SKILL.md)." retiree (renvoi au skill gradle-run, script Python de 45 Ko non importe) ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Lien mort : references/deferred-reads.md renvoie a compose-component-design/references/modifier-layout.md (helper `decorateMeasureConstraints`), absent de la bibliotheque. compose-state-and-effects est importe.
- Poids : SKILL.md 3 131 caracteres ; references/ 10 700 caracteres, chargees a la demande.
