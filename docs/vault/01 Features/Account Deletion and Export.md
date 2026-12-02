---
type: "feature"
phase: 2
area: "app"
status: "in-progress"
doc_id: "-"
epic: "E1 Auth and Onboarding"
moscow: "should"
sprints: ["S01", "S09"]
tags: [feature, status/in-progress, moscow/should]
---
# Account Deletion and Export

**Doc ID:** -  
**Phase:** [[Phase 2 - App Foundation]]  
**Status:** in-progress

Immediate deactivation, permanent erase after 30 days, downloadable data export. Required by Google Play.

### Screens
- [[Settings Screen]]

### Backend
- [[users app]]
- [[jobs and workers]]

### Decisions
- [[ADR-040 Deletion grace and export]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E1 Auth and Onboarding]] · **MoSCoW:** should · **Sprints:** [[S01]], [[S09]]

## User stories
- [ ] **US-ACC-1** As a user I want to delete my account so that my data is removed.
    - AC: Deletion deactivates the account at once and purges it after a 30-day grace period (a scheduled job).
    - AC: Logging in during the grace period offers to restore the account.
<!-- s00:end -->

## Progress
- **S01 (API):** `DELETE /api/me/` deactivates the account and revokes its tokens. Login during the 30 days returns `account_pending_deletion` with a `restore_token`, and `POST /api/auth/restore/` brings the account back. `purge_deleted_users` runs daily through `jobs.yml` (`purge-deleted`). See [[ADR-100 Auth tokens, login throttle and grace-period restore]].
- **Open:** the Settings screen with delete and restore prompts ([[S09]]).

## Related
- [[Features MOC]]
