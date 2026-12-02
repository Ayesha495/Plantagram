---
type: "feature"
phase: 3
area: "app"
status: "todo"
doc_id: "F-3"
epic: "E2 Plant Care"
moscow: "must"
sprints: ["S04"]
tags: [feature, status/todo, moscow/must]
---
# Care Reminders

**Doc ID:** F-3  
**Phase:** [[Phase 3 - Core Plant Care]]  
**Status:** todo

Task reminders with a default time + per-task override, quiet hours; task guides; skip/done.

### Screens
- [[Task Reminder Screen]]
- [[Task Guide Screen]]

### User flows
- [[UF-04 Set gardening reminders]]

### Backend
- [[garden app]]
- [[jobs and workers]]

### Services
- [[Expo Push]]
- [[Web Push]]

### Decisions
- [[ADR-023 Reminder timing]]
- [[ADR-024 Notification channels]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E2 Plant Care]] · **MoSCoW:** must · **Sprints:** [[S04]]

## User stories
- [ ] **US-CAR-1** As a user I want a phone reminder when a plant needs care.
    - AC: Local notifications through expo-notifications at the user's preferred time, with quiet hours respected.
    - AC: The schedule is re-synced when tasks change.
<!-- s00:end -->

## Related
- [[Features MOC]]
