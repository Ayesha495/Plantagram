---
type: "feature"
phase: 6
area: "social"
status: "todo"
doc_id: "-"
epic: "E5 Social"
moscow: "should"
sprints: ["S07"]
tags: [feature, status/todo, moscow/should]
---
# Moderation

**Doc ID:** -  
**Phase:** [[Phase 6 - Social]]  
**Status:** todo

Report + block + admin queue; free profanity filter (EN/UR/Roman Urdu) and image moderation.

### Screens
- [[Staff Dashboard Screen]]

### Backend
- [[moderation app]]
- [[social app]]

### Decisions
- [[ADR-033 Moderation with auto-filter]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E5 Social]] · **MoSCoW:** should · **Sprints:** [[S07]]

## User stories
- [ ] **US-MOD-1** As a user I want to report content and block people.
    - AC: Reports go to the admin queue; a blocked user can't see my content or DM me.
    - AC: Content reported 3 or more times is auto-hidden until reviewed.
<!-- s00:end -->

## Related
- [[Features MOC]]
