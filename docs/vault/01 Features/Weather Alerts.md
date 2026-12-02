---
type: "feature"
phase: 3
area: "app"
status: "todo"
doc_id: "F-11"
epic: "E2 Plant Care"
moscow: "should"
sprints: ["S04"]
tags: [feature, status/todo, moscow/should]
---
# Weather Alerts

**Doc ID:** F-11  
**Phase:** [[Phase 3 - Core Plant Care]]  
**Status:** todo

Weather screen + push alerts on enabled thresholds (wind, heavy rain, frost/snow, heat).

### Screens
- [[Weather Screen]]

### User flows
- [[UF-10 Manage Weather Alerts]]

### Backend
- [[weather app]]
- [[jobs and workers]]

### Services
- [[Open-Meteo]]
- [[Expo Push]]

### Decisions
- [[ADR-022 Push weather alerts]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E2 Plant Care]] · **MoSCoW:** should · **Sprints:** [[S04]]

## User stories
- [ ] **US-WEA-1** As a user I want alerts for heatwave, frost or heavy rain in my city so that I can protect my plants.
    - AC: A daily check per city (scheduled job); thresholds: high 40 °C or above, low 2 °C or below, rain 20 mm or more.
    - AC: Sent as an Expo push plus an entry in the notifications centre.
<!-- s00:end -->

## Related
- [[Features MOC]]
