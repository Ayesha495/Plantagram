---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-085 Render and Neon hosting

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
The API runs as a Docker web service on Render's free tier; the database is Neon free Postgres. There's one production environment plus local dev. k3s/Argo/Terraform stay in the backlog as a possible DevOps showcase sprint. Trade-off: Render sleeps after 15 min idle (30–50 s cold start), so warm it up before demos.

## Supersedes / amends
- [[ADR-060 k3s on Oracle Always Free]]
- [[ADR-061 GitOps with Argo CD]]
- [[ADR-064 Staging and production]]
- [[ADR-065 Terraform and Ansible]]
- [[ADR-066 Helm chart]]
- [[ADR-067 Sealed Secrets]]
- [[ADR-068 DuckDNS and cert-manager]]
- [[ADR-080 Free subdomains]]
- [[ADR-063 Neon outside the cluster]]

## Related
- [[Decisions MOC]]
- [[S00]]
