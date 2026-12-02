---
type: "backend"
phase: 2
area: "backend"
tags: [backend]
---
# users app

Custom `User` (login by username or email), Google auth, email verify/reset, profile, privacy, location (city-level), language, reminder time, deletion + export. Existing app.

**S01 state:** `USERNAME_FIELD = username`, case-insensitive unique username/email constraints, fields `name`, `bio`, `is_private`, `deletion_requested_at`; `PushToken` model; `UsernameOrEmailBackend`; views in `users/views.py`, helpers in `users/services.py`; `purge_deleted_users` command. Unfold admin with a *Restore accounts* action. See [[ADR-100 Auth tokens, login throttle and grace-period restore]].

## Related
- [[Accounts and Profile]]
- [[Onboarding]]
- [[Account Deletion and Export]]
- [[Localization]]
- [[Phase 2 - App Foundation]]
- [[Architecture MOC]]
