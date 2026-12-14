from lib import *
from icons import NEW, G
from chars import person, civilians, officer, SKIN, HAIRC
from vehicles import VEH
from buildings import star
import re, glob

def icon_inner(name):
    """48-grid inner markup for an icon (new set or shipped v12 svg)."""
    if name in NEW: return NEW[name]
    p = ROOT / "UI/Icons" / f"icon-{name}-v1.svg"
    t = p.read_text()
    t = re.sub(r"^<svg[^>]*>", "", t); t = re.sub(r"</svg>\s*$", "", t); t = re.sub(r"<style>.*?</style>", "", t, flags=re.S)
    return t

def place_icon(name, x, y, size):
    s = size / 48
    return f'<g transform="translate({x} {y}) scale({s})">{icon_inner(name)}</g>'

ICON_STYLE = f'.k{{stroke:{P["ink"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}.n{{stroke:none}}'

def ui_svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{ICON_STYLE}'
            f'.b{{stroke:{P["ink"]};stroke-width:6;stroke-linejoin:round}}</style>{body}</svg>')

def uiasset(folder, name, w, h, body, category, view, tags, notes="", size=None):
    sp = write(ROOT / folder / f"{name}.svg", ui_svg(w, h, body)); render(sp, size or w)
    for ext in ("svg", "png"):
        MANIFEST.append(dict(id=name, file=f"{folder}/{name}.{ext}", category=category, view=view, tags=tags, format=ext, width=size or w, height=int((size or w) * h / w), status="Ready", notes=notes))

# --- panels / buttons (hard shadow, varied radii, no blur) ---
def plate(w, h, fill, state="idle", r=(28, 22, 30, 24), sh=10, pad=14):
    """A 9-sliceable plate drawn inside a w x h canvas; shadow offset sh. Slice insets = 36px."""
    dy = 0 if state != "press" else sh * 0.8
    x0, y0 = pad, pad; ww, hh = w - 2 * pad - sh, h - 2 * pad - sh
    tl, tr, br, bl = r
    d = f"M{x0+tl} {y0+dy} H{x0+ww-tr} Q{x0+ww} {y0+dy} {x0+ww} {y0+dy+tr} V{y0+dy+hh-br} Q{x0+ww} {y0+dy+hh} {x0+ww-br} {y0+dy+hh} H{x0+bl} Q{x0} {y0+dy+hh} {x0} {y0+dy+hh-bl} V{y0+dy+tl} Q{x0} {y0+dy} {x0+tl} {y0+dy} Z"
    shadow_ = "" if state == "press" else f'<g transform="translate({sh} {sh})"><path d="{d}" fill="{P["ink"]}"/></g>'
    op = ' opacity="0.55"' if state == "disabled" else ""
    f = fill
    if state == "hover": f = {P["gold"]: P["goldS"], P["sky"]: "#60A5FA", P["green"]: P["greenS"], P["red"]: "#F87171", P["navy"]: "#2747A8", P["chalk"]: P["white"], P["paper"]: P["chalk"]}.get(fill, fill)
    if state == "disabled": f = P["paper"]
    return f'<g{op}>{shadow_}<path d="{d}" fill="{f}" class="b"/></g>'

def build_panels():
    fills = {"gold": P["gold"], "sky": P["sky"], "green": P["green"], "red": P["red"], "navy": P["navy"]}
    for nm, c in fills.items():
        for st in ("idle", "hover", "press", "disabled"):
            uiasset("UI/Panels", f"button-{nm}-{st}-v1", 320, 128, plate(320, 128, c, st, (30, 24, 32, 22)), "ui", st, ["button", nm, "9-slice"], notes="9-slice insets L36 T36 R46 B46 (right/bottom include the 10px hard shadow). Put label on a separate TextLabel; ink text on gold/sky/green, white on navy/red-dark.")
    for nm, c in {"chalk": P["chalk"], "paper": P["paper"], "navy": P["navy"]}.items():
        for st in ("idle", "hover", "press", "disabled"):
            uiasset("UI/Panels", f"tile-{nm}-{st}-v1", 256, 256, plate(256, 256, c, st, (34, 26, 38, 28)), "ui", st, ["tile", nm, "9-slice"], notes="9-slice insets 42 on all sides. Tilt tiles about 1 degree in engine (Rotation = +-1).")
    uiasset("UI/Panels", "panel-chalk-v1", 512, 512, plate(512, 512, P["chalk"], "idle", (40, 28, 44, 32), 14, 18), "ui", "idle", ["panel", "modal", "9-slice"], notes="Modal body. 9-slice insets 54. Backdrop behind modals: ink at 55% opacity.")
    hdr = plate(512, 140, P["navy"], "idle", (40, 30, 10, 10), 14, 18)
    uiasset("UI/Panels", "panel-header-navy-v1", 512, 140, hdr, "ui", "idle", ["panel", "header", "9-slice"], notes="Header strip for modals; white Fredoka title.")
    uiasset("UI/Panels", "pill-chalk-v1", 256, 96, plate(256, 96, P["chalk"], "idle", (46, 40, 46, 40), 8, 10), "ui", "idle", ["pill", "9-slice"], notes="Coin/rank pill. 9-slice insets 40.")
    # badge/ping
    uiasset("UI/Panels", "badge-new-v1", 160, 96, plate(160, 96, P["redD"], "idle", (30, 30, 30, 30), 8, 10) + '<text x="76" y="62" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="36" fill="#fff">NEW</text>', "ui", "idle", ["badge"], notes="White on red-dark = 6.5:1.")
    # slots + bars (Hotbar)
    for st, fillc in (("empty", P["paper"]), ("filled", P["chalk"]), ("selected", P["goldS"])):
        body = plate(160, 160, fillc, "idle", (26, 20, 28, 22), 8, 10)
        if st == "empty": body += f'<path d="M50 50 H100 V100 H50 Z" fill="none" stroke="{P["ink"]}" stroke-width="5" stroke-dasharray="9 9" opacity="0.45"/>'
        uiasset("UI/Hotbar", f"slot-{st}-v1", 160, 160, body, "ui", st, ["slot", st], notes="Hotbar/inventory slot, 9-slice insets 30.")
    for nm, c in (("track", P["paper"]), ("fill-sky", P["sky"]), ("fill-gold", P["gold"]), ("fill-green", P["green"])):
        uiasset("UI/Panels", f"bar-{nm}-v1", 512, 64, f'<rect x="8" y="10" width="496" height="40" rx="20" fill="{c}" class="b" style="stroke-width:5"/>' + (f'<rect x="28" y="18" width="200" height="8" rx="4" fill="#fff" opacity="0.45"/>' if nm != "track" else ""), "ui", "idle", ["progress", nm, "9-slice"], notes="Bar: 9-slice insets 24 horizontal; clip fill with a UICorner, not UIStroke on text.")

RANKS = [("Cadet", 0, P["paper"], "Cadet 0 XP"), ("Officer", 100, P["sky"], ""), ("Corporal", 300, P["green"], ""), ("Sergeant", 700, P["gold"], ""),
         ("Lieutenant", 1300, P["goldS"], ""), ("Detective", 2200, "#C4B5FD", ""), ("Captain", 3500, P["navy"], ""), ("Chief", 5500, P["red"], "")]
def rank_badge(i, c):
    b = [path("M256 40 L440 110 V270 C440 380 360 440 256 480 C152 440 72 380 72 270 V110 Z", c, extra='style="stroke-width:12"')]
    b.append(path("M256 80 L406 136 V268 C406 356 342 404 256 438 C170 404 106 356 106 268 V136 Z", "none", k=False, extra=f'stroke="{P["ink"]}" stroke-width="6" opacity="0.35"'))
    n = i // 2 + 1 if i else 0
    if i == 0: b.append(circ(256, 250, 70, P["chalk"], extra='style="stroke-width:10"')); b.append(circ(256, 250, 24, P["ink"], k=False))
    elif i < 4:
        for k in range(i):
            y = 190 + k * 56; b.append(f'<path d="M156 {y} L256 {y+54} L356 {y}" fill="none" stroke="{P["ink"]}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/><path d="M156 {y} L256 {y+54} L356 {y}" fill="none" stroke="{P["goldS"]}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>')
    elif i == 4: b.append(rect(206, 150, 100, 250, P["goldS"], 18))
    elif i == 5: b.append(circ(256, 250, 80, P["white"], extra='style="stroke-width:10"')); b.append(circ(256, 250, 38, "none", extra='style="stroke-width:12"')); b.append(line("M310 304 L372 372", P["ink"], 26))
    elif i == 6: b.append(rect(166, 170, 80, 220, P["goldS"], 16)); b.append(rect(266, 170, 80, 220, P["goldS"], 16))
    else:
        b.append(star(256, 250, 130, P["goldS"]))
    return "".join(b)

def build_ranks():
    for i, (nm, xp, c, _) in enumerate(RANKS):
        uiasset("UI/Ranks", f"rank-badge-{nm.lower()}-v1", 512, 512, rank_badge(i, c), "ui", "badge", ["rank", nm.lower()], notes=f"{nm}: {xp} XP. Shield badge; colour-coded (silhouette in costume escalates too).")
    # ladder board
    b = [rect(30, 30, 964, 964, P["chalk"], 40, extra='style="stroke-width:8"')]
    for i, (nm, xp, c, _) in enumerate(RANKS):
        y = 70 + i * 114
        b.append(rect(80, y, 864, 98, P["paper"] if i % 2 else P["white"], 26, extra='style="stroke-width:5"'))
        b.append(f'<g transform="translate(96 {y+9}) scale(0.16)">{rank_badge(i, c)}</g>')
        b.append(f'<text x="210" y="{y+62}" font-family="DejaVu Sans, Arial" font-weight="700" font-size="40" fill="{P["ink"]}">{nm}</text>')
        b.append(f'<text x="920" y="{y+62}" text-anchor="end" font-family="DejaVu Sans, Arial" font-weight="700" font-size="34" fill="{P["navy"]}">{xp:,} XP</text>')
    uiasset("UI/Ranks", "rank-ladder-v1", 1024, 1024, "".join(b), "ui", "board", ["rank", "ladder"], notes="All 8 ranks with XP thresholds (0/100/300/700/1300/2200/3500/5500).")

MISSIONS = [("Catch the Burglar", "burglar", "pin", P["red"]), ("Balloon Rescue", "balloon", "tick", P["sky"]), ("Lost Cat", "paw", "pin", P["gold"]), ("Speeding Ticket", "ticket", "radar", P["navy"]),
            ("Medicine Delivery", "medicine", "route", P["green"]), ("Broken Car", "wrench", "patrol-car", P["gold"]), ("Crossing Guard", "stop", "team", P["red"]), ("Package Delivery", "package", "route", P["gold"]),
            ("Package Route", "package", "map", P["sky"]), ("Escort Auntie May", "escort", "heart", P["green"]), ("K-9 Sniff Trail", "k9", "paw", P["gold"]), ("Net Launcher Benny", "net", "burglar", P["red"]),
            ("Harbor Patrol", "boat", "harbor", P["sky"]), ("Pursuit", "patrol-car", "siren", P["red"]), ("Co-op Hold Benny", "team", "cuffs", P["navy"]), ("Rain Patrol", "torch", "weather", P["sky"]),
            ("Airport Lost Suitcase", "airport", "package", P["gold"]), ("Enzi's Lost Key", "avatar", "pin", P["green"])]
def build_missions():
    def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    for nm, a, bb, c in MISSIONS:
        body = plate(512, 512, P["chalk"], "idle", (46, 30, 50, 34), 14, 18) + f'<path d="M32 32 H340 Q320 120 340 180 H32 Z" fill="none"/>'
        body += f'<rect x="32" y="32" width="436" height="104" rx="30" fill="{c}" class="b" style="stroke-width:5"/>'
        body += f'<text x="250" y="102" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="{40 if len(nm) <= 14 else int(40 * 14 / len(nm)) + 4}" fill="{P["white"] if c in (P["navy"], P["red"]) else P["ink"]}">{nm}</text>'
        sz = 210
        body += place_icon(a if a != "weather" else "bell", 74, 170, sz) + place_icon(bb if bb != "weather" else "bell", 262, 250, 160)
        uiasset("UI/Dispatch", f"mission-{slug(nm)}-v1", 512, 512, body, "ui", "card", ["mission", slug(nm), "dispatch"], notes="Pictures-first mission card art; HUD adds the live title/timer as TextLabels over the coloured header.")

def build_garage():
    def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    for folder, (sl, fn) in VEH.items():
        for st in ("owned", "locked"):
            body = plate(512, 512, P["chalk"] if st == "owned" else P["paper"], "idle", (46, 30, 50, 34), 14, 18)
            body += f'<g transform="translate(60 120) scale(0.38)" {"opacity=\"0.45\"" if st=="locked" else ""}>{fn()}</g>'
            body += f'<rect x="60" y="400" width="360" height="50" rx="22" fill="{P["navy"]}" class="b" style="stroke-width:4"/><text x="240" y="436" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="28" fill="#fff">{folder}</text>'
            if st == "locked": body += place_icon("lock", 340, 40, 110)
            else: body += place_icon("tick", 360, 44, 90)
            uiasset("UI/Garage", f"garage-card-{sl}-{st}-v1", 512, 512, body, "ui", st, ["garage", sl, st], notes="Garage tile art. Owned shows a drawn tick; locked shows a drawn padlock.")

def build_daily():
    rewards = [("coin", "50"), ("coin", "75"), ("xp", "40"), ("coin", "100"), ("costume", ""), ("coin", "150"), ("star-badge", "Big")]
    for d, (ic, amt) in enumerate(rewards, 1):
        for st in ("ready", "claimed", "future"):
            c = {"ready": P["goldS"], "claimed": P["greenS"], "future": P["paper"]}[st]
            body = plate(256, 320, c, "idle", (34, 26, 38, 28), 10, 12) + f'<text x="118" y="64" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="34" fill="{P["ink"]}">Day {d}</text>'
            body += place_icon(ic, 58, 90, 128) + (f'<text x="118" y="270" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="40" fill="{P["ink"]}">{amt}</text>' if amt else "")
            if st == "claimed": body += place_icon("accept", 150, 18, 76)
            if st == "future": body += f'<rect x="12" y="12" width="224" height="288" rx="26" fill="{P["paper"]}" opacity="0.45"/>'
            uiasset("UI/Daily", f"daily-day{d}-{st}-v1", 256, 320, body, "ui", st, ["daily", f"day{d}", st], notes="7-day no-punishment login calendar tile (missing a day never resets).")

def build_onboarding():
    steps = [("Welcome, Officer!", "enzi+mia"), ("Radio dispatch", "radio"), ("Follow the pin", "pin"), ("Earn coins and XP", "coin"), ("Rank up!", "rank")]
    for i, (title, kind) in enumerate(steps, 1):
        body = rect(30, 30, 964, 964, P["chalk"], 48, extra='style="stroke-width":8') if False else rect(30, 30, 964, 964, P["chalk"], 48, extra='style="stroke-width:8"')
        body += rect(30, 30, 964, 150, P["navy"], 48, extra='style="stroke-width:8"') + f'<text x="512" y="130" text-anchor="middle" font-family="DejaVu Sans, Arial" font-weight="700" font-size="64" fill="#fff">{title}</text>'
        if kind == "enzi+mia":
            body += f'<g transform="translate(10 200) scale(0.55)">{person(dict(civilians()["Enzi"], happy=True))}</g><g transform="translate(480 200) scale(0.55)">{person(dict(civilians()["Mia"], happy=True))}</g><g transform="translate(270 210) scale(0.66)">{officer(3, True)}</g>'
        elif kind == "radio": body += place_icon("radio", 232, 260, 560) + place_icon("siren", 60, 700, 200)
        elif kind == "pin": body += place_icon("map", 192, 240, 640) + place_icon("pin", 600, 220, 260)
        elif kind == "coin": body += place_icon("coin", 120, 300, 360) + place_icon("xp", 520, 300, 360) + place_icon("star-badge", 400, 640, 220)
        else: body += place_icon("rank", 232, 260, 560)
        uiasset("UI/Onboarding", f"onboarding-step{i}-v1", 1024, 1024, body, "ui", "card", ["onboarding", f"step{i}"], notes="Picture-first step card; the HUD overlays one short sentence (max 6 words).")

if __name__ == "__main__":
    build_panels(); build_ranks(); build_missions(); build_garage(); build_daily(); build_onboarding(); save_manifest()
