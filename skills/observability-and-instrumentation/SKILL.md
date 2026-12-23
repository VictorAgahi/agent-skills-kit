---
name: observability-and-instrumentation
description: Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence it works. Use when production issues are reported but you can't tell what happened from the available data.
tags: infra, backend
---

# Observability and instrumentation

Instrumentation is written with the feature, like tests: a feature shipped blind turns its first bug into archaeology instead of a query. A failure happening right now: skill `diagnosing-bugs`. Measured slowness: skill `performance-optimization`.

## 1. Define "working" first

Write the 2 to 4 questions on-call will ask about this feature (e.g. "what fraction of payments succeed on first attempt?", "why do permanent failures happen?", "is the provider slower than usual?"). Every signal must answer one. Without the questions you will log everything and learn nothing.

## 2. Pick the signal

| Signal | Answers | Cost |
|---|---|---|
| Structured log | What happened in this case? | Per event, grows with traffic |
| Metric | How often, how fast, in aggregate? | Fixed per series, cheap to query |
| Trace | Where did the time go across services? | Per request, usually sampled |

Metrics say **that** something is wrong, traces **where**, logs **why**.

## 3. Structured logs

- Events, not prose: one JSON object with a stable event name and fields (`{event: 'payment_failed', paymentId, provider, errorCode, attempt}`), never string interpolation.
- Levels: `error` an invariant broke, someone may act; `warn` degraded but handled (retry, fallback); `info` significant business event; `debug` off in production.
- **Correlation ID on every line, span and outbound call**: accept or create it at the boundary (`x-request-id`), put it in a per-request child logger, return it in the response.
- **Several entry points, one sink** (scheduler, replay endpoint, CLI): stamp an `entryPoint` field where the run starts, beside the correlation ID, and propagate both across queue metadata and headers. A field that merely correlates with an entry point is a hint, not an attribution. (Name it `entryPoint`, not `source`: ECS reserves `source.*` for network fields.)
- **Never log secrets, tokens, passwords or full PII** (skill `secrets-hygiene`): allowlist fields, never whole request bodies.

## 4. Metrics

RED on every endpoint and external dependency (Rate, Errors, Duration as a histogram); USE on resources such as queues, pools, hosts (Utilization, Saturation, Errors). OpenTelemetry metrics is the vendor-neutral API; Prometheus `prom-client` is one backend, same rules.

- **Cardinality is the failure mode**: each label combination is a series. Labels come from small fixed sets (route template `/api/tasks/:id`, `status_class="5xx"`, provider). Never user IDs, emails, request IDs, raw URLs or error text: those go to logs and traces.
- Percentiles, never averages: histograms, read p50/p95/p99.

## 5. Tracing

OpenTelemetry with auto-instrumentation (HTTP, gRPC, common DB clients), loaded before anything else. Manual spans only around meaningful units of work (`chargeProvider`) with the attributes on-call filters by. Propagate context across every async boundary (headers, queue metadata) or the trace dies at the gap. Low-rate head sampling by default; keep 100% of errors where tail sampling exists.

## 6. Alerting and runbooks

Alert on symptoms users feel (error rate > 1% for 5 min, p99 > 2s, queue age > 10 min), not causes (CPU 85%, a pod restart, disk 70%: dashboards). Every alert:
1. Is actionable; "it self-heals" means delete it.
2. Links to a runbook.
3. Has a threshold and duration justified by the SLO or history, not a guess.
4. Is **page** (user-facing, now) or **ticket** (degradation, this week); a third tier becomes noise.

Runbook in `docs/runbooks/<alert>.md`, three lines minimum: **Means** (likely cause), **First check** (the query or command), **Escalate to**. Add steps only when the first check cannot decide; five steps for the three common causes beat twenty skimmed ones. Update it when closing every incident that used it.

## 7. Verify the telemetry

In the test suite, so it stays true:

- For each likely failure of the feature (dependency down, timeout, refused input), induce it and assert that one log event or metric names that fault. A line that exists but would read the same for another fault does not count.
- Pass a marked fake secret through the feature and assert that it appears nowhere in the captured output.

By hand, before shipping:

- Force an error in staging, find it by `requestId`, fields structured (not `[object Object]`).
- Send test traffic: series appear with the expected labels and sane values.
- Follow one request across services: no broken spans.
- Fire each new alert once (temporarily lower threshold): right channel, working runbook link.

## Done when

- [ ] On-call questions written, each signal maps to one
- [ ] Logs structured with stable event names and a correlation ID; multi-entry sinks carry `entryPoint`, set at the start and propagated
- [ ] No secrets, tokens or unredacted PII in actual output
- [ ] RED metrics for every new endpoint and dependency, bounded labels, latency as a histogram
- [ ] One request traceable end to end
- [ ] Every new alert symptom-based, with a runbook, test-fired once
- [ ] Each likely failure has a test that asserts its own signal; a marked fake secret never reaches the output
- [ ] An induced staging failure was located from telemetry alone

Pre-launch gate and at-a-glance list: `references/shared/observability-checklist.md`.
