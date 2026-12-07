---
name: performance-optimization
description: Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks. Use when asked why code is slow or how to make it fast, even when the code is pasted inline and the fix looks obvious.
tags: backend, frontend
---

# Performance optimization

Measure, identify, fix one thing, re-measure, guard. No evidence of a problem, no optimization: it adds complexity that costs more than it gains.

## 1. Measure

Use both: synthetic (Lighthouse, DevTools Performance trace) to reproduce and gate in CI, and field data (`web-vitals` library, CrUX, APM, query log with timings) to prove users actually gained. Record the baseline with the exact command, conditions and budget (wall-clock, sample or request count).

Start from the symptom:

```
First page load
  large bundle         -> bundle size, code splitting
  slow TTFB            -> Network waterfall: DNS long -> preconnect/dns-prefetch;
                          TCP/TLS long -> HTTP/2, edge, keep-alive; waiting long -> profile backend
  render-blocking      -> waterfall for blocking CSS/JS
Interaction sluggish   -> main-thread long tasks (>50ms), re-renders, layout thrashing
After navigation       -> API waterfalls, component render time, N+1 fetches
Backend
  one endpoint slow    -> its queries and indexes
  all endpoints slow   -> connection pool, memory, CPU
  intermittent         -> lock contention, GC pauses, external dependencies
```

## 2. Fix the one bottleneck the measurement found

Usual suspects, with their signature. Each links to a worked fix in [references/optimization-patterns.md](references/optimization-patterns.md); open only the one you need.

Backend:
- **N+1 queries**: one query per row in a loop. Fetch the relation in the same query (join/include). [Pattern](references/optimization-patterns.md#n1-queries-backend)
- **Unbounded fetching**: every list endpoint paginates with a limit and a stable order. [Pattern](references/optimization-patterns.md#unbounded-data-fetching)
- **Query ignores its index**: "add an index" is the guess, `EXPLAIN ANALYZE` the measurement. Unexpected `Seq Scan`, a `rows=` estimate off by an order of magnitude (stale statistics: run `ANALYZE`, do not add an index) and a `Sort` above the scan each need a different fix. Index for the query's shape (equality columns, then range or sort). A plain index does not help a low-selectivity value (partial index), a leading wildcard (trigram or full-text) or a function on the column (expression index, e.g. `lower(email)`). Every index taxes writes; an index that did not change the plan is reverted. [Pattern](references/optimization-patterns.md#queries-that-ignore-their-index)
- **Pool exhaustion**: *all* endpoints slow at once, time spent waiting for a connection, database mostly idle sessions. One pool per process, `instances x max` under the database ceiling; a bigger pool only moves the queue. Unbounded instances (serverless, autoscaling): a proxy (pgbouncer, RDS Proxy), not a bigger `max`. Find what holds connections. [Pattern](references/optimization-patterns.md#connection-pool-exhaustion)
- **Caching**: only what is expensive and read far more than it changes. Every input that changes the response is in the key (tenant, locale, permissions, flags): a key without the viewer leaks one user's data to another. One invalidation strategy, an explicit staleness window, stampede protection on hot keys (serve stale, or coalesce misses on one in-flight promise). Never cache what must be fresh (balances, permissions, checkout inventory). [Pattern](references/optimization-patterns.md#missing-caching-backend)

Frontend:
- **Images**: `width`/`height` on every image (CLS); LCP image with `fetchpriority="high"`, AVIF/WebP via `<picture>`, `srcset`/`sizes`; below the fold `loading="lazy"` and `decoding="async"`. [Pattern](references/optimization-patterns.md#missing-image-optimization-frontend)
- **Re-renders**: objects and functions created in render are new references that re-render children. Hoist constants; `React.memo`/`useMemo` only where the profile shows cost. [Pattern](references/optimization-patterns.md#unnecessary-re-renders-react)
- **Bundle**: bundlers already tree-shake ESM imports; the gains are route-level splitting and lazy-loading heavy, rare features. [Pattern](references/optimization-patterns.md#large-bundle-size)

Full checklists (fonts, CSS, network, API, infrastructure, cache write strategies, negative caching, measurement commands): `references/shared/performance-checklist.md`.

## 3. Verify: keep or revert

Re-measure exactly like the baseline (same command, conditions, budget; not cold cache vs warm). Change one thing at a time, or measure each change alone first. Repeat runs: a gain inside run-to-run variance is not a gain.

| Result vs baseline | Action |
|---|---|
| Past the noise, tests green | Keep; before/after numbers in the commit message |
| Within noise, or worse | Revert |
| Better, but a test went red, was changed or skipped | Revert: a regression that looks like a win |

Neutral is a revert, even when the change is already written. A win that drops needed work (a validation, freshness, a load-bearing `await`) is a regression.

Log every attempt, reverted ones included, in the PR description or a `PERF.md` (idea, baseline -> result, verdict, why), and read it before proposing the next experiment, so a dead idea is not tried twice.

## 4. Guard

Guard the user-facing metric that justified the fix (LCP, INP, p95 latency), not every number:
- Synthetic CI budget on medians or repeated runs, so noise does not make the gate flaky (e.g. `npx --package=@lhci/cli lhci autorun`, `npx bundlesize`; run `npx` tools only if the project already uses them or after approval).
- Field alert on a meaningful p75 move in RUM data; CrUX's rolling window confirms, it does not alert.

When a guard fires, take a fresh baseline before the next fix.

## Done when

- [ ] The bottleneck was identified by measurement, and before/after numbers exist
- [ ] The kept change beats run-to-run variance; neutral or worse changes were reverted and logged
- [ ] Tests still pass, none changed or skipped to get the win
- [ ] New indexes are justified by a plan before and after; new caches state their key and staleness
- [ ] No new N+1 or unpaginated list; bundle and Core Web Vitals did not regress
- [ ] The metric has a CI budget or a field monitor
