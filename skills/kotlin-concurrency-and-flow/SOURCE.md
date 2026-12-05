# Source

- Depot : https://github.com/chrisbanes/skills (licence Apache-2.0, voir LICENSE copie de la racine du depot ; pas de fichier NOTICE dans le depot)
- Commit epingle : 179a4a5f89c7f67d1bf065d92e5773847d155cc8
- Chemin d'origine : skills/kotlin-concurrency-and-flow
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/structured-concurrency.md, references/flow-state-events.md. Verifie : aucun script, aucun appel reseau, aucune telemetrie, aucun hook, aucun chargement distant, aucun texte proche d'une injection, aucun pilotage vers un editeur ou un service ; seuls caracteres non ASCII : tirets longs.
- Modifications : ligne `tags: mobile` ajoutee au frontmatter ; ligne "Running Gradle to validate a change" du tableau "Topic router" retiree (renvoyait au skill gradle-run, script Python de 45 Ko non importe, avec la consigne "never raw ./gradlew") ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Lien mort : references/flow-state-events.md renvoie a kotlin-control-flow, absent de la bibliotheque. compose-state-and-effects est importe.
  - Oriente Android (ViewModel, viewModelScope, ContentProvider), mais les regles de portee et d'annulation valent pour tout code Kotlin.
- Poids : SKILL.md 3 072 caracteres ; references/ 10 705 caracteres, chargees a la demande.
