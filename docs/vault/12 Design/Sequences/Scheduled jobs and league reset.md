---
type: "sequence"
tags: [design, sequence]
---
# Scheduled jobs and league reset

```mermaid
sequenceDiagram
  participant GH as GitHub Actions cron
  participant API as Django API
  participant DB as Neon
  GH->>API: POST /internal/jobs/league-reset (X-Job-Token) — Mondays 00:05 PKT
  API->>DB: rank memberships per group
  API->>DB: promote top 5 / demote bottom 5, award badges
  API->>DB: create next week's groups (~30 per tier)
  API-->>GH: 200 {groups, moved}
  Note over GH,API: same pattern: weather-alerts (daily), purge-deleted (daily), push-reminders (hourly)
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
