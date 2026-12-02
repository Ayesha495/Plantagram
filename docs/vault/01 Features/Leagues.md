---
type: "feature"
phase: 5
area: "gamification"
status: "todo"
doc_id: "F-22"
epic: "E4 Gamification"
moscow: "should"
sprints: ["S06"]
tags: [feature, status/todo, moscow/should]
---
# Leagues

**Doc ID:** F-22  
**Phase:** [[Phase 5 - Gamification]]  
**Status:** todo

Seven tiers (Bronze to Diamond); weekly groups of about 30; top 5 promoted, bottom 5 demoted ([[ADR-093 Seven league tiers]]).

### Screens
- [[Leaderboard Screen]]
- [[Web Profile Page]]

### User flows
- [[UF-23 Compete in leagues]]

### Backend
- [[gamification app]]
- [[jobs and workers]]

### Decisions
- [[ADR-011 Five league tiers]]
- [[ADR-012 Weekly league groups]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E4 Gamification]] · **MoSCoW:** should · **Sprints:** [[S06]]

## User stories
- [ ] **US-LEA-1** As a user I want to compete in a weekly league with similar players.
    - AC: 7 tiers, Bronze to Diamond; groups of about 30; the top 5 are promoted and the bottom 5 demoted at the weekly reset (scheduled job).
    - AC: Leaderboard screen as in Figma 1792:35428.
<!-- s00:end -->

## Related
- [[Features MOC]]
