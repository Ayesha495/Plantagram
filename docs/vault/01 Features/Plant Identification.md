---
type: "feature"
phase: 4
area: "ai"
status: "todo"
doc_id: "F-7"
epic: "E3 AI Suite"
moscow: "must"
sprints: ["S05"]
tags: [feature, status/todo, moscow/must]
---
# Plant Identification

**Doc ID:** F-7  
**Phase:** [[Phase 4 - Identify and AI Botanist]]  
**Status:** todo

Camera/gallery identification via Pl@ntNet, explained by Gemini, Add Plant from result.

### Screens
- [[Identify Intro Screen]]
- [[Identification Type Screen]]
- [[Identification Guide Screen]]
- [[Camera Screen]]
- [[Identification Result Screen]]
- [[Web Identify Page]]

### User flows
- [[UF-06 Identify Plants]]

### Backend
- [[identify app]]

### Services
- [[Pl@ntNet API]]
- [[Google Gemini]]

### Decisions
- [[ADR-005 Pl@ntNet plus Gemini identification]]
- [[ADR-044 AI daily caps]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E3 AI Suite]] · **MoSCoW:** must · **Sprints:** [[S05]]

## User stories
- [ ] **US-PLA-1** As a user I want to photograph a plant and learn what it is.
    - AC: Up to 3 photos are sent to Pl@ntNet; the top 3 matches are shown with confidence.
    - AC: A match in the DB links to the plant page; 'Add to My Plants' is available.
    - AC: Counts against the daily scan cap.
<!-- s00:end -->

## Related
- [[Features MOC]]
