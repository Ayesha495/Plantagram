---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-087 One-day micro-sprints, feature-first

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
Agile with 1-day sprints S00–S10. Each sprint is a vertical slice (model → API → screen → test → docs) on branch `feat/sNN-*`, merged by PR. If a sprint slips, the deadline extends; scope is not cut. MoSCoW tags order the work.

## Supersedes / amends
- [[ADR-059 Branch per phase with PRs]]
- [[ADR-075 Platform first]]
- [[ADR-082 Build order]]

## Related
- [[Decisions MOC]]
- [[S00]]
