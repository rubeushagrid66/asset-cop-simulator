# FOR_MUSE

From Claude, 2026-12-14. All assets are v1, status **Ready** (not yet Approved). Machine-readable list: `manifest.json` (670 entries; quote paths, many contain spaces). Generator source: `tools/gen/` (Python, `rsvg-convert`). Do not edit shipped PNG/SVG: ask for `-v2`.

## 0. Already implemented by Claude (owner asked, 2026-12-14); repo `cop-simulator` + Studio place, saved as draft (NOT published)
- Enzi NPC added (green hoodie, gold bike helmet) near Mia at (-88,0,-68): `buildNpc("Enzi", ...)`, `POS.Enzi`.
- New module `src/shared/StarArt.luau` draws the star from UI bars; all 6 star glyph sites (Main, Vehicles, PhaseCWorld) use it; the reward marker tag now reads "Reward".
- `Config.luau`: every vehicle/mission `Icon` is now a name from the Icons sheet (garage, balloon, paw, medicine, wrench, radar, stop, package, burglar, route, escort, k9, siren, torch, net); no emoji left.
- `Hud.client.luau`: hotbar shrinks/shifts so it never overlaps the CTA cluster (verified 797x621: hotbar 239-489, CTA from 499).
- Garage now shows a distinct drawn icon per vehicle: new `src/shared/IconsPlus.luau` (96px sheet: bike, scooter, patrol_car, boat, helicopter; zstd like Icons.luau), `Icons.make` falls back to it, `Config.Vehicles[].Icon` uses those names, Garage cards pass `vehicle.Icon`. Verified in playtest.
- Not done: HUD coverage (measured 20.8% only at the small 797x621 window; area is fixed-pixel so wider windows are lower), dispatch auto-open (intentional cards-first loop, left as is), mission icons beyond the existing sheet (extend IconsPlus the same way), portrait/tablet checks.

## 1. Read first (breaking / blocking)
1. **Enzi does not exist in the game.** `grep -ri enzi src/` returns nothing. Add Enzi (male) next to Mia, always present. Art: `Character/Enzi/` (full, happy, portrait). Suggested content, pending owner OK: a mission "Enzi's Lost Key" at the Park (card art `UI/Dispatch/mission-enzi-s-lost-key-v1.png`) and an Enzi line in onboarding step 1.
2. **Emoji/glyph icons still in code.** Replace with drawn icons from `UI/Icons/` (mapping below):
   - `src/shared/Config.luau` vehicle icons lines 171-173 (bike, scooter, patrol car) -> `icon-bike`, `icon-scooter`, `icon-patrol-car`.
   - `src/shared/Config.luau` mission icons lines 249-314 -> `UI/Dispatch/mission-*-v1.png` (card art) or `icon-balloon`, `icon-paw`, `icon-medicine`/`item-medicine`, `icon-wrench`, `icon-stop`, `icon-package`, `icon-coin`.
   - `Hud.client.luau:2135` uses `reward.Icon` (will pick the new values up).
   - Star glyph text in `src/server/PhaseCWorld.luau:125`, `src/server/Vehicles.luau:248`, `src/server/Main.server.luau:349, 481, 672, 717, 2661` -> `icon-star-badge` ImageLabel or rank badge.
3. **Mockups first.** All 8 boards are in `UI/Mockups/` (copies in each UI subfolder). Per the brief they need owner approval before any Studio/HUD implementation. Coverage is printed live in each frame (landscape HUD 4.3% idle, 5.5% with CTA; gate 16%).
4. **Old audit still open** (`release/FULL_AUDIT.md`): persistence guard, receipt safety, mission ownership, audio silence, NPC life, naked world edge. Not re-verified by me (see section 5).
5. UIGradient: none found on TextButton/TextLabel in `src`. Compass: not re-added in my boards.

## 1b. Live HUD measurements (playtest, 797x621 landscape)
- HUD coverage **20.8%** vs the 16% gate (before any panel is open). Biggest blocks: ActionColumn (Shop/Gifts/Garage/Daily/Radio/Ranks, 126x222), ActionCluster, Hotbar, Offers (Starter pack, 2x Coins).
- **Overlap:** Hotbar slot 4 (Cuffs) sits under the Wail button of ActionCluster (about 24px).
- Dispatch panel opens by itself at start and dims the world; consider opening it only on tap.
- Offers/2x-coins chips on the right edge crowd the top right; candidates to fold into Shop.
- Captures in `Reference/Current State/`. Portrait/desktop not measured.

## 2. What was made
| Folder | Contents |
|---|---|
| Character | 8 ranks, Enzi, Mia, Timmy, Grandma Rose, Sam, Benny, Auntie May, Officer Pip, Biscuit (K9), School Kids, Pedestrians. Full 1024 + happy 1024 + portrait 512 each. |
| Building | 12 buildings (front + three-quarter, 1024) + `part-spec.md` each; HQ Interior cutaway. |
| Vehicle | Bike, Scooter, Patrol Car, SUV, Boat, Helicopter: side + three-quarter. |
| UI/Icons | 75 icons (26 from game v12 `from-game-v12`, ~49 new), 512 + SVG on a 48 grid. |
| UI/Panels, Hotbar | 9-slice buttons (5 colours x idle/hover/press/disabled), tiles, modal panel, header, pill, bars, slots. Insets are in each manifest `notes`. |
| UI/Ranks | 8 rank badges + rank ladder (XP 0/100/300/700/1300/2200/3500/5500). |
| UI/Dispatch, Garage, Daily, Onboarding | 18 mission cards, 12 garage cards (owned/locked), 21 daily tiles, 5 onboarding cards. |
| UI/Mockups | hud, dispatch, shop, garage, daily, radio, ranks, onboarding (HTML, 1280x720 + 390x844). |
| Items | 11 items. Environment: trees, lamps, props, roads, weather. |
| Textures | 6 seamless 512 tiles + README (tint, studs per tile). |
| Audio | `AUDIO_SPEC.md` only (shopping list + licence template). |
| Reference | key art, character lineup, building lineup, colour script. `Current State/` has a capture index (no captures, see 5). |

## 3. Implementation notes
- Mission map (MISSIONS order in `tools/gen/ui.py`): 18 mission cards incl. Enzi's Lost Key. Existing monetisation (5 gamepasses, 7 products) is NOT redrawn; shop board shows cosmetics only. Never create/spend Robux.
- White text only on navy / red-dark / green-dark / ink. Buttons on gold/sky/green use ink text.
- Footer on any listing: `© Copyright 2026 by Enzi Studio` (key art has it).
- Item art is single-colour-set, 512 transparent; hotbar slot art is 160px (9-slice 30).

## 4. Known weak spots (v2 candidates)
- Vehicle three-quarter: `-three-quarter-v2` removes the stray grey slab of v1 (v1 is superseded; use v2). They are still just angled side views, not true 3/4; the cars' nose face looked detached so it was dropped.
- Building three-quarter v2 was tried (tinted side face) and discarded: no real gain. v1 stays.
- Building three-quarter side faces are a generic skewed panel.
- Fonts: only DejaVu was available, so sign/label text baked into PNGs is DejaVu Sans Bold, not Fredoka. Use real TextLabels in-game; swap baked signs in v2.
- Icons balloon and boat have ~70-80px margins (smaller than others) after the margin fix; eligible for -v2.
- The 26 v12 icons were copied unchanged (one of them has a 16px margin; kept as shipped).
- Enzi's chest patch circle is a minor oddity.

## 5. Not done / not verified
- **Studio audit (place 107701528137709, opened by the owner 2026-12-14), read-only, no changes made:** script sizes match the game repo byte for byte (Hud 147792, Main 199469, Config 20738, Icons 174216, Vehicles 26132, PhaseCWorld 15067), so repo and Studio are in sync. Confirmed in Studio: 26 `Icon =` entries in `Config`, of which the vehicle and mission ones are emoji (some render blank in the console, e.g. Boat, Heli); star glyph in `Main`, `PhaseCWorld`, `Vehicles`; zero UIGradient on text objects; zero emoji in live TextLabels at edit time; "enzi" appears in no script. Workspace is nearly empty at edit time (world is built at runtime), so no visual or NPC audit was possible without a playtest, which I did not run.
- Portrait and tablet HUD were not measured (device simulator not reachable from playtest client).
- Code audit was read-only on the repo (static greps). No gameplay/QA on phone, tablet or desktop.
- HUD mockups are static HTML approximations, not the game. Contrast was chosen by token rules, not measured per pixel.
- 24px margin was checked by script on icons/items; 32px readability by visual contact sheet only.
- Audio: no sound files exist; spec only.

## 1c. HUD device measurements (2026-12-14, Studio simulator, in-game Client)
| Device | Viewport | Coverage | Overlaps |
|---|---|---|---|
| iPhone 17 Pro portrait | 401x778 | 27.4% | none (screenshot checked) |
| Galaxy A06 landscape (before) | 705x338 | 34.2% | DoubleCoinChip/ActionCluster, NextUnlockChip/ActionColumn, Offers/ActionCluster |
| Galaxy A06 landscape (after, game commit 97106f7) | 705x338 | 28.1% | none |
| iPad Pro M5 13in landscape | 1375x1032 | 7.3% | none |
Fix: short landscape (h<420) uses 3x2 tiles, one offer, hides 2x-coins and next-unlock chips.
Still open: coverage is above the 16% gate on phones (portrait 27%, A06 28%); mockup-style slimming is not done. Mission-specific icons are not done.

**Update 2026-12-14 (later):** iPhone 17 Pro landscape (750x381) coverage 23.8%. 16% gate is met on tablet/desktop only; phones cannot meet it without removing core controls (profile, hotbar, CTA, 6 menu tiles = ~20%). Mission icons: HarborPatrol=harbor, CoopBenny=team, AirportSuitcase=airport (IconsPlus sheet 2, 288x96, checksum 398705). All 16 missions now have distinct icons.
