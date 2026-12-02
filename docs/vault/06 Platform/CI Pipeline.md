---
type: "platform"
phase: 1
area: "platform"
status: "active"
tags: [platform]
---
# CI Pipeline

`.github/workflows/ci.yml` runs on every PR and every push to `main` ([[S01]]):

| Job | Steps |
|---|---|
| Backend | `ruff check`, `ruff format --check`, `makemigrations --check`, `pytest --cov-fail-under=70` against a Postgres 16 service |
| Docker build | `docker build backend/plantagram-backend` (the image Render runs) |
| Frontend | `npm ci`, `eslint .`, `tsc --noEmit` |

`.github/workflows/jobs.yml` is the scheduled-jobs runner ([[ADR-086 Scheduled jobs via GitHub Actions cron]]). It runs daily at 02:30 UTC or by manual dispatch, and skips with a notice until the `API_BASE_URL` and `JOB_TOKEN` secrets exist.

The older plan (helm lint, terraform validate, kubeconform, security gates) is backlog with the k3s work ([[ADR-085 Render and Neon hosting]]).

## Related
- [[Security Gates]]
- [[Docker Images]]
- [[Testing Strategy]]
- [[Phase 1 - DevOps Platform]]
- [[DevOps MOC]]
