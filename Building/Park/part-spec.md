# Park: part spec (v1)

Gazebo with golden weathervane; bench in front.

Footprint 40 x 30 studs, height about 30 studs. Scale: 1 stud = 1 part unit. Outlines in game: SelectionBox-free; use 0.2 stud darker trim parts, not UIStroke.

| Part | Size (studs) | Colour hex | Notes |
|---|---|---|---|
| Main walls | 40 x 21 x 30 | #F4F6F9 | Part, Plastic |
| Roof / trim | 42 x 3 x 32 | #B91C1C | Part, SmoothPlastic |
| Door | 6 x 10 x 1 | #F59E0B | Part |
| Windows (x4-8) | 5 x 6 x 0.5 | #BFE3FF | Part, Glass look (no transparency below 0.2) |
| Window sills | 6 x 1 x 1 | #E2E8F0 | Part |
| Sign board | 10 x 4 x 1 | #1E3A8A | Part + SurfaceGui text, white |

Rules: no flat unbroken facades (min 3 trim parts), door always faces the street, roof overhang 1 stud, signs use drawn icon + word.

Source art: `park-front-v1.svg`, `park-three-quarter-v1.svg`.
