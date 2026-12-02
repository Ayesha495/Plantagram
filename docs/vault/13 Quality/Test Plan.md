---
type: "quality"
tags: [quality]
---
# Test Plan
| Level | Tool | Scope | When |
|---|---|---|---|
| Static | ruff, eslint, `tsc` | whole repo | every push (CI) |
| API | pytest + pytest-django, factory_boy | every endpoint group: happy path, auth/permissions, validation, caps | every sprint |
| External APIs | `responses` mocks | Pl@ntNet, Gemini, Open-Meteo, Overpass, Expo Push | no live calls in CI |
| E2E | Maestro on the EAS APK | 1) signup → onboarding  2) add plant from DB → mark watered  3) identify species → add to My Plants | [[S10]] |
| Manual | device checklist | feature AC per sprint, RTL check | sprint review |

Target: at least 70% backend line coverage, shown in the README badge.

## Related
- [[Definition of Done]]
- [[Testing Strategy]]
- [[Maestro]]
