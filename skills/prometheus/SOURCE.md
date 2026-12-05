# Source

- Repository: https://github.com/grafana/skills (Apache-2.0 license, see LICENSE; no NOTICE file in the repository)
- Pinned commit: 8fb72a527961f05e708f53d2a0500709e12d7970
- Original path: skills/grafana-lgtm/prometheus
- Read in full on 2026-12-05 before import: SKILL.md (the only file in the folder) and LICENSE. Checked: no script, no hook, no telemetry, no invisible Unicode, no injection text. Network: only `curl` examples against `localhost:9090` (reload and list of rules) and documentation links.
- Modifications:
  - frontmatter: line `tags: infra` added; description changed from a folded YAML block (`>`) to a single line in single quotes, same text (skills.py only reads the key's line, otherwise the "Use when" clause is not seen);
  - Alertmanager routing: `match:` (key by key) replaced by `matchers:` (`- severity = critical`, `- severity = warning`). Checked on prometheus.io/docs/alerting/latest/configuration: `match` and `match_re` are marked "DEPRECATED: Use matchers below.";
  - root LICENSE added. Everything else is identical to the source.
- Warnings:
  - Imported instead of `promql` (do not import both).
  - The section "Metrics Drilldown (Grafana 12+)" and two links are specific to Grafana and Grafana Cloud; kept as is.
  - Unverified: the PagerDuty example uses `service_key` (Events API v1); for the Events API v2, `routing_key` would be needed (from memory, to check in the Alertmanager docs).
  - The example `curl -X POST http://localhost:9090/-/reload` requires Prometheus to run with `--web.enable-lifecycle`.
- Size: SKILL.md 4,639 characters, no annex.
