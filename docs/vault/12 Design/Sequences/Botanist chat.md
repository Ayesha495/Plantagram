---
type: "sequence"
tags: [design, sequence]
---
# Botanist chat

```mermaid
sequenceDiagram
  participant A as App
  participant API as Django API
  participant GM as Gemini
  A->>API: POST /botanist/conversations/{id}/messages {text}
  API->>API: cap check (chats); build context: user plants, city, season, language
  API->>GM: streamGenerateContent(system + history + text)
  GM-->>API: chunks
  API-->>A: streamed chunks (chunked response)
  API->>API: persist CHAT_MESSAGE pair, increment usage
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
