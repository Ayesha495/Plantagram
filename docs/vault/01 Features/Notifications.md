---
type: "feature"
phase: 6
area: "social"
status: "todo"
doc_id: "-"
epic: "E5 Social"
moscow: "must"
sprints: ["S07"]
tags: [feature, status/todo, moscow/must]
---
# Notifications

**Doc ID:** -  
**Phase:** [[Phase 6 - Social]]  
**Status:** todo

In-app centre + Expo push (Android) + web push.

### Screens
- [[Notifications Screen]]
- [[Web Notifications Panel]]

### Backend
- [[social app]]

### Services
- [[Expo Push]]
- [[Web Push]]

### Decisions
- [[ADR-024 Notification channels]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E5 Social]] · **MoSCoW:** must · **Sprints:** [[S07]]

## User stories
- [ ] **US-NOT-1** As a user I want a notifications centre and push alerts for social activity.
    - AC: Covers likes, comments, follows/requests, DMs, league results, badges and weather alerts.
    - AC: Expo push tokens are registered per device; preferences can be toggled per category.
<!-- s00:end -->

## Related
- [[Features MOC]]
