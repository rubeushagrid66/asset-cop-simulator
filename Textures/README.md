# Textures

Status: Ready (v1)

Six seamless 512x512 tiles, one palette colour plus shades each, subtle on purpose. All drawn so every element wraps at the edges (checked by tiling 3x3).

| File | Use | Tint in engine | Studs per tile |
|---|---|---|---|
| texture-asphalt-v1 | roads | #475569 | 16 |
| texture-sidewalk-v1 | pavement | #E2E8F0 | 12 |
| texture-grass-v1 | parks, lawns | #34D399 | 16 |
| texture-brick-v1 | house/bank walls | #B4533C | 8 |
| texture-wood-v1 | decks, benches, interior floors | #B7834B | 8 |
| texture-roof-v1 | gable roofs | #9B3B2E | 8 |

## Tiling advice
- Upload as `Image`, apply via `SurfaceAppearance.ColorMap` or `Texture` (`StudsPerTileU/V` from the table). Set `Texture.Transparency` 0.
- Keep `Color3` on the Part as the tint; the texture is greyscale-friendly detail on top.
- Avoid putting two textures with the same scale side by side on one facade; offset one by half a tile.
- Large grass fields: use 2 tiles worth of studs per repeat (32) to hide the pattern. Lower `Texture.Transparency` (0.15) for distant ground.
- Do not tile on moving vehicles; use plain Color3 there.
- On mobile keep a maximum of 6 distinct textures per scene (this set).

Editable SVG sources sit next to each PNG; generator in `tools/gen/textures.py`.
