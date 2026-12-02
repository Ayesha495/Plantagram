---
type: "feature"
phase: 4
area: "ai"
status: "todo"
doc_id: "F-10"
epic: "E3 AI Suite"
moscow: "must"
sprints: ["S05"]
tags: [feature, status/todo, moscow/must]
---
# Disease Identification

**Doc ID:** F-10  
**Phase:** [[Phase 4 - Identify and AI Botanist]]  
**Status:** todo

Gemini vision diagnosis with cause, symptoms and treatment (AI replaces the doc's botanist hand-off).

### Screens
- [[Identification Result Screen]]

### User flows
- [[UF-09 Identify disease]]

### Backend
- [[identify app]]

### Services
- [[Google Gemini]]

### Decisions
- [[ADR-004 AI Botanist only]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E3 AI Suite]] · **MoSCoW:** must · **Sprints:** [[S05]]

## User stories
- [ ] **US-DIS-1** As a user I want to photograph a sick plant and get a diagnosis with treatment.
    - AC: Gemini vision returns structured JSON: issue, confidence, symptoms, treatment steps, prevention.
    - AC: The result can be saved to the plant's journal.
<!-- s00:end -->

## Related
- [[Features MOC]]
