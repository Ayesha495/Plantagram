---
type: "feature"
phase: 7
area: "content"
status: "todo"
doc_id: "F-20"
epic: "E6 Content and Places"
moscow: "could"
sprints: ["S09"]
tags: [feature, status/todo, moscow/could]
---
# Nearby Nurseries

**Doc ID:** F-20  
**Phase:** [[Phase 7 - Meetups Content Places]]  
**Status:** todo

OSM/Overpass nurseries cached + admin edits, OSM map, Directions deep link.

### Screens
- [[Nurseries Screen]]
- [[Nursery Detail Screen]]
- [[Web Landing Page]]

### User flows
- [[UF-21 Locate nearby nurseries]]

### Backend
- [[places app]]

### Services
- [[OpenStreetMap and Overpass]]

### Decisions
- [[ADR-034 OSM nurseries and maps]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E6 Content and Places]] · **MoSCoW:** could · **Sprints:** [[S09]]

## User stories
- [ ] **US-NEA-1** As a user I want to find plant nurseries near me with directions.
    - AC: Overpass query (shop=garden_centre and nurseries) around the stored city coordinates, cached for 24 hours.
    - AC: A map and list; tapping 'Directions' opens Google Maps.
<!-- s00:end -->

## Related
- [[Features MOC]]
