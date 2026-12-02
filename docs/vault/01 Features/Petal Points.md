---
type: "feature"
phase: 5
area: "gamification"
status: "todo"
doc_id: "F-25"
epic: "E4 Gamification"
moscow: "should"
sprints: ["S06"]
tags: [feature, status/todo, moscow/should]
---
# Petal Points

**Doc ID:** F-25  
**Phase:** [[Phase 5 - Gamification]]  
**Status:** todo

In-app currency from care, challenges/achievements, social and learning (daily caps); spent on cosmetics only.

### Screens
- [[Profile Screen]]

### User flows
- [[UF-26 Claim Rewards]]

### Backend
- [[gamification app]]

### Decisions
- [[ADR-008 Points and badges only]]
- [[ADR-009 Cosmetics-only spending]]
- [[ADR-015 Point sources and caps]]
- [[ADR-016 Honour-system anti-cheat]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E4 Gamification]] · **MoSCoW:** should · **Sprints:** [[S06]]

## User stories
- [ ] **US-PET-1** As a user I want points for caring for my plants and taking part.
    - AC: An append-only ledger; sources: watering, growth log, ID, post, comment; per-source daily caps.
    - AC: The total is shown in the profile header.
<!-- s00:end -->

## Related
- [[Features MOC]]
