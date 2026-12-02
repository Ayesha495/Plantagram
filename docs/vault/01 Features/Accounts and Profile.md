---
type: "feature"
phase: 2
area: "app"
status: "todo"
doc_id: "F-17"
epic: "E1 Auth and Onboarding"
moscow: "must"
sprints: ["S01", "S02", "S09"]
tags: [feature, status/todo, moscow/must]
---
# Accounts and Profile

**Doc ID:** F-17  
**Phase:** [[Phase 2 - App Foundation]]  
**Status:** todo

Signup (name, @username, email, password), login by username or email + Google, email verification, password reset, edit profile, private account, QR share.

### Screens
- [[Login Screen]]
- [[Signup Screen]]
- [[Profile Screen]]
- [[Edit Profile Screen]]
- [[Share Profile Screen]]
- [[Web Profile Page]]

### User flows
- [[UF-17 Create profile]]
- [[UF-18 Log in]]
- [[UF-19 Manage profile]]

### Backend
- [[users app]]

### Services
- [[Google OAuth]]
- [[Transactional Email]]

### Decisions
- [[ADR-036 Email or username plus Google sign-in]]
- [[ADR-037 Email verification and reset]]
- [[ADR-038 No phone number]]

<!-- s00:start -->
## Scope (2026-12-03)
**Epic:** [[E1 Auth and Onboarding]] · **MoSCoW:** must · **Sprints:** [[S01]], [[S02]], [[S09]]

## User stories
- [ ] **US-ACC-1** As a new user I want to sign up with username, email and password so that I get my own garden.
    - AC: Username and email are unique (case-insensitive); the password passes Django validators.
    - AC: Success returns JWT access + refresh tokens and the user.

- [ ] **US-ACC-2** As a user I want to log in with my username or my email so that I don't need to remember which one I used.
    - AC: One identifier field accepts either.
    - AC: Wrong credentials return one generic error; 5 failures per minute are throttled.

- [ ] **US-ACC-3** As a user I want to continue with Google so that sign-up takes one tap.
    - AC: The Google ID token is verified server-side; an account is created or linked by email.
    - AC: A new Google user goes to onboarding.

- [ ] **US-ACC-4** As a user who forgot my password I want a reset email so that I can get back in.
    - AC: The email arrives through Brevo SMTP with a single-use token valid for 1 hour.
    - AC: The response is the same whether or not the email exists.

- [ ] **US-ACC-5** As a user I want to edit my profile (photo, bio, city, language, private toggle).
    - AC: The photo is uploaded to Cloudinary through a signed upload.
    - AC: Changes show immediately in the profile header.
<!-- s00:end -->

## Related
- [[Features MOC]]
