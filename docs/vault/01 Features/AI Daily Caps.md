---
type: "feature"
phase: 4
area: "ai"
status: "todo"
doc_id: "-"
epic: "E3 AI Suite"
moscow: "must"
sprints: ["S05"]
tags: [feature, status/todo, moscow/must]
---
# AI Daily Caps

**Doc ID:** -  
**Phase:** [[Phase 4 - Identify and AI Botanist]]  
**Status:** todo

Per-user daily caps (20 messages / 10 IDs, admin-configurable), visible counter, graceful fallback.

### Screens
- [[AI Botanist Screen]]

### Backend
- [[identify app]]

### Services
- [[Google Gemini]]
- [[Pl@ntNet API]]

### Decisions
- [[ADR-044 AI daily caps]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E3 AI Suite]] · **MoSCoW:** must · **Sprints:** [[S05]]

## User stories
- [ ] **US-AI -1** As the operator I want per-user daily AI caps so that the free quotas last.
    - AC: Defaults: 10 scans and 30 chat messages per day, editable in admin.
    - AC: The UI shows remaining uses; hitting a cap returns 429 with the reset time.
<!-- s00:end -->

## Related
- [[Features MOC]]
