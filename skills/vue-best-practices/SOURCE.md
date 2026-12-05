# Source

- Depot : https://github.com/vuejs-ai/skills (licence MIT, voir LICENSE ; copyright 2025 hyf0, SerKo ; frontmatter : `license: MIT`, auteur github.com/vuejs-ai, version 19.1.0)
- Commit epingle : 198f0cd8f7f9c0a3d9b566ccc16de6677519ee78
- Chemin d'origine : skills/vue-best-practices
- Lu en entier le 2026-12-05 avant import : SKILL.md et les 22 fichiers de references/ (animations, composants async, data flow, fallthrough attrs, KeepAlive, slots, Suspense, Teleport, Transition, TransitionGroup, composables, directives, trois fiches de performance, plugins, reactivity, render functions, SFC, state management, updated hook). Ecrit a la main, pas genere depuis la doc (contrairement a la serie antfu/skills, ecartee). Verifie : aucun script, aucun hook, aucune telemetrie, aucun telechargement envoye a un shell, aucun texte d'annulation d'instructions, aucun Unicode invisible. Reseau : liens vers vuejs.org ; les exemples font des `fetch('/api/...')` d'illustration. Pas de pilotage vers un service ; bibliotheques citees en exemple : Pinia, VueUse, gsap, vue-virtual-scroller, @tanstack/vue-virtual, DOMPurify, lodash-es.
- Modifications : description reecrite, seul changement du texte (l'originale commencait par "MUST be used for Vue.js tasks" et finissait par "ALWAYS use Composition API unless the project explicitly requires Options API", injonctions qui font declencher le skill trop largement) ; nouvelle description : quoi (Vue 3, Composition API, `<script setup>`, TypeScript, sujets couverts) et "Use when writing, editing or reviewing Vue 3 code (...), unless the project uses Options API" ; ligne `tags: frontend` ajoutee au frontmatter ; LICENSE de la racine du depot ajoute. Corps de SKILL.md et references/ identiques a la source (controle par diff -r).
- Avertissements :
  - Le corps reste injonctif : il demande de lire 4 references "must-read" (reactivity, sfc, component-data-flow, composables, environ 34 000 caracteres) avant toute tache Vue et de les garder en contexte toute la tache. Cout de contexte eleve a chaque declenchement.
  - Renvoie aux skills `vue-options-api-best-practices` et `vue-jsx-best-practices` "if available", absents de la bibliotheque.
  - references/reactivity.md et references/sfc.md contiennent des symboles coche et croix (emoji) dans des commentaires de code, gardes tels quels.
  - reactivity.md impose `shallowRef()` plutot que `ref()` pour toute valeur primitive : regle d'auteur, plus stricte que la doc Vue.
- Poids : SKILL.md 10 488 caracteres (au-dela du seuil d'avertissement de 8 000) ; references/ 108 591 caracteres (22 fichiers), charges a la demande, dont environ 34 000 lus a chaque tache par consigne du skill.

Modification supplementaire (2026-12-05, regle zero emoji) : coche verte remplacee par GOOD, croix rouge par BAD, fusee par Go, coche simple par OK dans : references/reactivity.md, references/sfc.md.
