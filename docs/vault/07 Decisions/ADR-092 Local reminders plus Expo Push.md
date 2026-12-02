---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-092 Local reminders plus Expo Push

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
Watering reminders are scheduled on the device (expo-notifications). Server events (social, DMs, leagues, weather alerts) go through the Expo Push API. No web push.

## Supersedes / amends
- [[ADR-024 Notification channels]]
- [[ADR-023 Reminder timing]]

## Related
- [[Decisions MOC]]
- [[S00]]
