---
type: "feature"
phase: 4
area: "ai"
status: "todo"
doc_id: "F-12"
epic: "E3 AI Suite"
moscow: "must"
sprints: ["S05"]
tags: [feature, status/todo, moscow/must]
---
# AI Botanist

**Doc ID:** F-12  
**Phase:** [[Phase 4 - Identify and AI Botanist]]  
**Status:** todo

Gemini chat with saved history, context of the user's plants/growth/weather, photo attachments, EN/UR replies.

### Screens
- [[AI Botanist Screen]]
- [[Web AI Botanist Page]]

### User flows
- [[UF-11 Consult Botanist]]
- [[UF-12 Manage consultation history]]

### Backend
- [[identify app]]

### Services
- [[Google Gemini]]

### Decisions
- [[ADR-004 AI Botanist only]]
- [[ADR-045 Botanist context]]
- [[ADR-053 Gemini as LLM]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E3 AI Suite]] · **MoSCoW:** must · **Sprints:** [[S05]]

## User stories
- [ ] **US-AI -1** As a user I want to chat with an AI botanist that knows my plants.
    - AC: Gemini chat with history kept per conversation; context includes the user's plants, city and season.
    - AC: Answers stream in; replies use the user's language; non-plant topics are politely refused.
<!-- s00:end -->

## Related
- [[Features MOC]]
