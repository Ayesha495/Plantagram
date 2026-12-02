---
type: "feature"
phase: 6
area: "social"
status: "todo"
doc_id: "-"
epic: "E5 Social"
moscow: "should"
sprints: ["S08"]
tags: [feature, status/todo, moscow/should]
---
# Direct Messages

**Doc ID:** -  
**Phase:** [[Phase 6 - Social]]  
**Status:** todo

1:1 text + photo, realtime, read receipts, push.

### Screens
- [[Messages Screen]]
- [[Chat Thread Screen]]

### User flows
- [[UF-30 Send Message]]

### Backend
- [[messaging app]]

### Services
- [[Supabase Realtime]]
- [[Expo Push]]

### Decisions
- [[ADR-030 Realtime DMs]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E5 Social]] · **MoSCoW:** should · **Sprints:** [[S08]]

## User stories
- [ ] **US-DIR-1** As a user I want real-time 1:1 messages with people I follow.
    - AC: Messages are stored in Postgres through the API; Supabase Realtime broadcasts them to the thread channel.
    - AC: Unread badges and push when the app is backgrounded; blocked users can't message.
<!-- s00:end -->

## Related
- [[Features MOC]]
