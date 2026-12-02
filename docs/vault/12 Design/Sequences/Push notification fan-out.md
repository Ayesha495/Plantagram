---
type: "sequence"
tags: [design, sequence]
---
# Push notification fan-out

```mermaid
sequenceDiagram
  participant API as Django API
  participant DB as Neon
  participant EP as Expo Push API
  participant D as Device
  API->>DB: create NOTIFICATION (like, comment, follow, badge, league, alert)
  API->>DB: read PUSH_TOKEN + preferences
  API->>EP: send batch (≤100)
  EP-->>D: push
  EP-->>API: tickets → drop invalid tokens
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
