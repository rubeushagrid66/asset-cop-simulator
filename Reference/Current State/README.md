# Current State — Cop Simulator

Existing QA captures live in game repo cop-simulator/build/ (231 images). Review first:
- HUD v12: hud-v12-final-landscape-active.png, hud-v12-portrait-active.png, hud-v12-landscape-dispatch.png, hud-v12-portrait-dispatch.png
- HUD v14: hud-v14-landscape.png, hud-v14-portrait-shop.png
- City: phasea-city-landscape.jpg, phasec-harbor-landscape.jpg, phasec-hq-interior-landscape.jpg
- Characters: round2a-character-plaza.jpg, phasec-ranks-landscape.jpg
- Round3: round3a-night-rain-wide2-portrait.jpg, round3b-airport-portrait.jpg, round3b-bank-interior-portrait.jpg, round3c-season-portrait.jpg
- Team chat: teamchat-dock.jpg

Owner complaints: HUD blocking, clipped text/strokes, low contrast, glyph icons, dead buttons, overlaps, monotonous visuals.
Binaries not copied (text connector); Claude with Studio MCP can capture live, or owner uploads PNGs.

## Capture index (Claude audit, 2026-12-14)
Claude could not capture live Studio frames: the only connected Studio instance had a different place (Santa Gift Rush) open with an unpublished version, so Cop's place was not opened. Muse or the owner should upload fresh PNGs to this folder using this naming: `current-<screen>-<landscape|portrait>-<yyyymmdd>.png`.
Shots still needed: HUD idle, HUD active mission, dispatch, shop, garage, daily, quick words, ranks, plaza day, harbor, airport, bank interior, night rain.

## Captures taken 2026-12-14 (Studio playtest, place 107701528137709, viewport 797x621 landscape)
- `current-dispatch-797x621-20261214.jpg`: dispatch panel open (opens automatically at start).
- `current-hud-idle-797x621-20261214.jpg`: idle HUD (panel blur turned off by hand for the shot).

Measured at that size: HUD coverage 20.8% (gate 16%); Hotbar (x 273-523) overlaps ActionCluster (Wail + Patrol now, x 499-789) by about 24px, so slot 4 "Cuffs" is partly covered by the Wail button. No emoji in live text, no gradient on text, no compass. Portrait and tablet captures were NOT taken: the device simulator API was not reachable from the playtest client.
