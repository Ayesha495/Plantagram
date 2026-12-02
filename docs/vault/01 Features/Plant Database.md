---
type: "feature"
phase: 3
area: "app"
status: "todo"
doc_id: "F-1"
epic: "E2 Plant Care"
moscow: "must"
sprints: ["S03"]
tags: [feature, status/todo, moscow/must]
---
# Plant Database

**Doc ID:** F-1  
**Phase:** [[Phase 3 - Core Plant Care]]  
**Status:** todo

Curated Pakistan core (~150-300, Urdu) + Trefle long tail; search, filters (F-15), detail, Add Plant.

### Screens
- [[Plant Database Screen]]
- [[Plant Detail Screen]]
- [[Web Plant Information Page]]

### User flows
- [[UF-01 Manage Plant Database]]
- [[UF-02 Manage plant information]]

### Backend
- [[plants app]]

### Services
- [[Trefle API]]
- [[Google Gemini]]

### Decisions
- [[ADR-019 Curated core plus Trefle]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E2 Plant Care]] · **MoSCoW:** must · **Sprints:** [[S03]]

## User stories
- [ ] **US-PLA-1** As a user I want to search and filter about 150 plants common in Pakistan so that I can learn their care.
    - AC: Search by English/Urdu/scientific name; filter by category, care level, sunlight, indoor/outdoor.
    - AC: Results are paginated and cached offline (read-only).

- [ ] **US-PLA-2** As a user I want a plant detail page with care needs.
    - AC: Shows water frequency, light, temperature, humidity, difficulty and tips in EN/UR.
    - AC: Has an 'Add to My Plants' button.
<!-- s00:end -->

## Related
- [[Features MOC]]
