# Source

- Depot : https://github.com/angular/angular (licence MIT, voir LICENSE ; copyright 2010-2026 Google LLC ; skill officiel de l'equipe Angular). Le meme skill est publie dans angular/skills, depot sans fichier de licence : copie prise dans angular/angular.
- Commit epingle : 6d706a2c4c62f88bb7b65e4106c1103cc39205e3 (commit du 2026-12-04)
- Chemin d'origine : skills/dev-skills/angular-developer
- Lu en entier le 2026-12-05 avant import : SKILL.md et les 44 fichiers de references/ (composants, inputs, outputs, host, nommage, queries, defer, error boundary, signals, linkedSignal, resource, effects, HTTP, trois sortes de formulaires, DI (5 fichiers), pipes, Angular Aria, routage (10 fichiers), styles, animations, Tailwind, tests (4 fichiers), CLI, migrations, MCP, configuration d'environnement). Verifie : aucun script, aucun hook, aucune telemetrie, aucun telechargement envoye a un shell, aucun texte d'annulation d'instructions, aucun Unicode invisible.
- Execution et reseau (consignes du skill, rien ne s'execute seul) :
  - SKILL.md fait lancer `ng build` apres chaque generation de code, `ng version`, et pour un nouveau projet `npx @angular/cli@<version> new` ou `npx @angular/cli@latest new` (telecharge et execute la CLI depuis npm).
  - references/cli.md impose `ng add` plutot que `npm install` pour les bibliotheques Angular (installe le paquet et execute ses schematics) ; references/e2e-testing.md propose `ng add` de schematics tiers (Playwright, Cypress, Nightwatch, WebdriverIO, Puppeteer) ; references/migrations.md lance les schematics de migration ; references/tailwind-css.md `ng add tailwindcss` ou `npm install`.
  - references/mcp.md decrit la configuration du serveur MCP de la CLI (`npx -y @angular/cli mcp`) pour Antigravity, Gemini CLI, Cursor et VS Code : a n'ajouter que sur decision du projet (execute un paquet npm a chaque lancement).
- Modifications : dans la description, "Trigger when creating" devient "Use when creating" (clause d'usage exigee par test_skills.py) ; ligne `tags: frontend` ajoutee au frontmatter ; LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Pilotage editeur leger, garde tel quel : exemple de deploiement Firebase (`ng add @angular/fire`) dans cli.md, outils Google (Antigravity, Gemini CLI) en tete de mcp.md.
  - Consignes contradictoires : SKILL.md choisit le type de formulaire selon la version et le projet, references/signal-forms.md exige Signal Forms "for all form-related functionality". SKILL.md l'emporte : garder la strategie de formulaires du projet existant.
  - references/testing-fundamentals.md parle de "this repository, which uses Vitest" et d'un mode zoneless : verifier le lanceur de tests et le mode du projet avant d'appliquer.
  - Cible Angular tres recent (`@Service`, Signal Forms stables en v22, `@boundary` en v22.2) : SKILL.md demande de verifier la version du projet d'abord.
  - Des symboles coche et croix (emoji) apparaissent dans des commentaires de code (di-fundamentals, injection-context, pipes, signals-overview), gardes tels quels.
  - Description de 468 caracteres (au-dela de la cible de 300, sous la limite de 1 024), gardee hors clause d'usage.
- Poids : SKILL.md 12 124 caracteres (au-dela du seuil d'avertissement de 8 000) ; references/ 172 975 caracteres (44 fichiers), charges a la demande ; signal-forms.md seul pese 27 836 octets.

Modification supplementaire (2026-12-05, regle zero emoji) : coche verte remplacee par GOOD, croix rouge par BAD, fusee par Go, coche simple par OK dans : references/di-fundamentals.md, references/injection-context.md, references/pipes.md, references/signals-overview.md.
