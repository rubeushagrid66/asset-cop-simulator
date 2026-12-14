"""Shared palette + SVG helpers for the Cop Simulator asset generator.
Palette is exactly CLAUDE_BRIEF.md. All art: thick ink outline, hard offset shadow, no blur."""
import subprocess, os, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = dict(chalk="#F4F6F9", paper="#E2E8F0", navy="#1E3A8A", sky="#3B82F6", gold="#F59E0B", red="#EF4444",
         green="#10B981", ink="#141E30", goldS="#FCD34D", greenS="#34D399", redD="#B91C1C", greenD="#047857",
         cream="#FEF3C7", white="#FFFFFF")
MANIFEST = []

def svg(w, h, body, vb=None, bg=None):
    vb = vb or f"0 0 {w} {h}"
    b = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="{vb}" width="{w}" height="{h}">'
            f'<style>.k{{stroke:{P["ink"]};stroke-width:6;stroke-linejoin:round;stroke-linecap:round}}'
            f'.n{{stroke:none}}.t{{stroke-width:4}}.f{{fill:none}}</style>{b}{body}</svg>')

def write(path, text):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text); return path

def render(svgpath, w, h=None):
    png = Path(str(svgpath)[:-4] + ".png")
    cmd = ["rsvg-convert", "-w", str(w)] + (["-h", str(h)] if h else []) + [str(svgpath), "-o", str(png)]
    subprocess.run(cmd, check=True)
    return png

def asset(folder, name, w, h, body, category, view, tags, vb=None, bg=None, size=None, notes=""):
    """Write <folder>/<name>.svg + .png, register in manifest. Returns relative svg path."""
    d = ROOT / folder
    sp = write(d / f"{name}.svg", svg(w, h, body, vb, bg))
    render(sp, size or w, None)
    for ext in ("svg", "png"):
        MANIFEST.append(dict(id=f"{name}", file=f"{folder}/{name}.{ext}", category=category, view=view,
                             tags=tags, format=ext, width=size or w, height=int((size or w) * h / w), status="Ready", notes=notes))
    return sp

import re as _re
def _x(extra):
    return _re.sub(r'stroke-width="([\d.]+)"', r'style="stroke-width:\1"', extra)
def _fx(fill, extra):
    m = _re.search(r'(?<![-\w])fill="([^"]*)"', extra)
    if m:
        fill = m.group(1); extra = extra.replace(m.group(0), "")
    return fill, extra
def _c(k):
    return 'class="k"' if k else ""

def rect(x, y, w, h, fill, r=0, k=True, extra=""):
    fill, extra = _fx(fill, extra)
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {_c(k)} {_x(extra)}/>'

def path(d, fill, k=True, extra=""):
    fill, extra = _fx(fill, extra)
    return f'<path d="{d}" fill="{fill}" {_c(k)} {_x(extra)}/>'

def circ(cx, cy, r, fill, k=True, extra=""):
    fill, extra = _fx(fill, extra)
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" {_c(k)} {_x(extra)}/>'

def ell(cx, cy, rx, ry, fill, k=True, extra=""):
    fill, extra = _fx(fill, extra)
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" {_c(k)} {_x(extra)}/>'

def line(d, stroke=None, w=6, extra=""):
    return f'<path d="{d}" fill="none" stroke="{stroke or P["ink"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def shadow(shape_svg, dx=10, dy=14):
    """hard offset shadow: same shape in ink, shifted."""
    return f'<g transform="translate({dx},{dy})" opacity="1">{shape_svg.replace(P["ink"], P["ink"])}</g>'

def ground_shadow(cx, cy, rx, ry=None):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry or rx*0.16}" fill="{P["ink"]}" opacity="0.22" class="n"/>'

def save_manifest():
    MANIFEST_PATH = ROOT / "tools" / "gen" / "_manifest_parts.json"
    old = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}
    for m in MANIFEST: old[m["file"]] = m
    MANIFEST_PATH.write_text(json.dumps(old, indent=1))
