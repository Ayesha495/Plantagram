---
type: "platform"
phase: 1
area: "platform"
status: "deferred"
tags: [platform, status/deferred]
---
# Observability

Metrics (django-prometheus, Celery, Redis, Traefik, node), Loki logs, Tempo traces via OpenTelemetry; dashboards for cluster, API RED, jobs, AI quota, business KPIs. Sentry for crashes.

<!-- s00:start -->
**Deferred (2026-12-03):** hosting is now [[Render]] + [[Neon Postgres]] ([[ADR-085 Render and Neon hosting]]).
<!-- s00:end -->

## Related
- [[Grafana Alloy]]
- [[Grafana Cloud]]
- [[Sentry]]
- [[Alerting]]
- [[Phase 1 - DevOps Platform]]
- [[DevOps MOC]]
