# CLAUDE_BRIEF — Asset Cop Simulator

Read this one file, then generate/audit everything. Companion files you will create/maintain: `FOR_MUSE.md` (handoff back to Muse) and `manifest.json` (every asset by id/category/view/tag/path — quote paths, some contain spaces).

## Division of work
- **Claude**: assets + full audit. Commit assets to this repo's folders, update status tables, write `FOR_MUSE.md` + `manifest.json`. Do not edit PNG/SVG after shipping — ship `-v2`.
- **Muse**: code. Implements assets in Roblox (Luau/Rojo), QA desktop + phone landscape + phone portrait, injects, saves, pushes game repo. Muse stands by while Claude works in Studio.
- Owner: Naimy. Studio: Enzi Studio. Listing footer exactly: `© Copyright 2026 by Enzi Studio`

## Game concept
**🚓 Cop Simulator [NEW DISTRICT]** — kid-friendly police roleplay, international market, **English UI always**. Every player is an officer. No weapons, no player villains, no griefing. Core loop: radio dispatch offers 3 mission cards → choose → waypoint → complete in 1–3 min → Coins + XP → rank up → unlock vehicles/tools/costumes/districts. Timer is a speed bonus (≤+50%), never hard failure. Co-op helpers share rewards. Understandable by a 7-year-old who cannot read: pictures first, words second.

## Current state (built, playable, private)
- **16 missions**: Catch the Burglar, Balloon Rescue (tutorial), Lost Cat, Speeding Ticket, Medicine Delivery, Broken Car, Crossing Guard, Package Delivery, Package Route (3-stop), Escort Auntie May, K-9 Sniff Trail, Net Launcher Benny, Harbor Patrol, Pursuit + pull-over, Co-op Hold Benny, Rain Patrol, Airport Lost Suitcase. City Emergency weekend event, Golden Benny.
- **8 ranks**: Cadet 0, Officer 100, Corporal 300, Sergeant 700, Lieutenant 1,300, Detective 2,200, Captain 3,500, Chief 5,500 XP. Distinct costume silhouettes per rank.
- **City**: HQ centre (spawn/locker/garage/leaderboard/mission desk/tower, enterable), ring road, Downtown + enterable Bank + Clinic + shops + enterable Donut Shop, Park, Suburb, School, Harbor + Patrol Boat, Airport + Helicopter. Living city: ambient traffic (brakes, yields to siren), pedestrians, district signs, weather + day/night, rain.
- **Vehicles**: Bike (free), Scooter, Patrol Car, Patrol Boat, Helicopter — real seat vehicles, siren Wail/Yelp/Horn.
- **Social**: Roblox filtered chat, voice OFF, Quick Words presets, Backup button, **team free chat** during team quests only (server-filtered via TextService, never raw-replicated).
- **Economy**: daily quest, login calendar, cosmetics sink, free season pass, double-coin hours. Server-authoritative, DataStore load-guard.
- **Easter egg**: 3 golden donuts → Officer Shuffle dance.
- **Characters present**: Mia (female, cat Mochi owner — mandatory), Timmy, Grandma Rose, Sam, Benny, Auntie May, Biscuit K-9, Officer Pip, school kids.
- **MISSING — mandatory**: **Enzi (male)** character does not exist yet. Standing rule for every game: Enzi (male) + Mia (female) always present. Add Enzi as NPC with a mission presence. Other names may be random.

## Known quality complaints (the bar to beat)
Owner phone playtests repeatedly: HUD blocking screen, clipped text/strokes, low contrast, glyph icons instead of drawn icons, dead buttons, overlapping elements, ugly/monotonous visuals. These must never recur — see acceptance criteria.

## Locked visual style
Toy-box police station: chunky, hand-cut, tactile, like a wooden police playset drawn with a thick marker. Not SaaS. Colour lives in icons; panels/tiles chalk-white. Organic imperfection: varied corner radii, tiles tilt ~1°, hard offset shadows, no blur. Centre 60% of screen stays empty.

Palette (exact):
| Token | Hex | Role |
|---|---|---|
| chalk | #F4F6F9 | panels/tiles/pills |
| paper | #E2E8F0 | icon backing, tracks |
| navy | #1E3A8A | headers, siren, rank surfaces |
| sky | #3B82F6 | XP fill, info, selected |
| gold | #F59E0B | primary CTA, coins, rank badge |
| red | #EF4444 | siren, alerts |
| green | #10B981 | complete, owned, ready |
| ink | #141E30 | outlines, hard shadows, dark text |
Supporting: gold-soft #FCD34D, green-soft #34D399, red-dark #B91C1C, green-dark #047857, cream #FEF3C7.
Text: white only on navy/red-dark/green-dark/ink; ink on chalk/paper/gold/sky/green. Never white on sky/green/red/gold. Contrast ≥4.5:1.
Type: Fredoka (display/CTA/numbers) + Nunito/Gotham (body). Sentence case. Body ≥12px phone.
Spacing scale 4/8/12/16/24 only. Stroke 2–3px ink. Hard shadow 0 3 0 / 0 5 0 ink.
Costume: navy peaked cap gold star, sky shirt, navy vest gold star + PATROL back, reflective yellow stripe, navy trousers, utility belt. Player face/skin/hair remain theirs; hair tucked on duty.

## HUD rules (hard gates)
- HUD never blocks the screen or hides game info; centre empty; coverage ≤16% landscape.
- No overlapping elements, no clipped/overflowing text or strokes, portrait AND landscape AND desktop. Scroll containers inset so card strokes fully visible.
- Buttons attractive, distinct accent per action, press animation, content centred as a group with balanced padding.
- **Icons are drawn images/vector shapes, never keyboard glyphs** (no ★●▲■$, chevrons, arrows as text) and never emoji.
- **No dead buttons**: every tappable element does something visible.
- Single contextual CTA; compass was removed permanently — do not re-add.
- Profile order top-left: rank / XP bar / XP numbers **below** bar.
- Safe areas: nothing under native Roblox menu pill, joystick, or jump button. Modal panels hide minimap/edge arrow/banner.
- Mockup first (HTML boards), owner approves, then implement.
- Never `UIGradient` on TextButton/TextLabel (tints text).

## Assets needed (by folder)
- **Building/**: Police HQ + interior, Bank, Donut Shop, Clinic, Toy Shop, Suburb House 1–2, School, Harbor, Airport, Park, Downtown Block. Three-quarter + front elevation + `part-spec.md` (parts, sizes in studs, exact hex) per building, like Santa landmarks.
- **Character/**: 8 rank officers, **Enzi (new)**, Mia, Timmy, Grandma Rose, Sam, Benny, Auntie May, Officer Pip, Biscuit, school kids, pedestrians. Full-body + happy + portrait each.
- **Vehicle/**: Patrol Bike, Scooter, Patrol Car, SUV Interceptor, Patrol Boat, Helicopter. Side + three-quarter.
- **UI/**: full icon set (every action), 9-slice panels/buttons states idle/hover/press/disabled, slots, progress bars, HTML mockup boards for HUD/dispatch/shop/garage/daily/radio/ranks/onboarding.
- **Items/**: ticket notebook, radar, torch, cuffs, net launcher, golden donut, balloon, Mochi, medicine, package, suitcase.
- **Environment/**: trees, lamps, props, roads, weather.
- **Textures/**: seamless 512 tiles (asphalt, sidewalk, grass, brick, wood, roof) + tiling advice README.
- **Audio/**: `AUDIO_SPEC.md` shopping list (music layers, siren, foley, voice) — audio is recorded/licensed, not generated; licence note per file.
- **Reference/**: style boards (key art, character lineup, building lineup, colour script) — guides, not game assets. `Reference/Current State/` holds existing QA captures index.

## Formats & naming
- Icons/items/portraits: 512×512 PNG transparent + SVG source. Buildings/characters/vehicles: 1024×1024 + SVG. Character full-body/happy 1024, portraits 512.
- Item files: `item-<slug>-v1.png`. All files kebab-case versioned `-v1`, revisions `-v2`.
- HTML mockups: single self-contained file per board, 1280×720 + portrait 390×844, CSS design tokens exact, inline SVG icons, no framework/external images, all states (normal/press/disabled/badge/panel open).
- Textures: seamless 512 + SVG, one palette colour ± shades, tint in engine, subtle.
- Audio: WAV + OGG, 44.1 kHz, peak ≤ −3 dBFS, music −14 LUFS, licence template per file.
- Acceptance: proportional spacing never cramped, no clipped strokes (≥24px margin on 512 canvas), centred button groups, contrast ≥4.5:1, thematic drawn icon per action, readable at 32px, English only, Enzi + Mia present.

## Priority order
P0 style proof: Officer (Sergeant), Enzi, Mia, Police HQ, Patrol Car, HUD board. P1 core: remaining ranks/NPCs, buildings, vehicles, UI set, items. P2 depth: environment, textures, audio spec, reference boards, onboarding.

## Blockers / do-not-touch
- Game is **PRIVATE**. Public activation blocked: needs `legacy-universe:manage` + `universe:write` MCP scopes granted in Studio, or Creator Dashboard Public + maturity questionnaire (owner only). Kids/Select under-16 path needs ID verification + 2SV + Plus/Premium or 1,000 R$ fee — owner decisions, never spend/KYC for owner.
- **Monetization already exists — do not recreate**: 5 gamepasses (2x Coins 299, VIP 499, 2x XP 249, Extra Garage 149, Radio Pack 99 R$) + 7 developer products (coin packs, instant complete, lucky boost, revive daily). No pay-to-win: ranks/districts/base vehicles/missions stay free.
- Deferred by owner: private server, subscription, group, badge. Do not create/spend Robux.
- Save ≠ publish. Publish is owner's Studio step (Option+P) unless scopes granted.
- Universe 10784762273, Place 107701528137709. Santa Gift Rush is a different place — never overwrite it.
- Icon/thumbnail exist (COP SIM! text); refresh only if style changes, keep text readable at 96/320px.

## Workflow
Claude commits assets per set into matching folders, updates README status (Needed → Ready → Approved), maintains `manifest.json` + `FOR_MUSE.md` noting breaking changes first. Muse pulls, implements, QA three form factors, reports implemented vs deferred. Note what needs changing instead of editing shipped PNG/SVG.
