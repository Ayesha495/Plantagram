---
type: "feature"
phase: 8
area: "staff"
status: "in-progress"
doc_id: "-"
epic: "E7 Staff and Admin"
moscow: "should"
sprints: ["S01", "S08"]
tags: [feature, status/in-progress, moscow/should]
---
# Staff Dashboard

**Doc ID:** -  
**Phase:** [[Phase 8 - Staff Dashboard]]  
**Status:** in-progress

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

## Progress
- **S01:** django-unfold theme with the forest/leaf palette, a sidebar (Users, Plants), a themed Users admin (push-token inline, *Restore accounts* action) and a themed Plants admin. Staff-only.
- **Open:** report, blog, tips, badges and AI-cap actions and the stats dashboard ([[S08]]).

## Related
- [[Features MOC]]
