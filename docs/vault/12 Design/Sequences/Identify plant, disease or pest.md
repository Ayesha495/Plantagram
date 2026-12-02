---
type: "sequence"
tags: [design, sequence]
---
# Identify plant, disease or pest

```mermaid
sequenceDiagram
  participant A as App
  participant API as Django API
  participant C as Cloudinary
  participant P as Pl@ntNet
  participant GM as Gemini
  A->>API: POST /identify/{species|health} (images)
  API->>API: check AI_USAGE.scans < cap (else 429 + reset time)
  API->>C: store image
  alt species
    API->>P: identify (organs, images)
    P-->>API: top matches + scores
    API->>API: match against PLANT table
  else disease / pest
    API->>GM: vision prompt → JSON schema
    GM-->>API: issue, confidence, treatment
  end
  API->>API: save SCAN, increment usage, award points
  API-->>A: result + remaining scans
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
