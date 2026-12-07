---
name: homelab-monitoring
description: Monitoring coverage for a self-hosted lab - external black-box checks outside the lab's failure domain, a dead-man switch for every timer and backup, alert hygiene (keyword checks, stale monitors), Cloudflare Access protected endpoints. Use when exposing a new service, adding a systemd timer or backup job, choosing an uptime tool, or auditing what is not monitored.
tags: infra, observability
---

# Home-lab monitoring

A monitor that runs inside the lab goes down with the lab. Coverage takes three layers, and each answers a different question:

| Layer | Question | Runs where | Example tools |
|---|---|---|---|
| External black-box | Can a visitor reach the service right now? | Outside (SaaS or a VPS) | Better Stack, UptimeRobot, Gatus on a VPS, Upptime |
| Dead-man switch | Did the job that should have run actually run? | SaaS that waits for a ping | healthchecks.io (self-hosting it brings back the shared-fate problem) |
| In-lab metrics | Why is it slow or full? | Inside | Prometheus, Pulse, node_exporter |

The alert channel must not be hosted in the lab either. A Telegram bot hosted elsewhere is fine; a webhook to a lab VM is not.

Free-tier limits change often (vendor claim). Check the pricing page on the day of the decision and do not quote a figure from memory.

## Rules

1. **Every public hostname gets an external check.** Sources of truth: cloudflared ingress / tofu tunnel resources, Kamal `proxy.host`. Check for a keyword in the body, not only the status code: a Cloudflare or proxy error page can return 200.
2. **Every timer, cron job and backup pings a dead-man switch.** It pings on success and on failure, with a grace period that matches the schedule. A job that stops running raises no error: only a missing ping detects it.
   ```ini
   # backup.service (excerpt)
   EnvironmentFile=/etc/hc/backup.env        # HC_URL=..., mode 0600, deployed from sops
   ExecStartPre=-/usr/bin/curl -fsS -m 10 --retry 3 ${HC_URL}/start
   ExecStartPost=/usr/bin/curl -fsS -m 10 --retry 3 ${HC_URL}
   OnFailure=hc-fail@backup.service           # template unit that pings ${HC_URL}/fail
   ```
   The ping URL is a capability: whoever holds it can hide a failure. Store it in sops, never in the repo in plain text.
3. **A lab heartbeat.** A timer inside the lab pings every 5 minutes, which detects a power or ISP outage with no other monitor.
4. **Endpoints behind Cloudflare Access.** Use an Access service token (Service Auth policy) whose `CF-Access-Client-Id` / `CF-Access-Client-Secret` headers are given to the monitor, scoped to one health path. Never bypass Access for the whole app to make monitoring easier. Put the token's expiry date in the repo's expiry list.
5. **No eternally red monitor.** A monitor that has been down for more than 7 days gets fixed or deleted. Evidence: in dixneuf19/upptime, an API check returned 404 for a year without anyone acting on it (local measurement on the cloned repo, 2026-12-07). One ignored alert teaches people to ignore all of them.
6. **Exposure test is not uptime.** A test asserting that something must NOT be public (open ports, admin UI) is a separate job and stays separate.

## Coverage audit (read-only)

1. List the public hostnames from the repo (tunnel resources, Kamal configs), not from memory.
2. List the timers on each host: `systemctl list-timers --all --no-pager` (read-only SSH).
3. Compare against the monitor inventory. Keep it in the repo, for example `monitoring.yaml` with `hostname -> monitor`, `timer -> check`. A SaaS dashboard alone does not version anything.
4. Report three lists: uncovered, covered, orphan monitors (whose target no longer exists). Propose the changes and let the user apply them.

## Choosing an external tool

- **Upptime** (GitHub Actions + Pages). Free on a public repo; it publishes a status page and keeps history in git. Costs: the repo grows with bot commits (dixneuf19/upptime: 28 948 commits and a 1.8 GiB pack for about 30 KB of config, local measurement 2026-12-07). Under load, GitHub delays `*/5` schedules, so the real cadence is coarser. A private repo uses many Actions minutes. The endpoint list is public. Worth it only if a public status page is wanted.
- **SaaS black-box** (Better Stack, UptimeRobot). No maintenance. Config is not versioned unless the API is used.
- **Gatus on a small VPS.** Config in YAML (can be deployed by Ansible), conditions on status, body, certificate expiry and DNS. More work, but versioned and outside the lab.
- **Uptime Kuma in the lab.** Only for internal checks. It never counts as the external layer.

## Not for this skill

Metrics and dashboards inside an app (observability-and-instrumentation), Prometheus rules (prometheus).
