---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-086 Scheduled jobs via GitHub Actions cron

**Status:** accepted (2026-12-04, implemented in [[S01]]: `.github/workflows/jobs.yml` → `POST /api/internal/jobs/<name>/` with `Authorization: Bearer $JOB_TOKEN`; first job `purge-deleted`)

## Context and decision
Render's free tier has no cron or background workers, so there's no Celery/Redis. A scheduled GitHub Actions workflow calls token-protected `/internal/jobs/<name>/` endpoints: weather alerts (daily), league reset (weekly), deletion purge (daily), reminder push fan-out (hourly). Each job is idempotent and runs as a Django management command.

## Supersedes / amends
- [[ADR-069 Celery Redis and CronJobs]]

## Related
- [[Decisions MOC]]
- [[S00]]
