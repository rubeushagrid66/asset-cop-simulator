from lib import *
import shutil, re, glob, os
G = f'<style>.k{{stroke:{P["ink"]};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}.n{{stroke:none}}</style>'
def wrap(inner): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="512" height="512">{G}{inner}</svg>'
def K(x): return f'<g class="k">{x}</g>'
N, I, SK, GD, GS, RD, GR, PA, CH, WH = P["navy"], P["ink"], P["sky"], P["gold"], P["goldS"], P["red"], P["green"], P["paper"], P["chalk"], P["white"]
def circle_btn(c, inner): return K(f'<circle cx="24" cy="24" r="19" fill="{c}"/>') + inner
def tick(c=WH, w=5): return f'<path d="M14 25l7 7 14-15" fill="none" stroke="{I}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 25l7 7 14-15" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
NEW = {

 "route": K(f'<path d="M12 40c-8-6 0-14 8-14s14-2 14-8-6-8-10-10" fill="none" stroke-width="3.5" stroke-dasharray="1 7"/><circle cx="12" cy="40" r="5" fill="{GR}"/><path d="M34 6c-6 0-9 4-9 9 0 6 9 14 9 14s9-8 9-14c0-5-3-9-9-9z" fill="{RD}"/><circle cx="34" cy="15" r="3.5" fill="{WH}"/>'),
 "k9": K(f'<path d="M10 14l6 8-8 6zM38 14l-6 8 8 6z" fill="#B07A3A"/><ellipse cx="24" cy="26" rx="14" ry="13" fill="#E8BE7F"/><ellipse cx="24" cy="32" rx="8" ry="6" fill="{PA}"/><ellipse cx="24" cy="29.5" rx="3" ry="2" fill="{I}"/><circle cx="18" cy="23" r="2" fill="{I}" class="n"/><circle cx="30" cy="23" r="2" fill="{I}" class="n"/><rect x="14" y="38" width="20" height="6" rx="3" fill="{N}"/>'),
 "net": K(f'<path d="M6 40l20-20" stroke-width="7" fill="none"/><path d="M26 20l8-12 8 4 4 8-12 8z" fill="{PA}" fill-opacity="0.85"/><path d="M30 14l10 10M34 10l10 10M26 20l16-4" fill="none" stroke-width="2.5"/><circle cx="10" cy="38" r="4" fill="{RD}"/>'),
 "escort": K(f'<circle cx="16" cy="14" r="7" fill="#FFD7B5"/><path d="M5 40c0-10 4-15 11-15s11 5 11 15z" fill="{SK}"/><circle cx="33" cy="20" r="6" fill="#B9774A"/><path d="M24 40c0-8 4-12 9-12s10 4 10 12z" fill="{GD}"/><path d="M20 30l7 0" fill="none" stroke-width="3"/>'),
 "home": K(f'<path d="M6 24L24 8l18 16z" fill="{RD}"/><rect x="11" y="23" width="26" height="19" rx="2" fill="{GS}"/><rect x="20" y="30" width="8" height="12" rx="1" fill="{SK}"/>'),
 "map": K(f'<path d="M6 12l12-4 12 4 12-4v28l-12 4-12-4-12 4z" fill="{CH}"/><path d="M18 8v28M30 12v28" fill="none"/><circle cx="30" cy="22" r="4.5" fill="{RD}"/>'),
 "pin": K(f'<path d="M24 43C14 30 10 24 10 18a14 14 0 0128 0c0 6-4 12-14 25z" fill="{RD}"/><circle cx="24" cy="18" r="5.5" fill="{WH}"/>'),
 "timer": K(f'<circle cx="24" cy="27" r="15" fill="{CH}"/><rect x="19" y="5" width="10" height="5" rx="2" fill="{GD}"/><path d="M24 27V17M24 27l7 4" fill="none" stroke-width="3.5"/>'),
 "xp": K(f'<path d="M27 4L10 27h11l-3 17 20-26H26z" fill="{SK}"/>'),
 "backup": K(f'<path d="M24 5l15 6v12c0 10-7 17-15 20C16 40 9 33 9 23V11z" fill="{N}"/>') + f'<path d="M24 15l2.5 5 5.5.7-4 3.8 1 5.5-5-2.7-5 2.7 1-5.5-4-3.8 5.5-.7z" fill="{GD}" stroke="{I}" stroke-width="1.5" stroke-linejoin="round"/>',
 "quick-words": K(f'<path d="M7 8h34v24H22l-9 8v-8H7z" fill="{CH}"/><path d="M14 17h20M14 24h13" fill="none" stroke-width="3.5"/>'),
 "settings": K(f'<path d="M20 4h8l1.5 5 4.5 2 4.5-3 5.5 5.5-3 4.5 2 4.5 5 1.5v8l-5 1.5-2 4.5 3 4.5-5.5 5.5-4.5-3-4.5 2-1.5 5h-8l-1.5-5-4.5-2-4.5 3L1 38l3-4.5-2-4.5-5-1.5v-8" fill="none" stroke="none"/>'
             f'<circle cx="24" cy="24" r="15" fill="{PA}"/>' + "".join(f'<rect x="21" y="3" width="6" height="9" rx="2" fill="{PA}" transform="rotate({a} 24 24)"/>' for a in range(0, 360, 45)) + f'<circle cx="24" cy="24" r="14" fill="{PA}"/><circle cx="24" cy="24" r="6" fill="{CH}"/>'),
 "sound-on": K(f'<path d="M6 18h8l10-8v28l-10-8H6z" fill="{GD}"/><path d="M30 17q5 7 0 14M35 12q9 12 0 24" fill="none" stroke-width="3.5"/>'),
 "sound-off": K(f'<path d="M6 18h8l10-8v28l-10-8H6z" fill="{PA}"/><path d="M30 18l12 12M42 18L30 30" fill="none" stroke="{RD}" stroke-width="5"/>'),
 "music": K(f'<path d="M18 36V10l22-5v26" fill="none" stroke-width="3.5"/><ellipse cx="13" cy="36" rx="7" ry="5.5" fill="{SK}"/><ellipse cx="35" cy="31" rx="7" ry="5.5" fill="{SK}"/>'),
 "team": K(f'<circle cx="16" cy="16" r="7" fill="#FFD7B5"/><path d="M4 40c0-9 5-13 12-13s12 4 12 13z" fill="{SK}"/><circle cx="33" cy="19" r="6" fill="#E8B58A"/><path d="M24 40c0-8 4-12 9-12s11 4 11 12z" fill="{GR}"/>'),
 "accept": circle_btn(GR, tick(WH)),
 "decline": circle_btn(RD, f'<path d="M16 16l16 16M32 16L16 32" fill="none" stroke="{I}" stroke-width="9" stroke-linecap="round"/><path d="M16 16l16 16M32 16L16 32" fill="none" stroke="{WH}" stroke-width="5" stroke-linecap="round"/>'),
 "plus": K(f'<rect x="8" y="8" width="32" height="32" rx="8" fill="{GR}"/>') + f'<path d="M24 15v18M15 24h18" stroke="{I}" stroke-width="9" stroke-linecap="round"/><path d="M24 15v18M15 24h18" stroke="{WH}" stroke-width="5" stroke-linecap="round"/>',
 "back": K(f'<path d="M6 24l16-16v10h20v12H22v10z" fill="{SK}"/>'),
 "info": circle_btn(SK, f'<path d="M24 22v12" stroke="{I}" stroke-width="8" stroke-linecap="round"/><path d="M24 22v12" stroke="{WH}" stroke-width="4.5" stroke-linecap="round"/><circle cx="24" cy="15" r="3.5" fill="{WH}" stroke="{I}" stroke-width="2"/>'),
 "trophy": K(f'<path d="M14 6h20v14a10 10 0 01-20 0z" fill="{GD}"/><path d="M14 10H6c0 8 3 11 9 12M34 10h8c0 8-3 11-9 12" fill="none"/><rect x="21" y="30" width="6" height="8" fill="{GS}"/><rect x="14" y="38" width="20" height="6" rx="2" fill="{N}"/>'),
 "leaderboard": K(f'<rect x="4" y="26" width="13" height="16" fill="{SK}"/><rect x="17" y="14" width="14" height="28" fill="{GD}"/><rect x="31" y="22" width="13" height="20" fill="{GR}"/>') + f'<path d="M24 19l1.5 3 3.3.5-2.4 2.3.6 3.3-3-1.6-3 1.6.6-3.3-2.4-2.3 3.3-.5z" fill="{WH}" stroke="{I}" stroke-width="1.5"/>',
 "golden-donut": K(f'<circle cx="24" cy="24" r="19" fill="{GD}"/><circle cx="24" cy="24" r="6" fill="{CH}"/><path d="M12 14l4 3M32 10l-2 5M38 26l-5-1M14 34l4-3" fill="none" stroke="{WH}" stroke-width="3"/>'),
 "enter": K(f'<rect x="6" y="6" width="22" height="36" rx="3" fill="{PA}"/><path d="M20 24h22M34 16l8 8-8 8" fill="none" stroke="{GR}" stroke-width="5"/>'),
 "exit": K(f'<rect x="6" y="6" width="22" height="36" rx="3" fill="{PA}"/><path d="M42 24H20M28 16l-8 8 8 8" fill="none" stroke="{RD}" stroke-width="5"/>'),
 "horn": K(f'<path d="M6 18h8l16-10v32L14 30H6z" fill="{GD}"/><path d="M36 16q5 8 0 16" fill="none" stroke-width="3.5"/>'),
 "wail": K(f'<path d="M12 36V22a12 12 0 0124 0v14z" fill="{RD}"/><rect x="8" y="36" width="32" height="7" rx="2" fill="{N}"/><path d="M4 12l6 4M44 12l-6 4M24 2v6" fill="none" stroke-width="3.5"/>'),
 "yelp": K(f'<path d="M12 36V22a12 12 0 0124 0v14z" fill="{SK}"/><rect x="8" y="36" width="32" height="7" rx="2" fill="{N}"/><path d="M3 20h5M40 20h5M6 10l5 4M42 10l-5 4" fill="none" stroke-width="3.5"/>'),
 "season-pass": K(f'<rect x="4" y="10" width="40" height="28" rx="5" fill="{GS}"/><path d="M16 10v28" stroke-dasharray="3 3" fill="none"/>') + f'<path d="M30 17l2.2 4.5 5 .7-3.6 3.5.9 5-4.5-2.4-4.5 2.4.9-5-3.6-3.5 5-.7z" fill="{RD}" stroke="{I}" stroke-width="2"/>',
 "costume": K(f'<path d="M7 28Q8 8 24 6Q40 8 41 28Q24 24 7 28z" fill="{N}"/><path d="M7 28Q24 33 41 28l2 6Q24 41 5 34z" fill="#0F1D4D"/>') + f'<path d="M24 10l2 4 4.4.6-3.2 3 .8 4.3-4-2.1-4 2.1.8-4.3-3.2-3 4.4-.6z" fill="{GD}" stroke="{I}" stroke-width="1.5"/>',
 "heart": K(f'<path d="M24 42C8 30 5 20 9 13c4-6 12-4 15 2 3-6 11-8 15-2 4 7 1 17-15 29z" fill="{RD}"/>'),
 "bell": K(f'<path d="M10 34c3-3 4-7 4-12a10 10 0 0120 0c0 5 1 9 4 12z" fill="{GD}"/><circle cx="24" cy="38" r="4" fill="{N}"/><circle cx="24" cy="8" r="2.5" fill="{GD}"/>'),
 "boost": K(f'<path d="M24 4c8 6 10 16 8 26H16c-2-10 0-20 8-26z" fill="{CH}"/><circle cx="24" cy="18" r="4" fill="{SK}"/><path d="M16 30l-6 8 8-2M32 30l6 8-8-2" fill="{RD}"/><path d="M20 34h8l-4 10z" fill="{GD}"/>'),
 "hq": K(f'<rect x="6" y="22" width="36" height="20" rx="2" fill="{CH}"/><rect x="17" y="6" width="14" height="20" fill="{N}"/>') + f'<path d="M24 11l1.5 3 3.3.5-2.4 2.3.6 3.3-3-1.6-3 1.6.6-3.3-2.4-2.3 3.3-.5z" fill="{GD}" stroke="{I}" stroke-width="1.5"/>' + K(f'<rect x="20" y="32" width="8" height="10" fill="{GD}"/>'),
 "patrol-car": K(f'<rect x="4" y="22" width="40" height="14" rx="6" fill="{WH}"/><path d="M12 22q2-10 8-10h8q6 0 8 10z" fill="{WH}"/><rect x="4" y="30" width="40" height="6" fill="{N}"/><rect x="19" y="6" width="5" height="5" fill="{RD}"/><rect x="24" y="6" width="5" height="5" fill="{SK}"/><circle cx="14" cy="38" r="5" fill="{I}"/><circle cx="34" cy="38" r="5" fill="{I}"/>'),
 "bike": K(f'<circle cx="11" cy="32" r="8" fill="{PA}"/><circle cx="37" cy="32" r="8" fill="{PA}"/><path d="M11 32l9-14h14l3 14M20 18l6 14h-15" fill="none" stroke="{N}" stroke-width="4"/><path d="M34 18l2-6h5" fill="none"/>'),
 "scooter": K(f'<circle cx="10" cy="36" r="6" fill="{I}"/><circle cx="38" cy="36" r="6" fill="{I}"/><rect x="10" y="30" width="28" height="6" rx="3" fill="{SK}"/><path d="M36 32l3-24h6" fill="none" stroke="{N}" stroke-width="4"/>'),
 "boat": K(f'<path d="M4 28h40l-6 12H10z" fill="{N}"/><path d="M14 28v-8h18l4 8z" fill="{WH}"/><rect x="20" y="12" width="6" height="6" fill="{RD}"/>') + f'<path d="M2 42q5-4 10 0t10 0t10 0t10 0t6 0" fill="none" stroke="{SK}" stroke-width="3.5" stroke-linecap="round"/>',
 "helicopter": K(f'<ellipse cx="22" cy="28" rx="14" ry="10" fill="{N}"/><path d="M34 26l11-3v8l-11-1z" fill="{N}"/><path d="M26 22q8 0 9 6h-9z" fill="#BFE3FF"/><path d="M6 12h34" stroke-width="4"/><path d="M12 42h22M16 38v4M30 38v4" fill="none"/>'),
 "bank": K(f'<path d="M4 18L24 6l20 12z" fill="{PA}"/><rect x="8" y="20" width="6" height="18" fill="{WH}"/><rect x="21" y="20" width="6" height="18" fill="{WH}"/><rect x="34" y="20" width="6" height="18" fill="{WH}"/><rect x="4" y="38" width="40" height="6" rx="2" fill="{PA}"/>'),
 "clinic": K(f'<rect x="6" y="8" width="36" height="34" rx="4" fill="{CH}"/><path d="M20 14h8v7h7v8h-7v7h-8v-7h-7v-8h7z" fill="{RD}"/>'),
 "donut-shop": K(f'<circle cx="24" cy="24" r="18" fill="#D9A15B"/><circle cx="24" cy="24" r="15" fill="#F9A8D4"/><circle cx="24" cy="24" r="5" fill="{CH}"/><path d="M13 16l4 2M32 12l-2 4M36 28l-4-1M16 35l3-3" fill="none" stroke="{WH}" stroke-width="3"/>'),
 "school": K(f'<rect x="4" y="18" width="40" height="24" rx="3" fill="#F4B58A"/><path d="M16 18v-8l8-6 8 6v8z" fill="{N}"/><circle cx="24" cy="14" r="3" fill="{WH}"/><rect x="20" y="30" width="8" height="12" fill="{GD}"/>'),
 "harbor": K(f'<circle cx="24" cy="12" r="5" fill="none"/><path d="M24 17v24M12 26h24M8 34q4 8 16 8t16-8" fill="none" stroke-width="3.5"/>') ,
 "airport": K(f'<path d="M24 4c3 0 4 3 4 6v8l14 8v4l-14-4v8l5 4v3l-9-2-9 2v-3l5-4v-8L6 30v-4l14-8v-8c0-3 1-6 4-6z" fill="{CH}"/>'),
 "park": K(f'<rect x="21" y="26" width="6" height="16" fill="#B45309"/><circle cx="24" cy="18" r="13" fill="{GR}"/><circle cx="17" cy="22" r="6" fill="{GR}" stroke="none"/>'),
 "coin-pack": K(f'<ellipse cx="24" cy="36" rx="16" ry="6" fill="{GD}"/><ellipse cx="24" cy="29" rx="16" ry="6" fill="{GS}"/><ellipse cx="24" cy="22" rx="16" ry="6" fill="{GD}"/><ellipse cx="24" cy="15" rx="16" ry="6" fill="{GS}"/>'),
 "star-badge": K(f'<path d="M24 4l6 12 13 2-9.5 9 2.3 13L24 34l-11.8 6 2.3-13L5 18l13-2z" fill="{GD}"/>'),
}

def build():
    d = ROOT / "UI/Icons"
    src = ROOT.parent / "cop-simulator" / "release" / "icons-v12" / "svg"
    names = []
    if src.exists():
        for f in sorted(src.glob("ic_*.svg")):
            nm = f.stem[3:].replace("_", "-")
            t = f.read_text().replace('width="512" height="512"', 'width="512" height="512"')
            sp = write(d / f"icon-{nm}-v1.svg", t); render(sp, 512); names.append(nm)
            for ext in ("svg", "png"):
                MANIFEST.append(dict(id=f"icon-{nm}-v1", file=f"UI/Icons/icon-{nm}-v1.{ext}", category="icon", view="flat", tags=["icon", nm, "from-game-v12"], format=ext, width=512, height=512, status="Ready", notes="Mirrors the shipped v12 icon so the repo has one complete set."))
    for nm, inner in NEW.items():
        sp = write(d / f"icon-{nm}-v1.svg", wrap(inner)); render(sp, 512); names.append(nm)
        for ext in ("svg", "png"):
            MANIFEST.append(dict(id=f"icon-{nm}-v1", file=f"UI/Icons/icon-{nm}-v1.{ext}", category="icon", view="flat", tags=["icon", nm], format=ext, width=512, height=512, status="Ready", notes=""))
    return names

if __name__ == "__main__":
    n = build(); save_manifest(); print(len(n), "icons")
