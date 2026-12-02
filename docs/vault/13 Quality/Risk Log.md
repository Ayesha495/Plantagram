---
type: "quality"
tags: [quality]
---
# Risk Log
| # | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Scope is larger than 7 days | High | Medium | The deadline extends ([[ADR-087 One-day micro-sprints, feature-first]]); Must items first | Ayesha |
| R2 | Gemini/Pl@ntNet free quotas or rate limits | Medium | High | [[AI Daily Caps]]; cache results; mocked in CI | Claude |
| R3 | Render cold start during a demo | High | Medium | Warm `/healthz` before demos; loading skeletons in the app | Ayesha |
| R4 | Expo push / notifications need a dev build | Medium | Medium | Test on an EAS dev build from [[S04]] | Claude |
| R5 | Figma has no tokens; screens are inconsistent | Medium | Low | [[Design System]] is the source of truth | Claude |
| R6 | Neon 0.5 GB limit | Low | Medium | Images on Cloudinary; prune scans and chats after 90 days | Claude |
| R7 | Supabase free project pauses after 7 days inactive | Medium | Medium | Weekly keep-alive in the GitHub Actions cron | Claude |
| R8 | Token budget overrun | Medium | Medium | Fresh session per sprint; vault as memory; no full-page Figma reads | Claude |

## Related
- [[Sprints MOC]]
