# Source

- Depot : https://github.com/chrisbanes/skills (licence Apache-2.0, voir LICENSE copie de la racine du depot ; pas de fichier NOTICE dans le depot)
- Commit epingle : 179a4a5f89c7f67d1bf065d92e5773847d155cc8
- Chemin d'origine : skills/compose-state-and-effects
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/local-state.md, references/state-hoisting.md, references/side-effects.md. Verifie : aucun script, aucun appel reseau, aucune telemetrie, aucun hook, aucun chargement distant, aucun texte proche d'une injection, aucun pilotage vers un editeur ou un service ; tout le texte est ASCII. Importe parce que compose-performance, compose-ui-testing-patterns et kotlin-concurrency-and-flow y renvoient.
- Modifications : ligne `tags: mobile` ajoutee au frontmatter ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Lien mort : le tableau "Topic router" de SKILL.md, references/local-state.md et references/side-effects.md renvoient a compose-focus-navigation, absent de la bibliotheque. compose-performance et compose-ui-testing-patterns sont importes.
- Poids : SKILL.md 4 562 caracteres ; references/ 7 900 caracteres, chargees a la demande.
