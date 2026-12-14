from lib import *
import re
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def win(x, y, w, h, lit=False, sill=True):
    return (rect(x, y, w, h, P["goldS"] if lit else "#BFE3FF", 8, extra='stroke-width="5"') +
            line(f"M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}", P["ink"], 4) +
            (rect(x - 6, y + h, w + 12, 12, P["paper"], 4, extra='stroke-width="4"') if sill else ""))

def door(x, y, w, h, c=P["red"], knob=True):
    return (rect(x, y, w, h, c, 10, extra='stroke-width="5"') + (circ(x + w * 0.8, y + h * 0.55, 6, P["goldS"], extra='stroke-width="3"') if knob else "") +
            rect(x + w * 0.18, y + h * 0.12, w * 0.64, h * 0.28, "#BFE3FF", 6, extra='stroke-width="4"'))

def awning(x, y, w, h, c1, c2, n=6):
    s = w / n; out = [path(f"M{x} {y+h} L{x+w*0.04} {y} H{x+w*0.96} L{x+w} {y+h} Z", c1)]
    for i in range(0, n, 2):
        out.append(path(f"M{x+i*s} {y+h} L{x+i*s+w*0.04*(1-i/n)} {y} H{x+(i+1)*s+w*0.04*(1-(i+1)/n)} L{x+(i+1)*s} {y+h} Z", c2, k=False))
    out.append(path(f"M{x} {y+h} L{x+w*0.04} {y} H{x+w*0.96} L{x+w} {y+h}", "none"))
    for i in range(n):
        out.append(path(f"M{x+i*s} {y+h} q{s/2} 22 {s} 0", c1 if i % 2 == 0 else c2))
    return "".join(out)

def sign(x, y, w, h, text, bg=P["navy"], fg=P["white"], size=None):
    size = size or int(h * 0.62)
    return rect(x, y, w, h, bg, 12) + f'<text x="{x+w/2}" y="{y+h/2+size*0.35}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="700" font-size="{size}" fill="{fg}" stroke="none" letter-spacing="3">{text}</text>'

def star(cx, cy, r, c=P["gold"]):
    pts = []
    import math
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{c}" class="k"/>'

def donut(cx, cy, r, ic="#F9A8D4"):
    return circ(cx, cy, r, "#D9A15B") + circ(cx, cy, r * 0.86, ic, k=False) + circ(cx, cy, r * 0.33, P["chalk"]) + "".join(
        line(f"M{cx+dx} {cy+dy} l{ex} {ey}", c, 6) for dx, dy, ex, ey, c in [(-r*0.5, -r*0.4, 12, 6, P["white"]), (r*0.4, -r*0.5, 10, -8, P["sky"]), (r*0.5, r*0.3, 12, 6, P["goldS"]), (-r*0.4, r*0.55, -10, 8, P["green"])])

# ---- facades: return (svg, W, H, parts) in local coords (0,0 top-left) -------------------------------------------
def f_hq():
    W, H = 640, 560; b = []
    b.append(rect(0, 220, W, 340, P["chalk"], 14)); b.append(rect(0, 460, W, 100, P["navy"], 10))
    b.append(rect(-14, 196, W + 28, 40, P["navy"], 12))
    # star tower
    b.append(rect(240, 20, 160, 240, P["navy"], 14)); b.append(rect(224, 4, 192, 40, P["sky"], 12)); b.append(star(320, 120, 62))
    b.append(rect(290, 190, 60, 60, P["goldS"], 6))
    # flag
    b.append(line("M320 4 V-40", P["ink"], 8)); b.append(path("M320 -40 h56 l-12 16 12 16 h-56z", P["red"]))
    b.append(door(250, 340, 140, 190, P["gold"]))
    b.append(sign(180, 262, 280, 56, "POLICE"))
    for x in (40, 130, 470, 560): b.append(win(x, 290, 56, 70, lit=True))
    # garage
    b.append(rect(40, 400, 150, 130, P["paper"], 8)); b.append("".join(line(f"M44 {y} H186", P["ink"], 4) for y in (430, 460, 490)))
    b.append(rect(450, 400, 150, 130, P["paper"], 8)); b.append("".join(line(f"M454 {y} H596", P["ink"], 4) for y in (430, 460, 490)))
    return "".join(b), W, H

def f_bank():
    W, H = 640, 520; b = []
    b.append(path("M-20 130 L320 -10 L660 130 Z", P["paper"])); b.append(rect(-20, 120, 680, 40, P["chalk"], 8))
    b.append(circ(320, 76, 38, P["gold"])); b.append(line("M320 54 V98 M304 66 q16 -14 32 0 M304 88 q16 14 32 0", P["ink"], 6))
    b.append(rect(0, 160, W, 330, P["chalk"], 10)); b.append(rect(-20, 480, 680, 40, P["paper"], 8))
    for x in (30, 160, 410, 540): b.append(rect(x, 170, 70, 310, P["white"], 12))
    b.append(rect(240, 250, 160, 230, P["navy"], 10)); b.append(rect(262, 272, 116, 208, P["gold"], 10)); b.append(circ(320, 376, 34, P["goldS"])); b.append(line("M320 346 v60 M290 376 h60", P["ink"], 6))
    b.append(sign(220, 176, 200, 56, "BANK", P["green"] if False else P["navy"]))
    return "".join(b), W, H

def f_donut():
    W, H = 560, 520; b = []
    b.append(rect(0, 150, W, 370, "#FBCFE8", 16)); b.append(rect(-14, 130, W + 28, 36, "#F9A8D4", 12))
    b.append(donut(280, 60, 80)); b.append(awning(20, 220, 520, 80, P["red"], P["white"], 8))
    b.append(win(40, 320, 160, 120, lit=True)); b.append(win(360, 320, 160, 120, lit=True)); b.append(door(230, 330, 100, 190, P["sky"]))
    b.append(sign(150, 160, 260, 50, "DONUTS", "#7C2D12", P["white"]))
    return "".join(b), W, H

def f_clinic():
    W, H = 560, 520; b = []
    b.append(rect(0, 120, W, 400, P["chalk"], 14)); b.append(rect(-14, 100, W + 28, 36, P["green"], 12))
    b.append(rect(220, 10, 120, 120, P["white"], 16)); b.append(path("M262 28 h36 v34 h34 v36 h-34 v34 h-36 v-34 h-34 v-36 h34z", P["red"]))
    b.append(awning(180, 250, 200, 56, P["green"], P["white"], 4)); b.append(door(220, 320, 120, 200, P["sky"]))
    for x in (30, 400): b.append(win(x, 200, 120, 100, lit=True)); b.append(win(x, 340, 120, 100))
    b.append(sign(180, 150, 200, 44, "CLINIC", P["greenD"]))
    return "".join(b), W, H

def f_toy():
    W, H = 600, 520; b = []
    cols = [P["red"], P["sky"], P["gold"], P["green"]]
    b.append(rect(0, 130, W, 390, P["chalk"], 14))
    for i, c in enumerate(cols): b.append(rect(i * 150, 40 + (i % 2) * 20, 150, 110 - (i % 2) * 20, c, 12))
    b.append(sign(100, 60, 400, 70, "TOYS", "#7C3AED"))
    b.append(awning(40, 210, 520, 70, P["red"], P["white"], 8))
    b.append(win(40, 310, 190, 130, lit=True)); b.append(win(370, 310, 190, 130, lit=True)); b.append(door(250, 310, 100, 210, P["gold"]))
    b.append(circ(110, 380, 22, P["red"])); b.append(rect(430, 360, 40, 40, P["sky"], 6))
    return "".join(b), W, H

def f_house(v):
    W, H = 560, 520; b = []
    wall = "#FDE68A" if v == 1 else "#BAE6FD"; roof = P["redD"] if v == 1 else "#475569"
    b.append(rect(0, 220, W, 300, wall, 12))
    b.append(path("M-30 230 L280 20 L590 230 Z", roof)); b.append(rect(400, 40, 56, 100, "#9A3412", 6))
    b.append(circ(280, 140, 34, "#BFE3FF")); b.append(line("M280 106 v68 M246 140 h68", P["ink"], 4))
    b.append(door(230, 340, 100, 180, P["green"] if v == 1 else P["gold"]))
    b.append(win(50, 290, 120, 110, lit=True)); b.append(win(390, 290, 120, 110))
    if v == 2: b.append(rect(-10, 380, 90, 140, P["chalk"], 8) if False else "")
    b.append(rect(-10, 500, W + 20, 28, P["greenS"], 10))
    return "".join(b), W, H

def f_school():
    W, H = 760, 520; b = []
    b.append(rect(0, 170, W, 350, "#FCA5A5" if False else "#F4B58A", 12)); b.append(rect(-14, 150, W + 28, 32, P["navy"], 10))
    b.append(rect(300, 20, 160, 180, "#F4B58A", 12)); b.append(path("M284 28 L380 -50 L476 28 Z", P["navy"]))
    b.append(circ(380, 100, 48, P["white"])); b.append(line("M380 100 V68 M380 100 L402 112", P["ink"], 8))
    b.append(door(320, 340, 120, 180, P["gold"]))
    b.append(sign(280, 200, 200, 48, "SCHOOL", P["navy"]))
    for x in (40, 150, 500, 610): b.append(win(x, 280, 90, 110, lit=True)); 
    b.append(line("M700 150 V40", P["ink"], 8)); b.append(path("M700 40 h50 v30 h-50z", P["sky"]))
    return "".join(b), W, H

def f_harbor():
    W, H = 760, 520; b = []
    b.append(rect(0, 220, W, 300, "#94A3B8", 8)); b.append(path("M-20 220 L380 120 L780 220 Z", P["navy"]))
    b.append(rect(60, 330, 150, 190, P["paper"], 8)); b.append("".join(line(f"M64 {y} H206", P["ink"], 4) for y in (360, 390, 420, 450, 480)))
    b.append(sign(260, 250, 240, 56, "HARBOR", P["sky"], P["ink"])); b.append(door(320, 340, 120, 180, P["red"]))
    b.append(rect(540, 330, 150, 190, P["gold"], 8)); b.append(rect(560, 350, 110, 60, P["goldS"], 4))
    b.append(line("M700 220 V40 H600 M600 40 V110", P["ink"], 14)); b.append(line("M700 220 V40 H600 M600 40 V110", P["red"], 6)); b.append(rect(584, 110, 32, 30, P["gold"], 4))
    b.append(rect(-20, 500, W + 40, 40, "#1D4ED8", 10)) 
    return "".join(b), W, H

def f_airport():
    W, H = 800, 500; b = []
    b.append(rect(0, 220, W, 280, P["chalk"], 12)); b.append(rect(-14, 200, W + 28, 30, P["sky"], 10))
    b.append(rect(120, 160, 560, 70, "#BFE3FF", 14)); b.append("".join(line(f"M{x} 160 V230", P["ink"], 4) for x in range(200, 680, 80)))
    b.append(rect(610, 20, 110, 220, P["navy"], 12)); b.append(rect(590, 4, 150, 70, "#BFE3FF", 12)); b.append(line("M665 4 V-36", P["ink"], 8)); b.append(circ(665, -40, 10, P["red"]))
    b.append(door(340, 330, 120, 170, P["sky"])); b.append(sign(300, 260, 200, 50, "AIRPORT", P["navy"], P["white"], 30))
    for x in (30, 170, 560, 670): b.append(win(x, 300, 90, 110, lit=True))
    # plane silhouette
    b.append(path("M60 90 q60 -50 140 -20 l80 10 -80 14 -20 40 -20 -40 q-60 -2 -100 -4 z", P["white"]))
    return "".join(b), W, H

def f_park():
    W, H = 640, 520; b = []
    b.append(ell(320, 480, 340, 50, P["greenS"]))
    b.append(path("M60 200 L320 40 L580 200 Z", P["redD"])); b.append(rect(40, 190, 560, 30, P["chalk"], 8))
    for x in (70, 270 - 20, 480): b.append(rect(x + 20 if x == 250 else x, 220, 36, 240, P["white"], 8))
    b.append(rect(40, 440, 560, 40, P["paper"], 8)); b.append(path("M60 340 h520", "none")); b.append(rect(120, 380, 400, 22, "#B45309", 8))
    b.append(circ(320, 120, 22, P["gold"])); b.append(line("M320 4 V-30", P["ink"], 6)); b.append(path("M320 -30 h40 l-8 12 8 12 h-40z", P["green"]))
    return "".join(b), W, H

def f_downtown():
    W, H = 760, 560; b = []
    for i, (x, w, h, c) in enumerate([(0, 230, 360, "#CBD5E1"), (240, 250, 520, "#FDE68A"), (500, 260, 420, "#C7D2FE")]):
        top = H - h if h < 560 else 0; b.append(rect(x, H - h, w, h, c, 12)); b.append(rect(x - 6, H - h - 18, w + 12, 26, P["navy"], 10))
        for r in range(int((h - 120) // 110)):
            for cc in range(int(w // 90)):
                b.append(win(x + 18 + cc * 86, H - h + 40 + r * 110, 56, 64, lit=(r + cc + i) % 3 == 0, sill=False))
        b.append(door(x + w / 2 - 36, H - 110, 72, 110, [P["red"], P["green"], P["gold"]][i]))
    b.append(circ(365, 36, 26, P["white"]))
    return "".join(b), W, H

SPECS = {
 "Police HQ": (f_hq, dict(wall=P["chalk"], accent=P["navy"], studs=(64, 56, 40), note="Tall navy star tower is the home compass (34 studs high in game).")),
 "Bank": (f_bank, dict(wall=P["chalk"], accent=P["navy"], studs=(52, 44, 36), note="Pediment, 4 columns, gold vault door.")),
 "Donut Shop": (f_donut, dict(wall="#FBCFE8", accent=P["red"], studs=(36, 30, 28), note="Giant donut on the roof, striped awning. Enterable.")),
 "Clinic": (f_clinic, dict(wall=P["chalk"], accent=P["green"], studs=(36, 32, 28), note="Green roof band, red cross sign.")),
 "Toy Shop": (f_toy, dict(wall=P["chalk"], accent=P["gold"], studs=(40, 34, 28), note="Four coloured blocks form the facade top.")),
 "Suburb House Variant 1": (lambda: f_house(1), dict(wall="#FDE68A", accent=P["redD"], studs=(30, 28, 24), note="Yellow house, red gable roof.")),
 "Suburb House Variant 2": (lambda: f_house(2), dict(wall="#BAE6FD", accent="#475569", studs=(30, 28, 24), note="Blue house, grey gable roof.")),
 "School": (f_school, dict(wall="#F4B58A", accent=P["navy"], studs=(60, 36, 34), note="Clock tower in the centre, flag pole right.")),
 "Harbor": (f_harbor, dict(wall="#94A3B8", accent=P["navy"], studs=(60, 32, 30), note="Warehouse + crane; pairs with the Patrol Boat dock.")),
 "Airport": (f_airport, dict(wall=P["chalk"], accent=P["sky"], studs=(70, 36, 36), note="Glass terminal band + control tower.")),
 "Park": (f_park, dict(wall=P["chalk"], accent=P["redD"], studs=(40, 30, 30), note="Gazebo with golden weathervane; bench in front.")),
 "Downtown Block": (f_downtown, dict(wall="#CBD5E1", accent=P["navy"], studs=(60, 70, 36), note="Three joined shopfronts of different heights.")),
}

def fit_front(fn, size=1024, margin=64):
    inner, W, H = fn()
    s = min((size - 2 * margin) / (W + 60), (size - 2 * margin - 40) / (H + 80))
    ox = (size - W * s) / 2; oy = size - margin - 36 - H * s
    return (ground_shadow(size / 2, size - margin - 18, W * s * 0.55, 20) +
            f'<g transform="translate({ox:.1f} {oy:.1f}) scale({s:.4f})">{inner}</g>')

def fit_three_quarter(fn, size=1024, margin=64):
    inner, W, H = fn()
    sx = 0.78; side = 0.34
    tw = W * sx + W * side * 0.9
    s = min((size - 2 * margin) / (tw + 40), (size - 2 * margin - 60) / (H + 140))
    fw = W * sx * s; sw = W * side * 0.9 * s
    ox = (size - (fw + sw)) / 2; base = size - margin - 36; oy = base - H * s
    # side face: darker, skewed
    wall = P["paper"]
    sidebody = (f'<g transform="translate({ox+fw:.1f} {oy+ (0):.1f}) skewY(-18) scale({side*0.9*s:.4f} {s:.4f})">'
                f'{rect(0, H*0.28, W, H*0.72, "#B8C4D6", 10)}'
                f'{"".join(win(40+i*150, H*0.5, 70, 90) for i in range(max(1, int(W//170))))}'
                f'{path(f"M-10 {H*0.28} H{W+10} V{H*0.2} H-10 Z", P["navy"])}'
                f'</g>')
    front = f'<g transform="translate({ox:.1f} {oy:.1f}) scale({sx*s:.4f} {s:.4f})">{inner}</g>'
    return ground_shadow(size / 2 + 20, base + 14, (fw + sw) * 0.55, 22) + sidebody + front

def interior():
    """HQ Interior cutaway."""
    b = [rect(40, 140, 944, 760, "#CBD5E1", 24), rect(70, 170, 884, 700, P["chalk"], 14)]
    b.append(rect(70, 780, 884, 90, "#8B5E34", 10, extra=""))
    for x in (100, 200, 300): b.append(rect(x, 520, 80, 260, P["sky"], 8)); b.append(line(f"M{x+40} 520 V780", P["ink"], 4)); b.append(circ(x + 56, 650, 6, P["goldS"]))
    b.append(sign(90, 190, 200, 50, "LOCKERS", P["navy"], P["white"], 24))
    b.append(rect(420, 560, 260, 40, "#B45309", 10)); b.append(rect(440, 600, 20, 180, "#B45309", 4)); b.append(rect(640, 600, 20, 180, "#B45309", 4))
    b.append(rect(470, 480, 100, 80, "#BFE3FF", 8)); b.append(circ(620, 520, 22, P["red"]))
    b.append(rect(420, 210, 300, 190, "#F8FAFC", 10)); 
    for i, c in enumerate([P["red"], P["gold"], P["green"]]): b.append(rect(440 + i * 90, 230, 70, 90, c, 8))
    b.append(sign(450, 340, 240, 40, "MISSIONS", P["navy"], P["white"], 22))
    b.append(rect(780, 200, 140, 580, P["navy"], 10)); b.append("".join(rect(790, 230 + i * 70, 120, 18, P["goldS"], 4, extra='stroke-width="3"') for i in range(8)))
    b.append(star(850, 160, 40))
    return "".join(b)

def build():
    for name, (fn, meta) in SPECS.items():
        folder = f"Building/{name}"; sl = slug(name)
        asset(folder, f"{sl}-front-v1", 1024, 1024, fit_front(fn), "building", "front", ["building", sl])
        asset(folder, f"{sl}-three-quarter-v1", 1024, 1024, fit_three_quarter(fn), "building", "three-quarter", ["building", sl])
        inner, W, H = fn()
        w_st, h_st, d_st = meta["studs"]
        parts = [("Main walls", f"{w_st} x {int(h_st*0.7)} x {d_st}", meta["wall"], "Part, Plastic"), ("Roof / trim", f"{w_st+2} x 3 x {d_st+2}", meta["accent"], "Part, SmoothPlastic"),
                 ("Door", "6 x 10 x 1", P["gold"], "Part"), ("Windows (x4-8)", "5 x 6 x 0.5", "#BFE3FF", "Part, Glass look (no transparency below 0.2)"),
                 ("Window sills", "6 x 1 x 1", P["paper"], "Part"), ("Sign board", f"{max(8, w_st//4)} x 4 x 1", P["navy"], "Part + SurfaceGui text, white")]
        spec = [f"# {name}: part spec (v1)", "", meta["note"], "", f"Footprint {w_st} x {d_st} studs, height about {h_st} studs. Scale: 1 stud = 1 part unit. Outlines in game: SelectionBox-free; use 0.2 stud darker trim parts, not UIStroke.", "",
                "| Part | Size (studs) | Colour hex | Notes |", "|---|---|---|---|"]
        spec += [f"| {p} | {s} | {c} | {n} |" for p, s, c, n in parts]
        spec += ["", "Rules: no flat unbroken facades (min 3 trim parts), door always faces the street, roof overhang 1 stud, signs use drawn icon + word.", "", "Source art: `" + sl + "-front-v1.svg`, `" + sl + "-three-quarter-v1.svg`."]
        write(ROOT / folder / "part-spec.md", "\n".join(spec) + "\n")
    # interior
    folder = "Building/HQ Interior"
    asset(folder, "hq-interior-cutaway-v1", 1024, 1024, interior(), "building", "cutaway", ["building", "hq", "interior"])
    asset(folder, "hq-interior-front-v1", 1024, 1024, interior(), "building", "front", ["building", "hq", "interior"])
    write(ROOT / folder / "part-spec.md", "# HQ Interior: part spec (v1)\n\nCutaway of the enterable HQ. Rooms: locker wall (left, sky lockers), mission desk + radio (centre), mission board with three card slots (red/gold/green), stairwell to star tower (right).\n\n| Part | Size (studs) | Colour hex | Notes |\n|---|---|---|---|\n| Floor | 56 x 1 x 36 | #8B5E34 | wood plank texture, tint only |\n| Back wall | 56 x 20 x 1 | #F4F6F9 | chalk |\n| Lockers x3 | 5 x 14 x 3 | #3B82F6 | gold knob |\n| Mission desk | 16 x 3 x 6 | #B45309 | radio on top |\n| Mission board | 18 x 11 x 1 | #F8FAFC | 3 card slots red #EF4444 / gold #F59E0B / green #10B981 |\n| Stair tower | 9 x 34 x 9 | #1E3A8A | gold step stripes #FCD34D |\n\nKeep the centre 5 studs clear for the player spawn.\n")

if __name__ == "__main__":
    build(); save_manifest()
