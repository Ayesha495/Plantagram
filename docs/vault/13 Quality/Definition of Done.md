---
type: "quality"
tags: [quality]
---
# Definition of Done
A story is done when:
1. Its acceptance criteria pass on a real Android device (Expo Go / dev build) against the deployed API.
2. The backend has pytest coverage for its endpoints (happy path + permission + validation).
3. CI is green: ruff, pytest, eslint, `tsc --noEmit`.
4. All UI strings go through i18n keys (EN and UR present).
5. No secrets in code; new env vars are added to `.env.example` and [[Environments]].
6. Vault updated: feature `status`, the sprint note's review, and a new ADR if a decision was made.
7. The PR is merged into `main` with a Conventional Commit title.

## Related
- [[Test Plan]]
- [[Sprints MOC]]
