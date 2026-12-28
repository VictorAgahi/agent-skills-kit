---
name: angular-developer
description: Generates Angular code and provides architectural guidance. Use when creating projects, components, services, or HTTP communication, or for best practices on reactivity (signals, linkedSignal, resource, httpResource), queries and content projection, forms, dependency injection, routing, server and hybrid rendering (SSR, prerendering, hydration), accessibility (ARIA), animations, styling (component styles, Tailwind CSS), testing, naming conventions, or CLI tooling.
tags: frontend
license: MIT
metadata:
  author: Copyright 2026 Google LLC
  version: '1.0'
---

# Angular developer guidelines

1. Check the project's Angular version first: best practices and available features vary a lot between versions.
2. Follow the Angular style guide; scaffold components, services, directives, pipes and routes with the Angular CLI.
3. After generating code, run `ng build` and fix every error before going on. Never skip it.

Read only the reference of the area the task touches. Beyond the references: https://angular.dev/guide.

## New projects

Latest stable Angular unless the user says otherwise; Signal Forms for forms (stable from v22). Command for `ng new`, in this order:
1. User asked for a version: `npx @angular/cli@<version> new <name>`, whatever is installed.
2. Otherwise run `ng version`; if it succeeds, `ng new <name>`.
3. Otherwise `npx @angular/cli@latest new <name>`. Do not pin a version the user did not ask for.

## Rules worth keeping in mind

- **Templates**: no expensive work (building, filtering or sorting arrays and objects) since it re-runs on every change detection; reading signals and cheap calls are fine. Derive with `computed()`, a pure pipe or a child component ([details](references/components.md#avoiding-expensive-work-in-templates)).
- **Forms**: Signal Forms for a new form on v22 or later; otherwise match the form strategy the project already uses. `references/signal-forms.md` says Signal Forms "for all form-related functionality": this rule wins.
- **Pipes**: prefer pipes in templates; outside templates, use standalone formatting functions or extracted plain functions, not an injected pipe class just to call `transform()`.

## References

| Area | Topic | File |
|---|---|---|
| Components | Anatomy, metadata, self-closing tags, `@if`/`@for`/`@switch` | [components.md](references/components.md) |
| | Signal inputs, transforms, model inputs | [inputs.md](references/inputs.md) |
| | Signal outputs, custom events | [outputs.md](references/outputs.md) |
| | Host bindings, attribute injection | [host-elements.md](references/host-elements.md) |
| | v20+ naming ("intent over role") | [naming-conventions.md](references/naming-conventions.md) |
| | `viewChild`/`contentChild` queries, `<ng-content>` slots | [queries-and-projection.md](references/queries-and-projection.md) |
| | `@defer`: lazy loading, triggers, prefetch, SSR, layout stability | [deferrable-views.md](references/deferrable-views.md) |
| | `@boundary`/`@error` error boundaries, `$reset` | [error-boundary.md](references/error-boundary.md) |
| Reactivity | `signal`, `computed`, reactive contexts, `untracked` | [signals-overview.md](references/signals-overview.md) |
| | `linkedSignal` writable dependent state | [linked-signal.md](references/linked-signal.md) |
| | `resource` async data into signals | [resource.md](references/resource.md) |
| | `effect`, `afterRenderEffect`, when not to use effects | [effects.md](references/effects.md) |
| HTTP | `provideHttpClient`, `HttpClient`, interceptors, `httpResource` | [http-client.md](references/http-client.md) |
| Forms | Signal Forms | [signal-forms.md](references/signal-forms.md) |
| | Template-driven (simple forms) | [template-driven-forms.md](references/template-driven-forms.md) |
| | Reactive (complex forms) | [reactive-forms.md](references/reactive-forms.md) |
| DI | Services and `inject()` | [di-fundamentals.md](references/di-fundamentals.md) |
| | Creating services, `providedIn: 'root'` | [creating-services.md](references/creating-services.md) |
| | `InjectionToken`, `useClass`/`useValue`/`useFactory`, scopes | [defining-providers.md](references/defining-providers.md) |
| | Where `inject()` works, `runInInjectionContext` | [injection-context.md](references/injection-context.md) |
| | Environment vs element injectors, modifiers, `viewProviders` | [hierarchical-injectors.md](references/hierarchical-injectors.md) |
| | `injectAsync` lazy services, `onIdle` prefetch (v22+) | [lazy-loading-services.md](references/lazy-loading-services.md) |
| Pipes | Built-in imports, custom pipes, pure vs impure, TS reuse | [pipes.md](references/pipes.md) |
| Accessibility | Angular Aria headless components (Accordion, Listbox, Combobox, Menu, Tabs, Toolbar, Tree, Grid) | [angular-aria.md](references/angular-aria.md) |
| Routing | Paths, dynamic segments, wildcards, redirects | [define-routes.md](references/define-routes.md) |
| | Eager vs lazy loading | [loading-strategies.md](references/loading-strategies.md) |
| | `<router-outlet>`, nested and named outlets | [show-routes-with-outlets.md](references/show-routes-with-outlets.md) |
| | `RouterLink`, programmatic `Router` | [navigate-to-routes.md](references/navigate-to-routes.md) |
| | Guards (`CanActivate`, `CanMatch`) | [route-guards.md](references/route-guards.md) |
| | `ResolveFn` resolvers, router resources (v22.2+) | [data-resolvers.md](references/data-resolvers.md) |
| | Navigation events, debugging | [router-lifecycle.md](references/router-lifecycle.md) |
| | View Transitions API | [route-animations.md](references/route-animations.md) |
| Rendering | CSR vs SSG vs SSR | [rendering-strategies.md](references/rendering-strategies.md) |
| | Server routes, prerendering, hydration, server-safe code | [server-side-rendering.md](references/server-side-rendering.md) |
| Styling | Component styles, encapsulation | [component-styling.md](references/component-styling.md) |
| | Tailwind CSS | [tailwind-css.md](references/tailwind-css.md) |
| | Native CSS animations (recommended) or legacy DSL | [angular-animations.md](references/angular-animations.md) |
| Testing | Vitest, async patterns, `TestBed` | [testing-fundamentals.md](references/testing-fundamentals.md) |
| | Component harnesses | [component-harnesses.md](references/component-harnesses.md) |
| | `RouterTestingHarness` | [router-testing.md](references/router-testing.md) |
| | End-to-end tests | [e2e-testing.md](references/e2e-testing.md) |
| Tooling | CLI: create, generate, serve, build | [cli.md](references/cli.md) |
| | Migrations to modern standards | [migrations.md](references/migrations.md) |
| | Angular MCP server | [mcp.md](references/mcp.md) |
| | Build-time and runtime configuration | [environment-configuration.md](references/environment-configuration.md) |
