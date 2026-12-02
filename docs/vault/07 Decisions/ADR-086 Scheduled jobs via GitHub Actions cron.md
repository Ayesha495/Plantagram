---
type: "decision"
status: "proposed"
date: "2026-12-03"
tags: [decision, adr/proposed]
---
# ADR-086 Scheduled jobs via GitHub Actions cron

**Status:** proposed (2026-12-03, re-plan interview)

## Context and decision
Render's free tier has no cron or background workers, so there's no Celery/Redis. A scheduled GitHub Actions workflow calls token-protected `/internal/jobs/<name>/` endpoints: weather alerts (daily), league reset (weekly), deletion purge (daily), reminder push fan-out (hourly). Each job is idempotent and runs as a Django management command.

## Supersedes / amends
- [[ADR-069 Celery Redis and CronJobs]]

## Related
- [[Decisions MOC]]
- [[S00]]
