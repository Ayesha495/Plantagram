---
type: "decision"
status: "accepted"
date: "2026-12-04"
tags: [decision, adr/accepted]
---
# ADR-100 Auth tokens, login throttle and grace-period restore

**Status:** accepted (2026-12-04, [[S01]])

## Context and decision
The S01 auth API needed a few choices the re-plan didn't make:

- **JWT lifetimes:** access 60 min, refresh 30 days, refresh tokens rotate on use and the old one is blacklisted (`simplejwt.token_blacklist`). Logout, password reset and account deletion blacklist every outstanding refresh token.
- **Login throttle:** 5 failed logins per minute per identifier (username or email) return `429`. The key is the identifier only, because `X-Forwarded-For` can be spoofed. The trade-off is that someone can lock a known username out for one minute.
- **Grace-period restore:** `DELETE /api/me/` sets `deletion_requested_at` and deactivates the account. A correct login during the 30 days returns `403 account_pending_deletion` with a signed `restore_token` (valid 15 min). `POST /api/auth/restore/` reactivates the account and returns tokens. The restore endpoint sits under `auth/` instead of `me/restore`, because an inactive user can't hold a valid access token.
- **Google sign-in:** the ID token is verified server-side against `GOOGLE_OAUTH_CLIENT_IDS`. Only verified Google emails are accepted. An existing account with the same email is linked. A new account gets a username derived from the email and an unusable password, and the response has `is_new: true` so the app can route to onboarding.
- **Health check:** `/api/healthz/` is answered by a middleware before host validation and the HTTPS redirect, so Render and Docker health checks on internal addresses work.

## Consequences
- The app needs a refresh interceptor that stores the rotated refresh token ([[S02]]).
- A wrong password during the grace period gets the normal generic error. Nothing reveals that the account is pending deletion.

## Supersedes / amends
- Refines [[ADR-091 Google sign-in plus password reset, no mandatory verification]] and [[ADR-096 Account deletion with grace, export deferred]].

## Related
- [[Decisions MOC]]
- [[Accounts and Profile]]
- [[Account Deletion and Export]]
