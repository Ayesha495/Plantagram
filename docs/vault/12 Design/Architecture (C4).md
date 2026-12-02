---
type: "design"
tags: [design, architecture]
---
# Architecture (C4)

## Level 1 — System context
```mermaid
flowchart LR
  U([Gardener<br/>Android app user]) --> P[Plantagram]
  S([Staff]) -->|Django admin| P
  P --> PN[Pl@ntNet API<br/>species ID]
  P --> G[Gemini API<br/>vision + chat]
  P --> OM[Open-Meteo<br/>weather]
  P --> OSM[Overpass / OSM<br/>nurseries]
  P --> CL[Cloudinary<br/>images]
  P --> EX[Expo Push]
  P --> SB[Supabase Realtime<br/>DM broadcast]
  P --> BR[Brevo SMTP<br/>reset emails]
  P --> GO[Google OAuth]
```

## Level 2 — Containers
```mermaid
flowchart TB
  subgraph Device[Android device]
    APP[Expo app<br/>React Native, Expo Router,<br/>TanStack Query, Zustand, i18next]
    LN[Local notifications]
  end
  subgraph Render[Render free tier]
    API[Django + DRF API<br/>gunicorn, Docker]
    ADM[Unfold admin]
  end
  DB[(Neon Postgres)]
  GHA[GitHub Actions<br/>CI + cron jobs]
  APP -- HTTPS JSON / JWT --> API
  APP -- subscribe --> SBR[Supabase Realtime]
  API -- broadcast --> SBR
  APP -- signed upload --> CLD[Cloudinary]
  API --> DB
  ADM --> DB
  GHA -- token-protected job endpoints --> API
  API --> EXP[Expo Push] --> APP
  API --> AI[Gemini / Pl@ntNet]
  APP --> LN
```

## Backend apps (Django)
`users` · `plants` · `garden` · `weather` · `identify` (AI: scans, botanist, caps) · `gamification` · `social` · `messaging` · `notifications` · `content` (blog, tips) · `places` · `moderation` · `jobs`
See [[API Index]], [[ERD]] and the per-app notes in `04 Backend/`.

## Key decisions
[[ADR-084 Android only via EAS]] · [[ADR-085 Render and Neon hosting]] · [[ADR-086 Scheduled jobs via GitHub Actions cron]] · [[ADR-090 DMs stored in Postgres, broadcast via Supabase Realtime]] · [[ADR-053 Gemini as LLM]] · [[ADR-005 Pl@ntNet plus Gemini identification]]

## Related
- [[Architecture MOC]]
- [[ERD]]
- [[API Index]]
