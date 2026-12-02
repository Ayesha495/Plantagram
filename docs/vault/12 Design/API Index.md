---
type: "design"
tags: [design, architecture]
---
# API Index

Base `/api/`. JWT bearer auth unless marked *public*. DRF ViewSets + routers ([[ADR-087 One-day micro-sprints, feature-first]]).

| App | Endpoints | Sprint |
|---|---|---|
| users | *public* `POST auth/signup/` `auth/login/` (`identifier` = username or email) `auth/google/` `auth/refresh/` `auth/logout/` `auth/restore/` (grace-period `restore_token`) `auth/password/reset/` `auth/password/reset/confirm/` · `GET/PATCH me/` `DELETE me/` (30-day grace) · `POST/DELETE push-tokens/` | [[S01]] ✅ |
| plants | `GET plants/` (search, filter) `plants/{id}/` `plants/categories/` `plants/recommendations/` `plants/trending/` | [[S03]] [[S04]] |
| garden | CRUD `my-plants/` · `POST my-plants/{id}/water/` · `GET tasks/?due=today` `POST tasks/{id}/done|skip/` · CRUD `growth-logs/` `journal/` | [[S03]] [[S04]] [[S08]] |
| weather | `GET weather/current/` `weather/alerts/` | [[S04]] |
| identify | `POST identify/species/` `identify/health/` (kind=disease|pest) · `GET ai/usage/` · CRUD `botanist/conversations/` · `POST botanist/conversations/{id}/messages/` (streamed) | [[S05]] |
| gamification | `GET me/points/` `levels/` `badges/` `leagues/current/` | [[S06]] |
| social | CRUD `posts/` · `GET feed/` · `POST posts/{id}/like|save/` · CRUD `comments/` · `GET users/search/` `users/{username}/` · `POST users/{username}/follow|block/` · `GET/POST follow-requests/{id}/accept|decline/` · `POST reports/` | [[S07]] |
| notifications | `GET notifications/` `POST notifications/read-all/` `GET/PATCH notifications/preferences/` | [[S07]] |
| messaging | `GET/POST threads/` `GET/POST threads/{id}/messages/` `POST threads/{id}/read/` | [[S08]] |
| content | `GET blog/` `blog/{id}/` `POST blog/` (pending) · `GET tips/current/` | [[S04]] [[S08]] |
| places | `GET nurseries/?lat&lon` | [[S09]] |
| jobs | *token* `POST internal/jobs/{weather-alerts,league-reset,purge-deleted,push-reminders}/` (`purge-deleted` live) | [[S01]] [[S04]] [[S06]] |
| ops | *public* `GET healthz/` (DB check, 503 when degraded) | [[S01]] ✅ |

Auth responses are `{user, tokens: {access, refresh}, is_new}`; errors carry a `code` (`invalid_credentials`, `too_many_attempts`, `account_pending_deletion`, `invalid_google_token`, `invalid_reset_token`, `invalid_restore_token`). See [[ADR-100 Auth tokens, login throttle and grace-period restore]].

The current code still uses function views at `plants/search/` and `plants/filter/`; they get folded into the ViewSet in [[S03]].

## Related
- [[ERD]]
- [[Architecture (C4)]]
