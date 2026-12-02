---
type: "feature"
phase: 3
area: "app"
status: "todo"
doc_id: "F-14"
epic: "E2 Plant Care"
moscow: "must"
sprints: ["S04"]
tags: [feature, status/todo, moscow/must]
---
# Care Schedules

**Doc ID:** F-14  
**Phase:** [[Phase 3 - Core Plant Care]]  
**Status:** todo

Auto defaults from plant DB + setup, user-editable, weather-aware for outdoor plants (watering guide).

### Screens
- [[Plant Card Screen]]
- [[Web Plant Care Card]]

### User flows
- [[UF-14 Manage Plant Watering Schedule]]

### Backend
- [[garden app]]
- [[weather app]]

### Services
- [[Open-Meteo]]

### Decisions
- [[ADR-017 Weather-aware schedules]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E2 Plant Care]] · **MoSCoW:** must · **Sprints:** [[S04]]

## User stories
- [ ] **US-CAR-1** As a user I want a watering schedule per plant that adapts to the weather.
    - AC: Base interval = the plant's `water_frequency_days`; skipped when rain is at least 5 mm forecast; shortened by 1 day when the high is at least 38 °C (Open-Meteo).
    - AC: 'Mark watered' logs a CareTask and reschedules.
<!-- s00:end -->

## Related
- [[Features MOC]]
