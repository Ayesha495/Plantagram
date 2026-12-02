---
type: "feature"
phase: 6
area: "social"
status: "todo"
doc_id: "F-26"
epic: "E5 Social"
moscow: "must"
sprints: ["S07"]
tags: [feature, status/todo, moscow/must]
---
# PetalPost

**Doc ID:** F-26  
**Phase:** [[Phase 6 - Social]]  
**Status:** todo

Instagram-style feed: follows (private accounts + requests), multi-photo posts, captions/tags, share/copy link, search.

### Screens
- [[PetalPost Feed Screen]]
- [[Post Detail Screen]]
- [[Profile Search Screen]]
- [[User Profile Screen]]
- [[Web PetalPost Page]]

### User flows
- [[UF-27 Manage posts]]
- [[UF-28 Manage Friends]]

### Backend
- [[social app]]

### Services
- [[Cloudinary]]

### Decisions
- [[ADR-027 Follow model]]
- [[ADR-028 Photos and stories no video]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E5 Social]] · **MoSCoW:** must · **Sprints:** [[S07]]

## User stories
- [ ] **US-PET-1** As a user I want to post photos of my plants with a caption.
    - AC: 1–5 photos per post through Cloudinary; captions are auto-filtered for banned words.
    - AC: The feed shows posts from people I follow plus my own, newest first, with infinite scroll.

- [ ] **US-PET-2** As a user I want to follow gardeners, or approve followers if my account is private.
    - AC: Following a private account creates a request; private posts are hidden until it is approved.
    - AC: Profile search by username.
<!-- s00:end -->

## Related
- [[Features MOC]]
