# Source

- Repository: https://github.com/vuejs-ai/skills (MIT license, see LICENSE; copyright 2025 hyf0, SerKo; frontmatter: `license: MIT`, author github.com/vuejs-ai, version 19.1.0)
- Pinned commit: 198f0cd8f7f9c0a3d9b566ccc16de6677519ee78
- Original path: skills/vue-best-practices
- Read in full on 2026-12-05 before import: SKILL.md and the 22 files of references/ (animations, async components, data flow, fallthrough attrs, KeepAlive, slots, Suspense, Teleport, Transition, TransitionGroup, composables, directives, three performance sheets, plugins, reactivity, render functions, SFC, state management, updated hook). Handwritten, not generated from the docs (unlike the antfu/skills series, rejected). Checked: no script, no hook, no telemetry, no download piped to a shell, no instruction-override text, no invisible Unicode. Network: links to vuejs.org; the examples do illustrative `fetch('/api/...')` calls. No steering toward a service; libraries cited as examples: Pinia, VueUse, gsap, vue-virtual-scroller, @tanstack/vue-virtual, DOMPurify, lodash-es.
- Modifications: description rewritten, the only change to the text (the original started with "MUST be used for Vue.js tasks" and ended with "ALWAYS use Composition API unless the project explicitly requires Options API", injunctions that make the skill trigger too broadly); new description: what (Vue 3, Composition API, `<script setup>`, TypeScript, topics covered) and "Use when writing, editing or reviewing Vue 3 code (...), unless the project uses Options API"; line `tags: frontend` added to the frontmatter; LICENSE from the repository root added. Body of SKILL.md and references/ identical to the source (checked with diff -r).
- Warnings:
  - The body remains injunctive: it asks to read 4 "must-read" references (reactivity, sfc, component-data-flow, composables, about 34,000 characters) before any Vue task and to keep them in context for the whole task. High context cost at each trigger.
  - Points to the skills `vue-options-api-best-practices` and `vue-jsx-best-practices` "if available", absent from the library.
  - references/reactivity.md and references/sfc.md contain check mark and cross symbols (emoji) in code comments, kept as is.
  - reactivity.md requires `shallowRef()` rather than `ref()` for any primitive value: an author's rule, stricter than the Vue docs.
- Size: SKILL.md 10,488 characters (above the 8,000 warning threshold); references/ 108,591 characters (22 files), loaded on demand, of which about 34,000 read at each task per the skill's instruction.

Additional modification (2026-12-05, zero emoji rule): green check mark replaced by GOOD, red cross by BAD, rocket by Go, plain check mark by OK in: references/reactivity.md, references/sfc.md.
