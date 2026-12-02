---
type: "product"
tags: [product]
---
# Vision

**Plantagram** is an AI-powered plant-care companion for Pakistani home gardeners (Android). It identifies and diagnoses plants, keeps them alive with weather-aware care, makes it a habit through gamification, and connects people through a gardening community.

**Why it exists (portfolio):** this is app 1 of 4 for the Fiverr gig "AI-powered mobile apps", so it has to show real-world engineering: SDLC docs, CI, tests, a deployed backend, a premium UI, and AI features that work. See [[ADR-083 Portfolio project with real-world quality]].

## Goals
- Show off AI: species ID, disease and pest diagnosis, and a context-aware botanist chat ([[E3 AI Suite]]).
- Make the core loop sticky: add plant → reminder → care → points/streak ([[E2 Plant Care]], [[E4 Gamification]]).
- A credible social layer with real-time DMs ([[E5 Social]]).
- Bilingual EN/UR with RTL ([[Localization]]).
- Zero budget: free tiers only.

## Success criteria
- An EAS APK runs the full demo path: signup → onboarding → add plant → reminder → identify → post → DM → league.
- CI is green; 3 Maestro E2E flows pass; the backend is live on Render.
- The vault documents every feature, decision and sprint.

## Users
See [[Personas MOC]].

## Related
- [[Plantagram MOC]]
- [[Scope (MoSCoW)]]
