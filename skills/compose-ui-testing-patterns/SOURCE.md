# Source

- Depot : https://github.com/chrisbanes/skills (licence Apache-2.0, voir LICENSE copie de la racine du depot ; pas de fichier NOTICE dans le depot)
- Commit epingle : 179a4a5f89c7f67d1bf065d92e5773847d155cc8
- Chemin d'origine : skills/compose-ui-testing-patterns
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/interaction-state.md. Verifie : aucun script, aucun appel reseau, aucune telemetrie, aucun hook, aucun chargement distant, aucun texte proche d'une injection, aucun pilotage vers un editeur ou un service ; tout le texte est ASCII.
- Modifications : ligne `tags: mobile` ajoutee au frontmatter ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Lien mort : la section "Interaction, keyboard and focus" renvoie a compose-focus-navigation, absent de la bibliotheque.
  - Pas un doublon de tdd : tdd porte la boucle rouge-vert generique, ce skill le choix du type de test et des points d'injection propres a Compose.
- Poids : SKILL.md 5 180 caracteres ; references/ 1 680 caracteres, chargees a la demande.
