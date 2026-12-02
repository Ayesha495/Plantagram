---
type: "platform"
status: "active"
tags: [platform]
---
# Environments
| Env | API | DB | App |
|---|---|---|---|
| local | `python manage.py runserver 0.0.0.0:8000` | SQLite or local Postgres via `DATABASE_URL` | Expo Go / dev build, `EXPO_PUBLIC_API_URL=http://<LAN-IP>:8000/api` |
| production | Render web service (Docker) | Neon `main` branch | EAS `preview` APK, `EXPO_PUBLIC_API_URL=https://<service>.onrender.com/api` |

## Secrets checklist (user signs up; free tiers)
`SECRET_KEY`, `DATABASE_URL` (Neon), `GEMINI_API_KEY`, `PLANTNET_API_KEY`, `CLOUDINARY_URL`, `GOOGLE_OAUTH_CLIENT_IDS`, `BREVO_SMTP_USER/PASSWORD`, `SUPABASE_URL` + `SUPABASE_SERVICE_KEY` (server) / anon key (app), `JOB_TOKEN`, `EXPO_ACCESS_TOKEN` (EAS).

## Related
- [[Render]]
- [[Neon Postgres]]
- [[E8 Platform]]
