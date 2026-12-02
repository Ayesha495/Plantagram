---
type: "feature"
phase: 2
area: "app"
status: "todo"
doc_id: "-"
epic: "E8 Platform"
moscow: "should"
sprints: ["S02", "S09"]
tags: [feature, status/todo, moscow/should]
---
# Localization

**Doc ID:** -  
**Phase:** [[Phase 2 - App Foundation]]  
**Status:** todo

English + Urdu with full RTL; AI replies follow the app language.

### Screens
- [[Set Language Screen]]

### User flows
- [[UF-16 Set Language]]

### Backend
- [[users app]]

### Services
- [[Google Gemini]]

### Decisions
- [[ADR-006 English and Urdu]]
- [[ADR-046 AI reply language]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E8 Platform]] · **MoSCoW:** should · **Sprints:** [[S02]], [[S09]]

## User stories
- [ ] **US-LOC-1** As an Urdu reader I want every screen in Urdu with right-to-left layout.
    - AC: All UI strings come from i18n keys; no hard-coded strings (lint rule).
    - AC: Plant names and descriptions use the `_urdu` fields when present.
    - AC: Gemini replies in the user's language.
<!-- s00:end -->

## Related
- [[Features MOC]]
