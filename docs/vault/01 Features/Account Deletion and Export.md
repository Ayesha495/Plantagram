---
type: "feature"
phase: 2
area: "app"
status: "todo"
doc_id: "-"
epic: "E1 Auth and Onboarding"
moscow: "should"
sprints: ["S01", "S09"]
tags: [feature, status/todo, moscow/should]
---
# Account Deletion and Export

**Doc ID:** -  
**Phase:** [[Phase 2 - App Foundation]]  
**Status:** todo

Immediate deactivation, permanent erase after 30 days, downloadable data export. Required by Google Play.

### Screens
- [[Settings Screen]]

### Backend
- [[users app]]
- [[jobs and workers]]

### Decisions
- [[ADR-040 Deletion grace and export]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E1 Auth and Onboarding]] · **MoSCoW:** should · **Sprints:** [[S01]], [[S09]]

## User stories
- [ ] **US-ACC-1** As a user I want to delete my account so that my data is removed.
    - AC: Deletion deactivates the account at once and purges it after a 30-day grace period (a scheduled job).
    - AC: Logging in during the grace period offers to restore the account.
<!-- s00:end -->

## Related
- [[Features MOC]]
