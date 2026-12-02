---
type: "design"
tags: [design]
---
# Design System

Taken from the HCI Figma file (Home frame `2275:46791`, read once in [[S00]]). **The Figma file has no variables or styles defined**, so these tokens were read from the frame itself. Check them against each screen's node when that screen is built. Code home: `frontend/src/theme/` (set up in [[S02]]).

## Colour
| Token | Value | Use |
|---|---|---|
| `forest` (primary) | `#184D33` | headings, card borders, primary buttons |
| `leaf` | `#38B377` | accents, progress, success |
| `leafGradient` | `#078848 → #022212` | active streak leaves, hero fills |
| `forestGradient` | `#184D33 → #38B377` | streak leaf, CTA highlights |
| `ink` | `#302509` | primary text (warm dark brown) |
| `muted` | `#4D4D4D` | secondary text, placeholders |
| `neutral200` | `#D9D9D9` | inactive states |
| `neutral500` | `#737373` | inactive gradient end |
| `surface` | `#FFFFFF` | background |
| `border` | `rgba(48,37,9,0.21)` | inputs, dividers |
| `scrim` | `rgba(0,0,0,0.77)` | overlay on photo sections |

## Typography (Google Fonts, OFL, via `@expo-google-fonts`)
- **Poppins**: UI text. ExtraLight 200 (inputs, greetings), Regular 400 (body 12–13), Medium 500 (meta 14), SemiBold 600, Bold 700 (section titles 24, names 18, card titles 14).
- **Libre Bodoni Bold**: display serif for hero numbers and card headlines (16–20), e.g. "23 day streak!", "30 °C". It gives the premium editorial feel.
- **Urdu**: Noto Nastaliq Urdu (OFL) when the locale is `ur`, with RTL.

## Shape and depth
- Radius: `sm 12`, `md 20` (inputs, chips), `lg 25` (feature cards), `xl 30` (photo cards).
- Cards: 1–2 px `forest` border, or a full-bleed photo with `scrim` and white text.
- Search pill: radius 20, shadow `0 4 2 rgba(0,0,0,.25)`.
- Signature motif: **leaf-shaped markers** (asymmetric radii 50/2) for streak days.

## Layout
- Base canvas 360×800; screen gutter 20; 8-pt spacing scale (4, 8, 12, 16, 20, 24, 32).
- Navigation: bottom tabs + drawer ([[Drawer Menu]]).

## Premium redesign rules ([[ADR-098 Keep HCI design system, redesign selected screens]])
Same palette and fonts. Add an elevation scale, Reanimated spring motion, skeleton loaders, haptics on primary actions, generous white space, and image-led cards. One accent per screen. Dark mode is out of scope.

## Related
- [[Figma Frame Index]]
- [[Screens MOC]]
- [[Architecture MOC]]
