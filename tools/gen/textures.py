from lib import *
import random, math
def tile(draw, name, base, notes):
    """Seamless 512 tile: every element drawn at 9 wrapped offsets."""
    body = [f'<rect width="512" height="512" fill="{base}"/>']
    for dx in (-512, 0, 512):
        for dy in (-512, 0, 512):
            body.append(f'<g transform="translate({dx} {dy})">{draw()}</g>')
    sp = write(ROOT / "Textures" / f"texture-{name}-v1.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><defs><clipPath id="c"><rect width="512" height="512"/></clipPath></defs><g clip-path="url(#c)">{"".join(body)}</g></svg>')
    render(sp, 512)
    for ext in ("svg", "png"):
        MANIFEST.append(dict(id=f"texture-{name}-v1", file=f"Textures/texture-{name}-v1.{ext}", category="texture", view="seamless", tags=["texture", name, "seamless"], format=ext, width=512, height=512, status="Ready", notes=notes))

def shade(c, f):
    c = c.lstrip("#"); r, g, b = (int(c[i:i+2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

def asphalt():
    random.seed(1); o = []
    for _ in range(260):
        x, y, r = random.randrange(512), random.randrange(512), random.choice([2, 3, 4])
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{random.choice([shade("#475569",1.12), shade("#475569",0.88)])}"/>')
    return "".join(o)
def sidewalk():
    o = []
    for i in range(4):
        for j in range(4):
            o.append(f'<rect x="{i*128+4}" y="{j*128+4}" width="120" height="120" rx="10" fill="{P["paper"] if (i+j)%2 else shade(P["paper"],0.96)}"/>')
    return "".join(o)
def grass():
    random.seed(2); o = []
    for _ in range(170):
        x, y = random.randrange(512), random.randrange(512); h = random.randint(14, 26)
        o.append(f'<path d="M{x} {y} q4 -{h/2} 10 -{h}" stroke="{random.choice([shade(P["green"],0.82), shade(P["green"],1.1)])}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return "".join(o)
def brick():
    o = []; c = "#B4533C"
    for r in range(8):
        off = 0 if r % 2 == 0 else 32
        for i in range(-1, 9):
            o.append(f'<rect x="{i*64+off+3}" y="{r*64+3}" width="58" height="58" rx="6" fill="{shade(c, 0.95 + ((i*7+r*3)%5)*0.03)}"/>')
    return "".join(o)
def wood():
    o = []; c = "#B7834B"
    for i in range(8):
        o.append(f'<rect x="0" y="{i*64+2}" width="512" height="60" rx="8" fill="{shade(c, 0.94 + (i%3)*0.05)}"/>')
        o.append(f'<path d="M0 {i*64+22} q128 -10 256 0 t256 0 M0 {i*64+42} q128 8 256 0 t256 0" stroke="{shade(c,0.78)}" stroke-width="3" fill="none" opacity="0.6"/>')
    return "".join(o)
def roof():
    o = []; c = "#9B3B2E"
    for r in range(8):
        off = 0 if r % 2 == 0 else 32
        for i in range(-1, 9):
            o.append(f'<path d="M{i*64+off} {r*64} h64 v36 q-32 28 -64 0 z" fill="{shade(c, 0.92 + ((i+r)%3)*0.06)}" stroke="{shade(c,0.7)}" stroke-width="3"/>')
    return "".join(o)

def build():
    for nm, fn, base, note in (("asphalt", asphalt, "#475569", "Tint #475569. Subtle speckle; no lane lines (add as decals)."),
                               ("sidewalk", sidewalk, P["paper"], "Tint #E2E8F0. 4x4 slabs."), ("grass", grass, "#34D399", "Base green-soft; tufts only, no flowers."),
                               ("brick", brick, "#D97757", "Tint #B4533C. Offset courses."), ("wood", wood, "#B7834B", "Plank rows, run along X."), ("roof", roof, "#C2410C", "Tint #9B3B2E. Scalloped shingles.")):
        tile(fn, nm, base, note)
    write(ROOT / "Textures" / "README.md", """# Textures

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
""")

if __name__ == "__main__":
    build(); save_manifest()
