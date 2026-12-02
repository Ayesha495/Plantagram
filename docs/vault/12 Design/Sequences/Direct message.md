---
type: "sequence"
tags: [design, sequence]
---
# Direct message

```mermaid
sequenceDiagram
  participant S as Sender app
  participant API as Django API
  participant DB as Neon
  participant RT as Supabase Realtime
  participant R as Recipient app
  participant EP as Expo Push
  R->>RT: subscribe thread:{id} (while open)
  S->>API: POST /threads/{id}/messages
  API->>API: check follow / block rules
  API->>DB: insert MESSAGE
  API->>RT: broadcast thread:{id} {message}
  RT-->>R: message (live)
  API->>EP: push if recipient has no active subscription
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
