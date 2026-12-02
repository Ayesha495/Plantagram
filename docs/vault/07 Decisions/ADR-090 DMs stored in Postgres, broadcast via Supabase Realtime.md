---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-090 DMs stored in Postgres, broadcast via Supabase Realtime

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
The API writes each message to Postgres, then broadcasts it on a Supabase Realtime channel (free tier) for the thread. The app subscribes while the thread is open. This avoids long-lived sockets on Render's sleeping free tier.

## Supersedes / amends
- [[ADR-030 Realtime DMs]]

## Related
- [[Decisions MOC]]
- [[S00]]
