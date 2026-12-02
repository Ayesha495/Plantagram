---
type: "sequence"
tags: [design, sequence]
---
# Auth and Google sign-in

```mermaid
sequenceDiagram
  participant A as App
  participant G as Google
  participant API as Django API
  participant DB as Neon
  A->>G: Google sign-in (expo-auth-session)
  G-->>A: id_token
  A->>API: POST /auth/google {id_token}
  API->>G: verify token (google-auth certs)
  API->>DB: get or create user by email / google_sub
  API-->>A: {access, refresh, user, is_new}
  alt is_new
    A->>A: route to onboarding (city, language)
  end
  Note over A,API: access expires → POST /auth/refresh (axios interceptor)
```

## Related
- [[Architecture (C4)]]
- [[API Index]]
