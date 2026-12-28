# Source

- Repository: https://github.com/angular/angular (MIT license, see LICENSE; copyright 2010-2026 Google LLC; official skill of the Angular team). The same skill is published in angular/skills, a repository with no license file: copy taken from angular/angular.
- Pinned commit: 313f1287caa4ea7f44faadbf74f3b4996c2e3682
- Original path: skills/dev-skills/angular-developer
- Read in full on 2026-12-05 before import: SKILL.md and the 44 files of references/ (components, inputs, outputs, host, naming, queries, defer, error boundary, signals, linkedSignal, resource, effects, HTTP, three kinds of forms, DI (5 files), pipes, Angular Aria, routing (10 files), styles, animations, Tailwind, tests (4 files), CLI, migrations, MCP, environment configuration). Checked: no script, no hook, no telemetry, no download piped to a shell, no instruction-override text, no invisible Unicode.
- Execution and network (instructions of the skill, nothing runs on its own):
  - SKILL.md has the agent run `ng build` after each code generation, `ng version`, and for a new project `npx @angular/cli@<version> new` or `npx @angular/cli@latest new` (downloads and runs the CLI from npm).
  - references/cli.md requires `ng add` rather than `npm install` for Angular libraries (installs the package and runs its schematics); references/e2e-testing.md suggests `ng add` of third-party schematics (Playwright, Cypress, Nightwatch, WebdriverIO, Puppeteer); references/migrations.md runs the migration schematics; references/tailwind-css.md `ng add tailwindcss` or `npm install`.
  - references/mcp.md describes the configuration of the CLI's MCP server (`npx -y @angular/cli mcp`) for Antigravity, Gemini CLI, Cursor and VS Code: add only on a project decision (runs an npm package at each launch).
- Modifications: in the description, "Trigger when creating" becomes "Use when creating" (usage clause required by test_skills.py); line `tags: frontend` added to the frontmatter; LICENSE from the repository root added. Everything else is identical to the source (checked with diff -r).
- Warnings:
  - Light vendor steering, kept as is: Firebase deployment example (`ng add @angular/fire`) in cli.md, Google tools (Antigravity, Gemini CLI) at the top of mcp.md.
  - Contradictory instructions: SKILL.md chooses the form type according to the version and the project, references/signal-forms.md requires Signal Forms "for all form-related functionality". SKILL.md wins: keep the existing project's form strategy.
  - references/testing-fundamentals.md mentions "this repository, which uses Vitest" and a zoneless mode: check the project's test runner and mode before applying.
  - Targets very recent Angular (`@Service`, Signal Forms stable in v22, `@boundary` in v22.2): SKILL.md asks to check the project's version first.
  - Check mark and cross symbols (emoji) appear in code comments (di-fundamentals, injection-context, pipes, signals-overview), kept as is.
  - Description of 468 characters (above the 300 target, under the 1,024 limit), kept apart from the usage clause.
- Size: SKILL.md 12,124 characters (above the 8,000 warning threshold); references/ 172,975 characters (44 files), loaded on demand; signal-forms.md alone weighs 27,836 bytes.

Additional modification (2026-12-05, zero emoji rule): green check mark replaced by GOOD, red cross by BAD, rocket by Go, plain check mark by OK in: references/di-fundamentals.md, references/injection-context.md, references/pipes.md, references/signals-overview.md.
- Distilled on 2026-12-07 (skill `curate`): SKILL.md 12,124 -> 6,676 characters, description unchanged. The 44 'Read X' bullets turned into one topic-to-file table (all 44 references still linked, none orphaned); the three-step ng new protocol compacted; the forms contradiction listed in Warnings resolved inside the skill (the version and project rule wins over signal-forms.md). Kept: version check, CLI scaffolding, mandatory ng build, template-expression, forms and pipes rules. references/ untouched.
- Updated on 2026-12-24 from 6d706a2c4c62 to 313f1287caa4 (upstream diff read in full): 17 files; taken as is in references/ (new lazy-loading-services.md; router resources in data-resolvers.md; corrections to signal-forms, host binding priority, injector modifiers, guard order, view transitions); in SKILL.md, one row added and one extended in the reference table. SKILL.md 6,829 characters.
