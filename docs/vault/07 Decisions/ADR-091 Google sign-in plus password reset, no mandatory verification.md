---
type: "decision"
status: "accepted"
date: "2026-12-03"
tags: [decision, adr/accepted]
---
# ADR-091 Google sign-in plus password reset, no mandatory verification

**Status:** accepted (2026-12-03, re-plan interview)

## Context and decision
Log in with username or email + password, or Google. Password reset goes through Brevo free SMTP. Email verification is not required, to keep demo friction low.

## Supersedes / amends
- [[ADR-037 Email verification and reset]]
- [[ADR-036 Email or username plus Google sign-in]]

## Related
- [[Decisions MOC]]
- [[S00]]
