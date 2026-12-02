---
type: "feature"
phase: 8
area: "staff"
status: "todo"
doc_id: "-"
epic: "E7 Staff and Admin"
moscow: "should"
sprints: ["S01", "S08"]
tags: [feature, status/todo, moscow/should]
---
# Staff Dashboard

**Doc ID:** -  
**Phase:** [[Phase 8 - Staff Dashboard]]  
**Status:** todo

Role-gated web dashboard: reports, blog review, plants, tips, challenges, nurseries, cosmetics, AI caps, roles, stats.

### Screens
- [[Staff Dashboard Screen]]

### User flows
- [[UF-01 Manage Plant Database]]
- [[UF-02 Manage plant information]]
- [[UF-05 Manage Seasonal Tips]]
- [[UF-15 Curate plant care blog]]

### Backend
- [[moderation app]]
- [[content app]]
- [[plants app]]

### Decisions
- [[ADR-047 Roles]]
- [[ADR-048 Custom staff dashboard]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E7 Staff and Admin]] · **MoSCoW:** should · **Sprints:** [[S01]], [[S08]]

## User stories
- [ ] **US-STA-1** As staff I want a polished admin to moderate and manage data.
    - AC: Django admin with the Unfold theme; staff-only.
    - AC: Actions: resolve reports, approve blogs, edit plants, tips, badges and AI caps; a dashboard of key stats.
<!-- s00:end -->

## Related
- [[Features MOC]]
