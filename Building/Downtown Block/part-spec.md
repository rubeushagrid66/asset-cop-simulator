# Downtown Block: part spec (v1)

Three joined shopfronts of different heights.

Footprint 60 x 36 studs, height about 70 studs. Scale: 1 stud = 1 part unit. Outlines in game: SelectionBox-free; use 0.2 stud darker trim parts, not UIStroke.

| Part | Size (studs) | Colour hex | Notes |
|---|---|---|---|
| Main walls | 60 x 49 x 36 | #CBD5E1 | Part, Plastic |
| Roof / trim | 62 x 3 x 38 | #1E3A8A | Part, SmoothPlastic |
| Door | 6 x 10 x 1 | #F59E0B | Part |
| Windows (x4-8) | 5 x 6 x 0.5 | #BFE3FF | Part, Glass look (no transparency below 0.2) |
| Window sills | 6 x 1 x 1 | #E2E8F0 | Part |
| Sign board | 15 x 4 x 1 | #1E3A8A | Part + SurfaceGui text, white |

Rules: no flat unbroken facades (min 3 trim parts), door always faces the street, roof overhang 1 stud, signs use drawn icon + word.

Source art: `downtown-block-front-v1.svg`, `downtown-block-three-quarter-v1.svg`.
