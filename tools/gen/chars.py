from lib import *

SKIN = dict(light="#FFD7B5", tan="#E8B58A", brown="#B9774A", deep="#8A5530", pale="#FBE3CF")
HAIRC = dict(black="#1F2937", brown="#6B3F1D", blond="#E8B84A", red="#C2410C", white="#F4F6F9", grey="#CBD5E1")

def person(o):
    """Chibi figure on a 1024 canvas. o = dict of options. Returns svg body."""
    s = o.get("skin", SKIN["light"]); hc = o.get("hair", HAIRC["brown"])
    happy = o.get("happy", False); scale = o.get("scale", 1.0)
    shirt = o.get("shirt", P["sky"]); pants = o.get("pants", P["navy"]); vest = o.get("vest", True)
    cap = o.get("cap", True); hairstyle = o.get("hairstyle", "short")
    rank = o.get("rank", 2)  # 0 cadet .. 7 chief, drives trims
    b = []
    cx = 512
    # ground shadow
    b.append(ground_shadow(cx, 962, 190))
    # legs
    b.append(rect(436, 690, 70, 232, pants, 26)); b.append(rect(518, 690, 70, 232, pants, 26))
    sh = o.get("shoes", P["ink"])
    b.append(rect(418, 896, 96, 52, sh, 24)); b.append(rect(510, 896, 96, 52, sh, 24))
    # back hair (long styles) behind body
    if hairstyle in ("long", "ponytail"):
        b.append(path("M350 300 Q330 520 380 560 L644 560 Q694 520 674 300 Z", hc))
    # arms
    arm = o.get("sleeve", shirt)
    if happy:
        b.append(f'<g transform="rotate(-150 636 520)">{rect(612, 500, 56, 190, arm, 26)}{circ(640, 700, 34, s)}</g>')
        b.append(rect(356, 500, 56, 190, arm, 26)); b.append(circ(384, 704, 34, s))
    else:
        b.append(rect(356, 500, 56, 190, arm, 26)); b.append(circ(384, 704, 34, s))
        b.append(rect(612, 500, 56, 190, arm, 26)); b.append(circ(640, 704, 34, s))
    # torso
    b.append(rect(398, 470, 228, 232, shirt, 40))
    if o.get("collar", True):
        b.append(path("M470 470 L512 530 L554 470 Z", P["chalk"]))
    if vest:
        b.append(path("M398 500 Q398 470 430 470 L478 470 L512 560 L546 470 L594 470 Q626 470 626 500 L626 700 L398 700 Z", P["navy"]))
        b.append(rect(398, 632, 228, 30, P["goldS"], 0, k=False))
        b.append(line("M398 632 H626 M398 662 H626", P["ink"], 4))
        b.append(path("M452 540 l11 22 25 3 -18 17 5 25 -23 -12 -23 12 5 -25 -18 -17 25 -3 z", P["gold"], extra='transform="scale(0.9) translate(52 60)"'))
    # belt
    b.append(rect(392, 690, 240, 30, P["ink"], 10, k=False)); b.append(rect(488, 692, 48, 26, P["gold"], 6, extra='stroke-width="4"'))
    # rank trims
    r = rank
    if o.get("chevrons"):
        for i in range(o["chevrons"]):
            y = 548 + i * 26
            b.append(line(f"M{362} {y} L{384} {y+16} L{406} {y}", P["goldS"], 12))
            b.append(line(f"M{362} {y} L{384} {y+16} L{406} {y}", P["ink"], 3))
    if o.get("bars"):
        for i in range(o["bars"]):
            b.append(rect(364 + i * 26, 522, 20, 46, P["goldS"], 4, extra='stroke-width="4"'))
    if o.get("epaulettes"):
        b.append(rect(402, 462, 64, 26, P["gold"], 10, extra='stroke-width="4"')); b.append(rect(558, 462, 64, 26, P["gold"], 10, extra='stroke-width="4"'))
    if o.get("tie"):
        b.append(path("M500 480 L524 480 L534 600 L512 624 L490 600 Z", o["tie"]))
    if o.get("patch"):
        b.append(circ(384, 520, 20, P["gold"], extra='stroke-width="4"'))
    # neck + head
    b.append(rect(480, 440, 64, 50, s, 18))
    b.append(ell(cx, 320, 168, 156, s))
    b.append(ell(344, 336, 24, 34, s)); b.append(ell(680, 336, 24, 34, s))
    # hair
    hs = hairstyle
    if hs == "short":
        b.append(path("M350 300 Q356 176 512 168 Q668 176 674 300 Q640 244 512 236 Q384 244 350 300 Z", hc))
    elif hs == "curly":
        for i, (x, y) in enumerate([(372, 230), (440, 190), (512, 176), (584, 190), (652, 230), (352, 290), (672, 290)]):
            b.append(circ(x, y, 48, hc))
    elif hs in ("long", "ponytail"):
        b.append(path("M344 316 Q344 170 512 164 Q680 170 680 316 Q640 232 512 226 Q384 232 344 316 Z", hc))
    elif hs == "bun":
        b.append(circ(512, 150, 62, hc)); b.append(path("M346 300 Q352 190 512 184 Q672 190 678 300 Q640 244 512 238 Q384 244 346 300 Z", hc))
    elif hs == "bald":
        b.append(path("M350 290 Q420 250 512 248 Q604 250 674 290 Q640 232 512 226 Q384 232 350 290 Z", hc, k=False))
    if o.get("beanie"):
        b.append(path("M340 300 Q346 160 512 150 Q678 160 684 300 Z", o["beanie"]))
        b.append(rect(332, 262, 360, 46, o.get("beanie2", P["sky"]), 22))
        for x in (392, 466, 540, 614): b.append(line(f"M{x} 268 v34", P["white"], 10))
    # face
    ey = 332
    if happy:
        b.append(line(f"M402 {ey+6} Q426 {ey-24} 450 {ey+6}", P["ink"], 9)); b.append(line(f"M574 {ey+6} Q598 {ey-24} 622 {ey+6}", P["ink"], 9))
    else:
        for x in (426, 598):
            b.append(ell(x, ey, 20, 26, P["ink"], k=False)); b.append(circ(x + 7, ey - 9, 7, P["white"], k=False))
    b.append(ell(392, 392, 28, 18, P["red"], k=False, extra='opacity="0.28"')); b.append(ell(632, 392, 28, 18, P["red"], k=False, extra='opacity="0.28"'))
    if happy:
        b.append(path("M456 392 Q512 470 568 392 Z", P["ink"])); b.append(path("M482 430 Q512 452 542 430 Q512 420 482 430 Z", P["red"], k=False))
    else:
        b.append(line("M470 400 Q512 436 554 400", P["ink"], 8))
    if o.get("glasses"):
        b.append(circ(426, ey, 42, "none", extra='fill-opacity="0"')); b.append(circ(598, ey, 42, "none", extra='fill-opacity="0"')); b.append(line("M468 ey".replace("ey", str(ey)) + " H556", P["ink"], 6))
    if o.get("mask"):
        b.append(rect(360, 296, 304, 70, P["ink"], 30)); 
        for x in (426, 598):
            b.append(ell(x, ey, 20, 22, P["white"], k=False)); b.append(circ(x, ey, 9, P["ink"], k=False))
    # fringe over forehead for long styles
    if hs in ("long", "ponytail", "bun"):
        b.append(path("M360 280 Q420 230 512 236 Q604 230 664 280 Q600 250 512 262 Q424 250 360 280 Z", hc, k=False))
    if hs == "ponytail":
        b.append(path("M650 230 Q760 250 740 380 Q700 330 660 300 Z", hc))
    # cap
    if cap:
        b.append(path("M330 262 Q334 128 512 120 Q690 128 694 262 Q512 232 330 262 Z", P["navy"]))
        b.append(rect(322, 236, 380, 36, P["goldS"] if rank >= 5 else P["navy"], 14, extra='stroke-width="6"'))
        b.append(path("M338 268 Q512 300 686 268 L700 292 Q512 326 324 292 Z", "#0F1D4D"))
        b.append(path("M512 140 l15 30 33 4 -24 23 6 33 -30 -16 -30 16 6 -33 -24 -23 33 -4 z", P["gold"], extra='transform="translate(0 4) scale(1)"' if False else 'transform="translate(512 190) scale(0.8) translate(-512 -190)"'))
        if rank >= 6:
            b.append(rect(330, 236, 364, 14, P["gold"], 6, k=False))
    if o.get("hat2"):
        b.append(o["hat2"])
    return "".join(b)

def officer(rank_idx, happy=False, **kw):
    ranks = [dict(vest=False, rank=0),
             dict(rank=1),
             dict(rank=2, chevrons=1),
             dict(rank=3, chevrons=2, patch=True),
             dict(rank=4, bars=1),
             dict(rank=5, tie=P["red"], cap=False, shirt=P["chalk"], vest=False, bars=0, hat2=fedora(), epaulettes=False),
             dict(rank=6, bars=2, epaulettes=True),
             dict(rank=7, epaulettes=True, shirt=P["chalk"], bars=3)]
    o = ranks[rank_idx].copy(); o.update(kw); o["happy"] = happy
    return person(o)

def fedora():
    return (path("M318 250 Q340 120 512 112 Q684 120 706 250 Q512 226 318 250 Z", "#6B4A2B") +
            rect(300, 238, 424, 36, "#4B3220", 18) + rect(330, 218, 364, 24, P["gold"], 8, k=False))

RANK_NAMES = ["Cadet", "Officer", "Corporal", "Sergeant", "Lieutenant", "Detective", "Captain", "Chief"]
RANK_DIR = ["Officer Cadet", "Officer", "Corporal", "Sergeant", "Lieutenant", "Detective", "Captain", "Chief"]
RANK_SKIN = [SKIN["light"], SKIN["tan"], SKIN["brown"], SKIN["light"], SKIN["deep"], SKIN["tan"], SKIN["pale"], SKIN["brown"]]
RANK_HAIR = [("short", HAIRC["brown"]), ("short", HAIRC["black"]), ("ponytail", HAIRC["black"]), ("short", HAIRC["red"]), ("curly", HAIRC["black"]),
             ("short", HAIRC["blond"]), ("long", HAIRC["grey"]), ("short", HAIRC["white"])]

def civilians():
    return {
        "Enzi": dict(skin=SKIN["tan"], hair=HAIRC["black"], hairstyle="short", cap=False, vest=False, shirt=P["green"], sleeve=P["green"], pants="#334155",
                     hat2=helmet(), collar=False, patch=True),
        "Mia": dict(skin=SKIN["light"], hair=HAIRC["brown"], hairstyle="ponytail", cap=False, vest=False, shirt="#F9A8D4", sleeve="#F9A8D4", pants=P["sky"], collar=False),
        "Timmy": dict(skin=SKIN["pale"], hair=HAIRC["blond"], hairstyle="short", cap=False, vest=False, shirt=P["red"], sleeve=P["red"], pants=P["navy"], collar=False, scale=0.86),
        "Grandma Rose": dict(skin=SKIN["pale"], hair=HAIRC["white"], hairstyle="bun", cap=False, vest=False, shirt="#C084FC", sleeve="#C084FC", pants="#6D28D9", glasses=True, collar=False),
        "Sam Mechanic": dict(skin=SKIN["brown"], hair=HAIRC["black"], hairstyle="short", cap=False, vest=False, shirt=P["sky"], sleeve=P["sky"], pants=P["gold"], collar=False, hat2=capflat()),
        "Benny Burglar": dict(skin=SKIN["tan"], hair=HAIRC["black"], hairstyle="short", cap=False, vest=False, shirt=P["chalk"], sleeve=P["chalk"], pants=P["ink"], beanie=P["navy"], mask=True, collar=False, tie=None),
        "Auntie May": dict(skin=SKIN["deep"], hair=HAIRC["black"], hairstyle="curly", cap=False, vest=False, shirt=P["goldS"], sleeve=P["goldS"], pants=P["green"], collar=False, hat2=sunhat()),
        "Officer Pip": dict(skin=SKIN["tan"], hair=HAIRC["brown"], hairstyle="short", rank=1, scale=0.9),
    }

def helmet():
    return (path("M336 262 Q340 120 512 112 Q684 120 688 262 Q512 236 336 262 Z", P["gold"]) +
            rect(330, 244, 364, 28, P["goldS"], 12) + line("M512 118 V236", P["ink"], 6) + line("M430 128 Q440 200 436 244 M594 128 Q584 200 588 244", P["ink"], 5))
def capflat():
    return path("M336 262 Q350 170 512 160 Q674 170 688 262 Q512 236 336 262 Z", P["red"]) + rect(330, 248, 364, 28, P["redD"], 10)
def sunhat():
    return ell(512, 222, 250, 52, P["goldS"]) + path("M390 220 Q400 120 512 116 Q624 120 634 220 Z", P["goldS"]) + rect(388, 190, 248, 28, P["red"], 6)
