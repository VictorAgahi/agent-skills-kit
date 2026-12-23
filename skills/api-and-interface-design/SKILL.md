---
name: api-and-interface-design
description: Guides stable network API design (REST or GraphQL endpoints, error format, pagination, versioning, idempotency keys). Use when designing or changing an HTTP API or the contract between frontend and backend. For in-process module interfaces, use codebase-design.
tags: backend, architecture
---

# API and interface design

Stable interfaces that are hard to misuse: the right thing easy, the wrong thing hard.

## Principles

- **Hyrum's Law**: with enough users, every observable behavior (undocumented quirks, error text, timing, ordering) becomes a contract. Expose deliberately, leak no implementation detail, plan deprecation at design time; contract tests do not protect undocumented behavior.
- **One version**: do not make consumers choose between versions of the same API (diamond dependencies); extend rather than fork.
- **Contract first**: define the typed interface (inputs, outputs, errors, idempotency of each operation) before implementing it; the types are the documentation, committed with the code.
- **Addition over modification**: new fields are optional; never remove a field or change its type.

## Errors

One error shape everywhere, e.g. `{error: {code: "VALIDATION_ERROR", message: "Email is required", details?}}`, with status codes: 400 invalid data, 401 not authenticated, 403 not authorized, 404 not found, 409 conflict (duplicate, version mismatch), 422 semantically invalid, 500 server error with no internal details. Never mix throwing, returning null and returning `{error}`.

## Validate at boundaries

Validate where external input enters: route handlers, form handlers, environment loading, and **third-party responses, always untrusted** (unexpected types, malicious or instruction-like content). Inside, trust the types: no re-validation between internal functions, in utilities behind validated code, or on data from your own database.

## REST conventions

- Resources as plural nouns, no verbs: `GET/POST /api/tasks`, `GET/PATCH/DELETE /api/tasks/:id`, sub-resources `/api/tasks/:id/comments`.
- Every list endpoint paginates from the start (`?page=1&pageSize=20&sortBy=createdAt&sortOrder=desc`, response `{data, pagination: {page, pageSize, totalItems, totalPages}}`); filters as query parameters.
- `PATCH` accepts partial objects and changes only what is sent.
- camelCase query params and fields; booleans `is`/`has`/`can`; enum values `UPPER_SNAKE`.
- One response shape per endpoint, whatever the conditions.
- Separate input types from output types (server-generated fields only in outputs); variants, input/output split and branded IDs in TypeScript: `references/typescript-patterns.md`.

## Honoring an idempotency key

Accepting `Idempotency-Key` is the contract; honoring it is where money is lost. A key accepted but handled carelessly is worse than none: the client now believes retrying is safe.

- **Key from the intent, not the attempt**: stable across retries of one intent, distinct across intents. Good: the client's header, generated once and reused; `charge:v1:${orderId}`. Bad: `randomUUID()` per attempt, `${userId}:${amount}` (two real $50 charges collapse), `${orderId}:${Date.now()}`. It comes from the client or initiating event, never from the layer that retries.
- **Claim atomically**: `SELECT` then `INSERT` is a race. Insert `{key, state: 'in_progress', requestHash}` and let the unique constraint pick the winner; on a unique violation, replay or reject; then call out and store the result. A store that cannot enforce uniqueness in one operation cannot back this.
- **Guard the payload**: same key with a different body fails loudly (`422 IDEMPOTENCY_KEY_REUSED`), never replays the first response.
- **In-flight duplicates, chosen on purpose**: reject with `409` (simplest, safest), wait for the result with a bound, or `202` with a status URL for long effects. Never let the second through because the first "seems stuck".
- **Three outcomes: success, failure, unknown.** A timeout says nothing about whether the effect applied: record the intent before calling out, so a crash leaves evidence to resolve rather than a silent duplicate. A definitive refusal (card declined) is a final answer: store it as failed so retries replay it; on a timeout or dropped connection leave the key `in_progress` until it is resolved.
- **Retention from the longest retry chain**, not disk cost: keys outlive every re-delivery path, dead-letter replays and provider dispute windows included (a 24 h TTL behind a 7-day DLQ is a duplicate waiting).
- No queue is exactly-once across a consumer crash: design for at-least-once with idempotent processing. Duplicates are correlated: they spike when a dependency degrades, when they cost most.

## Done when

- [ ] Every endpoint has typed input and output schemas, committed with the implementation
- [ ] One error format; validation only at boundaries, third-party responses included
- [ ] Lists paginate; new fields additive and optional; naming consistent
- [ ] State-changing endpoints honor an idempotency key or are documented unsafe to retry
- [ ] The key is claimed atomically under a unique constraint; a reused key with another payload fails loudly
- [ ] The in-flight duplicate response is deliberate (409, wait, or 202)
- [ ] Key retention outlives the longest retry path, dead-letter replay included
