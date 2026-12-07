---
name: vue-best-practices
description: Vue 3 best practices with Composition API, `<script setup>` and TypeScript, covering reactivity, SFC structure, component data flow, composables, built-in components and performance. Use when writing, editing or reviewing Vue 3 code (.vue files, Vue Router, Pinia, Vite with Vue), unless the project uses Options API.
tags: frontend
license: MIT
metadata:
  author: github.com/vuejs-ai
  version: "19.1.0"
---

# Vue best practices

Follow these steps in order unless the user asks otherwise. Principles: one source of truth and everything else derived; props down, events up; one responsibility per unit with explicit contracts between units; no needless re-renders; readable code.

## 1. Confirm the architecture

Default stack: Vue 3, Composition API, `<script setup lang="ts">`. A project on Options API or JSX keeps its own style (this skill does not cover it).

Read the core reference of each area the task touches, and keep it in mind for the whole task: [reactivity](references/reactivity.md), [sfc](references/sfc.md), [component-data-flow](references/component-data-flow.md), [composables](references/composables.md). A non-trivial feature or structural refactor touches all four.

For a non-trivial feature or refactor, sketch responsibilities, state owners and the contracts that cross boundaries first. A local fix keeps existing boundaries unless they block the change, and needs no project-wide map or new layers.

## 2. Apply the foundations

**Reactivity**: minimal source state (`ref`/`reactive`), everything derivable in `computed`, watchers only for side effects, no expensive logic recomputed in templates. (`references/reactivity.md` prefers `shallowRef()` for primitives: an author rule, stricter than the Vue docs.)

**SFC and templates**: section order `<script>`, `<template>`, `<style>`; declarative templates with branching and derivation in script; the template safety rules of the reference (`v-html`, list keys, `v-if` vs `v-show`).

**Boundaries**:
- Judge cohesion by behavior that changes together or keeps a shared invariant. Same page, same data or a single consumer do not by themselves justify one unit; single-use components and composables are fine, reuse is not a prerequisite.
- Root and route components compose features. Moving a whole feature into a child or a `useFeature()` is not decomposition: review inside it too, and review what stayed together as well as what was extracted.
- File length, section count and API size are review signals, not extraction thresholds; a small cohesive feature stays in one SFC.
- A split that needs heavy forwarding or mutual callbacks: first move local state and DOM behavior to their UI owner, then find the genuinely shared dependencies and their lifetime. Merge only when the boundary encapsulates nothing.
- Group inputs only when they form one concept; passing a whole controller or catch-all events hides nothing.

**Data flow**: props down, events up. `v-model` only for true two-way contracts. Typed, scoped provide/inject (`InjectionKey`) when intermediates only relay a dependency, after reassessing boundaries. Contracts typed with `defineProps` and `defineEmits`.

**Composables**: compose substantial stateful behavior from focused capabilities; simple local logic stays local, pure calculations are plain functions. A coordinator connects capabilities and implements cross-capability operations without owning all their implementations or re-exporting their internals. Return consumer-facing state and actions; encapsulate reactive bookkeeping. DOM interaction and cleanup stay with their owner; keep explicit coordination other features rely on (e.g. commit a pending draft before saving).

## 3. Optional features, only when a requirement calls for them

| Need | Reference |
|---|---|
| Parent controls child content or layout | [component-slots](references/component-slots.md) |
| Wrapper forwards attrs and events | [component-fallthrough-attrs](references/component-fallthrough-attrs.md) |
| Cache stateful views | [component-keep-alive](references/component-keep-alive.md) |
| Overlays, portals | [component-teleport](references/component-teleport.md) |
| Async subtree fallback | [component-suspense](references/component-suspense.md) |
| Enter/leave effects | [transition](references/component-transition.md) |
| Animated list changes | [transition-group](references/component-transition-group.md) |
| Other effects, class-based | [animation-class-based-technique](references/animation-class-based-technique.md) |
| Input-driven animation | [animation-state-driven-technique](references/animation-state-driven-technique.md) |
| DOM-specific behavior, no component or composable fit | [directives](references/directives.md) |
| Lazy-load heavy, rare UI | [component-async](references/component-async.md) |
| Templates cannot express it | [render-functions](references/render-functions.md) |
| App-wide installation | [plugins](references/plugins.md) |
| Shared state across features | [state-management](references/state-management.md) |

For animation, pick the simplest technique that gives the required motion.

## 4. Performance, after behavior is correct

| Symptom | Reference |
|---|---|
| Large lists | [perf-virtualize-large-lists](references/perf-virtualize-large-lists.md) |
| Static subtrees re-rendering | [perf-v-once-v-memo-directives](references/perf-v-once-v-memo-directives.md) |
| Abstraction in hot list paths | [perf-avoid-component-abstraction-in-lists](references/perf-avoid-component-abstraction-in-lists.md) |
| Expensive updates too often | [updated-hook-performance](references/updated-hook-performance.md) |

## 5. Self-check

- Behavior matches the requirements; the relevant core references were applied.
- Reactivity minimal and predictable; SFC and template rules followed.
- Boundary review passes both ways: no separable responsibility left concentrated, no extracted unit that only forwards. A representative local change stays within its owner, without unrelated forwarding edits.
- Contracts typed, internals hidden; state has an explicit owner and lifetime, shared consumers use the intended instance, side effects clean up with their owner.
- Refactors keep behavior, pending work and cross-feature operations, proven by the project's tests (smaller APIs or files are not evidence).
- Optional features only where required; performance work only after functionality.
