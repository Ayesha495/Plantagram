---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-096 Account deletion with grace, export deferred

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
Deletion deactivates the account at once and purges it after 30 days (a scheduled job); logging in during the grace period offers a restore. Data export goes to the backlog.

## Supersedes / amends
- [[ADR-040 Deletion grace and export]]

## Related
- [[Decisions MOC]]
- [[S00]]
