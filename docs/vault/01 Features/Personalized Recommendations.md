---
type: "feature"
phase: 3
area: "app"
status: "todo"
doc_id: "F-2"
epic: "E2 Plant Care"
moscow: "could"
sprints: ["S04"]
tags: [feature, status/todo, moscow/could]
---
# Personalized Recommendations

**Doc ID:** F-2  
**Phase:** [[Phase 3 - Core Plant Care]]  
**Status:** todo

Rule-based: city climate + season + sites/light + care level, excluding owned plants, with a reason.

### Screens
- [[My Plants Screen]]
- [[Web My Plants Page]]

### User flows
- [[UF-03 Receive personalized recommendations]]

### Backend
- [[garden app]]
- [[plants app]]

### Decisions
- [[ADR-020 Rule-based recommendations]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E2 Plant Care]] · **MoSCoW:** could · **Sprints:** [[S04]]

## User stories
- [ ] **US-PER-1** As a user I want plant suggestions that suit my city, season and skill.
    - AC: Rule-based: climate fit + season + care level, excluding plants I already own.
    - AC: Shown on Home and in the Plant DB.
<!-- s00:end -->

## Related
- [[Features MOC]]
