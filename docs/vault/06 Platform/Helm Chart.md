---
type: "platform"
phase: 1
area: "platform"
status: "deferred"
tags: [platform, status/deferred]
---
# Helm Chart

`deploy/helm/plantagram`: api, worker, web Deployments, CronJobs, migration PreSync Job, HPA, PDB, NetworkPolicies, probes; per-env values.

<!-- s00:start -->
**Deferred (2026-12-03):** hosting is now [[Render]] + [[Neon Postgres]] ([[ADR-085 Render and Neon hosting]]).
<!-- s00:end -->

## Related
- [[Argo CD]]
- [[Celery and Redis]]
- [[Staging Environment]]
- [[Production Environment]]
- [[Phase 1 - DevOps Platform]]
- [[DevOps MOC]]
