from lib import *
from buildings import star, donut
import re, random, math
def sl(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
SH = lambda: ground_shadow(256, 458, 150, 14)

# 512-canvas items (margins >= 40)
def S(inner): return f'<g transform="translate(0 0) scale(0.5)">{inner}</g>'   # draw on 1024 grid, shown at 512
def item_notebook():
    return (ground_shadow(512, 900, 300) + rect(260, 130, 504, 740, P["sky"], 40) + rect(260, 130, 70, 740, P["navy"], 30) + rect(380, 220, 300, 130, P["chalk"], 18) +
            line("M410 270 H650 M410 310 H600", P["ink"], 12) + star(520, 560, 90) + rect(660, 90, 40, 360, P["gold"], 14) + path("M660 450 l20 60 20 -60z", P["ink"]))
def item_radar():
    return (ground_shadow(512, 900, 320) + rect(210, 250, 600, 330, P["navy"], 60) + rect(260, 290, 280, 240, "#0B1F4F", 30) + circ(400, 410, 90, "none", extra='stroke="#34D399" stroke-width="10"') +
            line("M400 410 L470 350", P["greenS"], 12) + circ(440, 380, 10, P["greenS"], k=False) + rect(600, 290, 160, 70, P["red"], 18) + rect(600, 390, 160, 60, P["goldS"], 18) +
            path("M410 580 L330 800 H470 L540 580 Z", "#0F1D4D") + rect(300, 790, 200, 50, P["ink"], 20))
def item_torch():
    return (ground_shadow(512, 920, 260) + path("M370 140 H654 L610 330 H414 Z", P["gold"]) + rect(400, 300, 224, 520, P["navy"], 40) + rect(400, 470, 224, 40, P["goldS"], 0) +
            circ(512, 640, 40, P["red"]) + path("M390 140 L512 40 L634 140 Z", P["goldS"], k=False) + path("M420 130 H604 L585 300 H439 Z", "#FEF9C3", k=False, extra='opacity="0.9"') + line("M512 330 V0", P["goldS"], 0))
def item_cuffs():
    return (ground_shadow(512, 860, 330) + circ(320, 520, 190, "none", k=False, extra='stroke="#141E30" stroke-width="130"') + circ(320, 520, 190, "none", k=False, extra=f'stroke="{P["paper"]}" stroke-width="100"') +
            circ(704, 520, 190, "none", k=False, extra='stroke="#141E30" stroke-width="130"') + circ(704, 520, 190, "none", k=False, extra=f'stroke="{P["paper"]}" stroke-width="100"') +
            rect(440, 480, 144, 60, P["paper"], 20) + circ(512, 510, 16, P["ink"], k=False) + rect(230, 380, 70, 50, P["gold"], 14) + rect(724, 380, 70, 50, P["gold"], 14))
def item_net():
    return (ground_shadow(512, 900, 340) + rect(160, 520, 520, 190, P["navy"], 60) + rect(600, 440, 240, 90, P["gold"], 30) + rect(260, 700, 120, 190, P["ink"], 30) +
            path("M640 440 L850 160 L970 250 L840 470 Z", "none", extra='fill-opacity="0"') + line("M780 450 L930 220 M840 480 L980 300 M720 450 L870 150", P["ink"], 14) +
            path("M800 300 L930 120 L1000 190 L860 340 Z", "#E2E8F0", extra='fill-opacity="0.8"') + line("M830 270 L970 160 M860 320 L990 210 M880 240 L900 330", P["ink"], 8) + circ(300, 600, 40, P["red"]))
def item_golden_donut():
    return ground_shadow(512, 880, 330) + circ(512, 490, 330, "#B7791F") + circ(512, 490, 290, P["goldS"], k=False) + circ(512, 490, 120, P["cream"]) + \
        "".join(line(f"M{512+dx} {490+dy} l{ex} {ey}", c, 22) for dx, dy, ex, ey, c in [(-190, -120, 40, 20, P["white"]), (130, -190, 30, -30, P["red"]), (200, 80, 40, 22, P["white"]), (-120, 190, -32, 30, P["sky"]), (60, 230, 38, 16, P["red"])]) + \
        star(830, 160, 70) + star(190, 200, 46)
def item_balloon():
    return (ground_shadow(512, 920, 200, 22) + path("M512 70 C760 70 830 260 760 430 C710 560 600 620 512 650 C424 620 314 560 264 430 C194 260 264 70 512 70 Z", P["red"]) +
            path("M440 120 Q330 160 330 300", "none", k=False, extra='stroke="#FFFFFF" stroke-width="22" fill="none" stroke-linecap="round" opacity="0.6"') + path("M488 650 L540 650 L512 700 Z", P["redD"]) +
            line("M512 700 Q470 780 520 840 Q560 890 500 930", P["ink"], 10))
def item_mochi():
    return (ground_shadow(512, 900, 300) + path("M320 560 Q320 360 512 360 Q704 360 704 560 Q704 760 512 780 Q320 760 320 560 Z", "#F8FAFC") +
            path("M300 200 L360 360 L220 360 Z", "#F8FAFC") + path("M724 200 L664 360 L804 360 Z", "#F8FAFC") + ell(512, 400, 240, 190, "#F8FAFC") + path("M290 260 L360 350 L270 340 Z", "#FBCFE8", k=False) + path("M734 260 L664 350 L754 340 Z", "#FBCFE8", k=False) +
            ell(512, 260, 0, 0, "none") + ell(420, 380, 22, 30, P["ink"], k=False) + ell(604, 380, 22, 30, P["ink"], k=False) + path("M492 440 L532 440 L512 466 Z", "#FB7185") + line("M512 466 Q490 500 460 484 M512 466 Q534 500 564 484", P["ink"], 7) +
            path("M300 410 Q300 340 400 330 L420 300 Q360 260 330 340", "#FDBA74", k=False, extra='opacity="0.9"') + line("M340 450 H260 M340 480 L264 510 M684 450 H764 M684 480 L760 510", P["ink"], 6) +
            path("M700 700 Q860 700 840 560", "none", k=False, extra=f'stroke="{P["ink"]}" stroke-width="40" fill="none" stroke-linecap="round"') + path("M700 700 Q860 700 840 560", "none", k=False, extra='stroke="#F8FAFC" stroke-width="26" fill="none" stroke-linecap="round"') + rect(430, 600, 164, 36, P["red"], 14))
def item_medicine():
    return (ground_shadow(512, 900, 310) + path("M340 340 V300 Q340 150 512 150 Q684 150 684 300 V340", "none", k=False, extra=f'stroke="{P["ink"]}" stroke-width="44" stroke-linecap="round"') +
            rect(190, 320, 644, 540, P["white"], 70) + path("M440 420 H584 V518 H682 V662 H584 V760 H440 V662 H342 V518 H440 Z", P["red"]))

def item_package():
    return (ground_shadow(512, 900, 330) + rect(190, 330, 644, 540, P["gold"], 40) + rect(170, 230, 684, 130, P["goldS"], 30) + rect(452, 230, 120, 640, P["white"], 0) +
            rect(590, 560, 190, 160, P["chalk"], 14) + line("M620 610 H750 M620 650 H730 M620 690 H700", P["ink"], 10) + path("M452 230 q-80 -90 -150 -50 q-30 70 60 50z M572 230 q80 -90 150 -50 q30 70 -60 50z", P["red"]))
def item_suitcase():
    return (ground_shadow(512, 900, 340) + path("M400 280 V230 Q400 150 512 150 Q624 150 624 230 V280", "none", k=False, extra=f'stroke="{P["ink"]}" stroke-width="44" fill="none" stroke-linecap="round"') +
            rect(140, 270, 744, 560, P["red"], 80) + rect(140, 270, 744, 560, "none", k=False) + rect(240, 270, 60, 560, P["redD"], 0) + rect(724, 270, 60, 560, P["redD"], 0) +
            rect(450, 480, 124, 100, P["goldS"], 18) + circ(512, 530, 14, P["ink"], k=False) + circ(250, 860, 36, P["ink"]) + circ(774, 860, 36, P["ink"]) + rect(190, 330, 150, 60, P["chalk"], 12))

ITEMS = {"Ticket Notebook": ("ticket-notebook", item_notebook), "Radar": ("radar", item_radar), "Torch": ("torch", item_torch), "Cuffs": ("cuffs", item_cuffs),
         "Net Launcher": ("net-launcher", item_net), "Golden Donut": ("golden-donut", item_golden_donut), "Balloon": ("balloon", item_balloon), "Cat Mochi": ("mochi", item_mochi),
         "Medicine": ("medicine", item_medicine), "Package": ("package", item_package), "Suitcase": ("suitcase", item_suitcase)}

# ---------- environment (1024 canvas, one prop each) ----------
def tree(kind):
    b = [ground_shadow(512, 920, 240)]
    if kind == "round":
        b += [rect(460, 560, 104, 360, "#8B5E34", 30), circ(512, 380, 270, P["green"]), circ(380, 450, 140, P["green"]), circ(650, 440, 150, P["green"]), circ(450, 300, 40, P["greenS"], k=False), circ(600, 330, 30, P["greenS"], k=False)]
    elif kind == "pine":
        b += [rect(470, 760, 84, 160, "#8B5E34", 20)] + [path(f"M512 {y} L{512-w} {y+190} H{512+w} Z", P["greenD"] if i % 2 else P["green"]) for i, (y, w) in enumerate([(120, 160), (260, 210), (420, 270), (590, 320)])]
    else:  # blossom
        b += [rect(470, 580, 90, 340, "#8B5E34", 30), circ(512, 400, 260, "#F9A8D4"), circ(380, 470, 130, "#F9A8D4"), circ(650, 460, 140, "#FBCFE8"), circ(470, 300, 36, P["white"], k=False), circ(610, 360, 26, P["white"], k=False)]
    return "".join(b)
def lamp(kind):
    b = [ground_shadow(512, 920, 150, 16), rect(440, 860, 144, 60, P["navy"], 18), rect(488, 220, 48, 650, P["navy"], 18)]
    if kind == "street": b += [path("M512 220 Q512 130 640 130", "none", k=False, extra=f'stroke="{P["ink"]}" stroke-width="56" fill="none" stroke-linecap="round"'), path("M512 220 Q512 130 640 130", "none", k=False, extra=f'stroke="{P["navy"]}" stroke-width="40" fill="none" stroke-linecap="round"'), rect(600, 130, 150, 60, P["goldS"], 20)]
    else: b += [rect(412, 80, 200, 160, P["goldS"], 40), rect(392, 50, 240, 50, P["navy"], 18), path("M412 240 H612", "none")]
    return "".join(b)
def prop(kind):
    b = [ground_shadow(512, 900, 300, 18)]
    if kind == "hydrant": b += [rect(380, 360, 264, 520, P["red"], 60), rect(340, 440, 344, 90, P["redD"], 30), circ(512, 330, 140, P["red"]), rect(430, 150, 164, 70, P["gold"], 24), circ(340, 570, 60, P["goldS"]), circ(684, 570, 60, P["goldS"])]
    elif kind == "bench": b += [rect(180, 440, 664, 120, "#B45309", 30), rect(180, 600, 664, 100, "#B45309", 30), rect(220, 700, 70, 190, P["ink"], 18), rect(734, 700, 70, 190, P["ink"], 18), rect(210, 520, 70, 260, P["navy"], 18), rect(744, 520, 70, 260, P["navy"], 18)]
    elif kind == "cone": b += [path("M512 120 L700 800 H324 Z", "#FB923C"), rect(260, 790, 504, 100, P["ink"], 24), path("M470 330 H554 L574 420 H450 Z", P["white"], k=False), path("M420 520 H604 L626 610 H398 Z", P["white"], k=False), path("M512 120 L700 800 H324 Z", "none")]
    elif kind == "mailbox": b += [rect(470, 520, 84, 380, "#8B5E34", 20), rect(300, 300, 424, 260, P["sky"], 90), rect(640, 220, 40, 150, P["red"], 10), rect(330, 420, 200, 28, P["white"], 8, k=False)]
    elif kind == "bin": b += [path("M330 280 H694 L664 880 H360 Z", P["green"]), rect(300, 220, 424, 80, P["greenD"], 24), line("M430 360 V820 M512 360 V820 M594 360 V820", P["ink"], 8)]
    elif kind == "barrier": b += [rect(160, 360, 704, 140, P["white"], 24)] + [path(f"M{x} 360 H{x+120} L{x+60} 500 H{x-60} Z", P["red"], k=False) for x in (240, 480, 720)] + [rect(160, 360, 704, 140, "none", extra='fill-opacity="0"'), rect(230, 500, 70, 380, P["ink"], 18), rect(724, 500, 70, 380, P["ink"], 18)]
    elif kind == "fence": b += [rect(120, 480, 784, 70, P["white"], 14), rect(120, 660, 784, 70, P["white"], 14)] + [path(f"M{x} 380 L{x+45} 330 L{x+90} 380 V880 H{x} Z", P["white"]) for x in range(150, 900, 150)]
    elif kind == "sign": b += [rect(486, 400, 52, 500, P["ink"], 12), path("M380 120 H644 L760 236 V420 L644 536 H380 L264 420 V236 Z", P["red"]), path("M395 170 H629 L700 240 V416 L629 486 H395 L324 416 V240 Z", "none", k=False, extra='stroke="#FFFFFF" stroke-width="18"')]
    return "".join(b)
def road(kind):
    b = [rect(0, 0, 1024, 1024, "#475569", 0, k=False)]
    if kind == "straight": b += [rect(0, 0, 80, 1024, P["paper"], 0, k=False), rect(944, 0, 80, 1024, P["paper"], 0, k=False)] + [rect(486, y, 52, 120, P["goldS"], 10) for y in (60, 300, 540, 780)]
    elif kind == "crossing": b += [rect(0, 0, 80, 1024, P["paper"], 0, k=False), rect(944, 0, 80, 1024, P["paper"], 0, k=False)] + [rect(x, 380, 80, 264, P["white"], 8, k=False) for x in range(120, 900, 150)]
    else: b += [rect(0, 0, 1024, 80, P["paper"], 0, k=False), rect(0, 944, 1024, 80, P["paper"], 0, k=False)] + [rect(486, y, 52, 100, P["goldS"], 8) for y in (140, 770)] + [rect(x, 486, 100, 52, P["goldS"], 8) for x in (140, 770)] + [rect(380, 380, 264, 264, "#334155", 0, k=False)]
    return "".join(b)
def weather(kind):
    b = []
    if kind == "sun": b += [circ(512, 512, 200, P["goldS"])] + [line(f"M{512+math.cos(a)*260:.0f} {512+math.sin(a)*260:.0f} L{512+math.cos(a)*360:.0f} {512+math.sin(a)*360:.0f}", P["gold"], 40) for a in [i * math.pi / 4 for i in range(8)]]
    elif kind == "rain": b += [path("M240 520 Q200 380 340 360 Q380 220 540 260 Q700 220 740 380 Q860 400 820 520 Z", P["paper"])] + [line(f"M{x} 600 l-30 100", P["sky"], 36) for x in (320, 470, 620, 760)]
    elif kind == "moon": b += [path("M640 160 A360 360 0 1 0 880 640 A280 280 0 1 1 640 160 Z", P["goldS"]), star(220, 220, 50, P["goldS"]), star(820, 840, 36, P["goldS"])]
    elif kind == "storm": b += [path("M240 440 Q200 300 340 280 Q380 140 540 180 Q700 140 740 300 Q860 320 820 440 Z", "#94A3B8"), path("M540 450 L440 650 H530 L470 860 L650 600 H550 L620 450 Z", P["goldS"])]
    elif kind == "fog": b += [rect(180, y, 660 - (i % 2) * 120, 70, P["paper"], 35) for i, y in enumerate((300, 420, 540, 660))]
    return "".join(b)

def build():
    for folder, (s, fn) in ITEMS.items():
        asset(f"Items/{folder}", f"item-{s}-v1", 1024, 1024, fn(), "item", "flat", ["item", s], size=512)
    for k, nm in (("round", "tree-round"), ("pine", "tree-pine"), ("blossom", "tree-blossom")): asset("Environment/Trees", f"{nm}-v1", 1024, 1024, tree(k), "environment", "flat", ["tree", nm], size=512)
    for k in ("street", "post"): asset("Environment/Lamps", f"lamp-{k}-v1", 1024, 1024, lamp(k), "environment", "flat", ["lamp"], size=512)
    for k in ("hydrant", "bench", "cone", "mailbox", "bin", "barrier", "fence", "sign"): asset("Environment/Props", f"prop-{k}-v1", 1024, 1024, prop(k), "environment", "flat", ["prop", k], size=512)
    for k in ("straight", "crossing", "intersection"): asset("Environment/Roads", f"road-{k}-v1", 1024, 1024, road(k), "environment", "top-down", ["road", k], size=512)
    for k in ("sun", "rain", "moon", "storm", "fog"): asset("Environment/Weather", f"weather-{k}-v1", 1024, 1024, weather(k), "environment", "flat", ["weather", k], size=512)

if __name__ == "__main__":
    build(); save_manifest()
