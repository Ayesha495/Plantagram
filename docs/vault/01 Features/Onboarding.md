---
type: "feature"
phase: 2
area: "app"
status: "todo"
doc_id: "-"
epic: "E1 Auth and Onboarding"
moscow: "must"
sprints: ["S02"]
tags: [feature, status/todo, moscow/must]
---
# Onboarding

**Doc ID:** -  
**Phase:** [[Phase 2 - App Foundation]]  
**Status:** todo

Splash, Set Location (city-level), Set Language (EN/UR), age confirmation 13+.

### Screens
- [[Splash Screen]]
- [[Set Location Screen]]
- [[Set Language Screen]]

### User flows
- [[UF-17 Create profile]]
- [[UF-16 Set Language]]

### Backend
- [[users app]]

### Decisions
- [[ADR-039 City-level location]]
- [[ADR-079 Minimum age 13]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E1 Auth and Onboarding]] · **MoSCoW:** must · **Sprints:** [[S02]]

## User stories
- [ ] **US-ONB-1** As a new user I want the app to detect my city once so that weather and nurseries are local.
    - AC: Location permission is asked once; only the city and coordinates rounded to 2 decimals are stored.
    - AC: If permission is denied, a city search picker is shown.

- [ ] **US-ONB-2** As a new user I want to pick English or Urdu so that the app speaks my language.
    - AC: Choosing Urdu switches the UI to RTL after a reload prompt.
    - AC: The choice is saved to the profile and on the device.
<!-- s00:end -->

## Related
- [[Features MOC]]
