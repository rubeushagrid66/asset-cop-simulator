from lib import *
from ui import icon_inner, rank_badge, RANKS, MISSIONS
import re, html

CSS = """
:root{--chalk:#F4F6F9;--paper:#E2E8F0;--navy:#1E3A8A;--sky:#3B82F6;--gold:#F59E0B;--red:#EF4444;--green:#10B981;--ink:#141E30;--gold-soft:#FCD34D;--green-soft:#34D399;--red-dark:#B91C1C;--green-dark:#047857;--cream:#FEF3C7;
--s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--f-display:'Fredoka','Arial Rounded MT Bold','Trebuchet MS',system-ui,sans-serif;--f-body:'Nunito','Gotham',system-ui,sans-serif}
*{box-sizing:border-box;margin:0}body{background:#cfd8e6;font-family:var(--f-body);color:var(--ink);padding:24px;display:flex;flex-direction:column;gap:24px;align-items:flex-start}
h1{font:700 22px var(--f-display)}.cap{font:700 13px var(--f-body);color:#334155;max-width:1280px}
.row{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap}
.frame{position:relative;overflow:hidden;border:3px solid var(--ink);border-radius:18px;background:linear-gradient(#9ED2FF 0 45%,#7FD6A5 45% 100%)}
.land{width:1280px;height:720px}.port{width:390px;height:844px}
.road{position:absolute;background:#475569;left:-5%;right:-5%;height:16%;top:56%;transform:rotate(-2deg)}.road:after{content:"";position:absolute;left:0;right:0;top:46%;height:8%;background:repeating-linear-gradient(90deg,var(--gold-soft) 0 60px,transparent 60px 110px)}
.port .road{top:62%;height:12%}
.hud{position:absolute}
svg.i{display:block}
.pill{display:flex;align-items:center;gap:var(--s2);background:var(--chalk);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink);border-radius:22px 18px 24px 16px;padding:6px 12px;font:600 18px var(--f-display)}
.btn{white-space:nowrap;display:inline-flex;align-items:center;justify-content:center;gap:var(--s2);border:3px solid var(--ink);box-shadow:0 5px 0 var(--ink);border-radius:20px 16px 22px 14px;padding:10px 20px;font:600 20px var(--f-display);color:var(--ink);background:var(--chalk);position:relative;cursor:pointer;min-height:44px}
.btn.gold{background:var(--gold)}.btn.sky{background:var(--sky)}.btn.green{background:var(--green)}.btn.red{background:var(--red-dark);color:#fff}.btn.navy{background:var(--navy);color:#fff}
.btn.press{transform:translateY(5px);box-shadow:none}.btn.dis{background:var(--paper);color:#475569;box-shadow:0 3px 0 #94A3B8;border-color:#64748B}
.btn.round{width:52px;height:52px;padding:0;border-radius:50%}
.badge{position:absolute;top:-8px;right:-8px;min-width:22px;height:22px;border-radius:11px;background:var(--red-dark);color:#fff;border:2px solid var(--ink);font:700 12px var(--f-body);display:flex;align-items:center;justify-content:center;padding:0 5px}
.tile{background:var(--chalk);border:3px solid var(--ink);box-shadow:0 5px 0 var(--ink);border-radius:26px 20px 28px 22px;padding:var(--s3);transform:rotate(-1deg)}.tile:nth-child(even){transform:rotate(1deg)}
.panel{background:var(--chalk);border:3px solid var(--ink);box-shadow:0 5px 0 var(--ink);border-radius:28px 22px 30px 24px;overflow:hidden}
.panel>header{background:var(--navy);color:#fff;font:600 24px var(--f-display);padding:var(--s3) var(--s4);display:flex;justify-content:space-between;align-items:center}
.panel .body{padding:var(--s4);display:flex;gap:var(--s3);flex-wrap:wrap}
.dim{position:absolute;inset:0;background:rgba(20,30,48,.55)}
.bar{height:16px;border:3px solid var(--ink);border-radius:10px;background:var(--paper);overflow:hidden}.bar>i{display:block;height:100%;background:var(--sky)}
.t12{font:700 12px var(--f-body)}.t14{font:700 14px var(--f-body)}.d18{font:600 18px var(--f-display)}.d24{font:600 24px var(--f-display)}
.tag{border:2px solid var(--ink);border-radius:12px;padding:2px 10px;font:700 12px var(--f-body);background:var(--gold-soft)}
.states{display:flex;gap:16px;align-items:center;padding:16px;background:var(--chalk);border:3px solid var(--ink);border-radius:18px}
.k{stroke:#141E30;stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.n{stroke:none}
.cov{font:700 13px var(--f-body);color:#fff;background:var(--ink);border-radius:8px;padding:4px 8px;position:absolute;left:8px;bottom:8px;z-index:50}
"""

def ico(name, size=28):
    return f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 48 48">{icon_inner(name)}</svg>'

def rank_icon(i, size=44):
    return f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 512 512"><g class="k" style="stroke-width:12">{rank_badge(i, RANKS[i][2]).replace(P["ink"], "#141E30")}</g></svg>'

def btn(label, color="gold", icon=None, state="", badge=None, size=22, extra=""):
    ic = ico(icon, size + 6) if icon else ""
    b = f'<span class="badge">{badge}</span>' if badge else ""
    return f'<button class="btn {color} {state}" data-hud {extra}>{ic}<span>{label}</span>{b}</button>' if label else f'<button class="btn round {color} {state}" aria-label="{icon}" data-hud {extra}>{ico(icon, 30)}{b}</button>'

def hud_base(layout, mission=True, cta=("Accept mission", "gold", "radio"), profile=True, extra=""):
    land = layout == "land"
    prof = f"""<div class="hud pill" data-hud style="left:{'96px' if land else '12px'};top:{'10px' if land else '58px'};flex-direction:row;gap:8px;padding:6px 12px 6px 8px">{rank_icon(3,40)}
      <div style="display:flex;flex-direction:column;gap:2px;width:{'120px' if land else '104px'}"><span class="d18" style="font-size:15px;line-height:1">Sergeant</span><div class="bar" style="height:12px;border-width:2px"><i style="width:62%"></i></div><span class="t12">480 / 700 XP</span></div></div>""" if profile else ""
    coins = f'<div class="hud pill" data-hud style="right:12px;top:{"10px" if land else "58px"}">{ico("coin",26)}<span>1,240</span></div>'
    col = f"""<div class="hud" style="right:12px;top:{'62px' if land else '184px'};display:flex;flex-direction:column;gap:12px">{btn('', 'chalk','shop')}{btn('','chalk','garage',badge='1')}{btn('','chalk','daily',badge='!')}{btn('','chalk','settings')}</div>"""
    mis = f"""<div class="hud pill" data-hud style="left:50%;transform:translateX(-50%);top:{'10px' if land else '128px'};padding:6px 14px;{'' if land else 'width:calc(100% - 24px);justify-content:center;white-space:nowrap'}">{ico('pin',26)}<span style="font-size:16px">Catch the Burglar</span><span class="tag">0:42</span></div>""" if mission else ""
    c = ""
    if cta:
        c = f'<div class="hud" style="left:50%;transform:translateX(-50%);bottom:{"16px" if land else "170px"}">{btn(cta[0], cta[1], cta[2], size=24)}</div>'
    return prof + coins + col + mis + c + extra

def frame(layout, inner, cov=True, name=""):
    cls = "land" if layout == "land" else "port"
    return f'<div class="frame {cls}"><div class="road"></div>{inner}{"<div class=cov></div>" if cov else ""}</div>'

SCRIPT = """<script>
document.querySelectorAll('.frame').forEach(f=>{const c=f.querySelector('.cov');if(!c)return;if(f.querySelector('.dim')){c.textContent='Modal open: HUD hidden behind dim';return}
const fr=f.getBoundingClientRect();let a=0;f.querySelectorAll('[data-hud]').forEach(e=>{const r=e.getBoundingClientRect();a+=r.width*r.height});
c.textContent='HUD coverage '+(100*a/(fr.width*fr.height)).toFixed(1)+'% (gate: <=16% landscape)'});
</script>"""

def page(title, caption, frames_html, extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cop Simulator | {title}</title><style>{CSS}</style></head><body>
<h1>Cop Simulator | {title}</h1><p class="cap">{caption} Tokens exact from CLAUDE_BRIEF.md. English only. Icons are inline drawn SVG (no glyphs, no emoji). &copy; Copyright 2026 by Enzi Studio</p>
{frames_html}{extra}{SCRIPT}</body></html>"""

def states_strip(items=None):
    items = items or [("Accept", "gold", "accept", ""), ("Pressed", "gold", "accept", "press"), ("Disabled", "gold", "lock", "dis"), ("Badge", "sky", "bell", ""), ("Go", "green", "enter", ""), ("Stop", "red", "decline", "")]
    return '<div class="states">' + "".join(btn(l, c, i, s, badge="3" if l == "Badge" else None) for l, c, i, s in items) + "</div>"

def modal(layout, title, body, w=None):
    land = layout == "land"
    w = w or ("820px" if land else "calc(100% - 24px)")
    pos = "left:50%;top:50%;transform:translate(-50%,-50%)"
    return f'<div class="dim"></div><div class="panel hud" style="{pos};width:{w};max-height:{"660px" if land else "780px"}"><header><span>{title}</span>{btn("","red","decline")}</header><div class="body">{body}</div></div>'

def mission_card(nm, a, b, c, st=""):
    hdr = {P["red"]: "var(--red-dark)", P["navy"]: "var(--navy)"}.get(c, None)
    col = {P["red"]: "red", P["sky"]: "sky", P["gold"]: "gold", P["green"]: "green", P["navy"]: "navy"}[c]
    return f'<div class="tile" style="width:228px;display:flex;flex-direction:column;gap:8px;align-items:center"><div class="btn {col}" style="width:100%;font-size:17px;min-height:38px;box-shadow:none">{nm}</div><div style="display:flex;gap:8px">{ico(a if a!="weather" else "bell",72)}{ico(b if b!="weather" else "bell",52)}</div><div style="display:flex;gap:8px;align-items:center"><span class="tag">{ico("coin",16)}</span><span class="d18">60</span><span class="tag">{ico("xp",16)}</span><span class="d18">20</span></div></div>'

def build():
    out = ROOT / "UI" / "Mockups"
    boards = {}
    # 1 HUD
    boards["hud"] = ("HUD", "Idle HUD, active mission and states. Centre 60% empty; one contextual CTA; compass removed; XP numbers sit under the bar.",
        '<div class="row">' + frame("land", hud_base("land", cta=None)) + frame("port", hud_base("port", cta=None)) + "</div><div class='row'>" +
        frame("land", hud_base("land", cta=("Start patrol", "gold", "siren"))) + frame("port", hud_base("port", cta=("Accept mission", "gold", "radio"))) + "</div>" + states_strip())
    # 2 Dispatch
    cards = "".join(mission_card(*m) for m in MISSIONS[:3])
    boards["dispatch"] = ("Dispatch", "Radio dispatch offers 3 mission cards; pictures first, one short title, reward and time bonus icons. Timer is a speed bonus, never a fail.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Dispatch: pick a mission", cards + btn("New offers", "sky", "radio"))) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Dispatch", "".join(mission_card(*m) for m in MISSIONS[3:5]))) + "</div>" + states_strip())
    # 3 Shop
    shop_items = [("Cap: Gold star", "costume", "250"), ("Siren: Yelp", "yelp", "120"), ("Siren: Horn", "horn", "80"), ("Badge: Star", "star-badge", "150"), ("Coin pack", "coin-pack", "R$ 49"), ("Season pass", "season-pass", "Free")]
    sh = "".join(f'<div class="tile" style="width:150px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px">{ico(i,64)}<span class="t14">{n}</span>{btn(p, "gold", "coin" if "R$" not in p and p!="Free" else None, size=14)}</div>' for n, i, p in shop_items)
    sh_p = "".join(f'<div class="tile" style="width:150px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px">{ico(i,64)}<span class="t14">{n}</span>{btn(p, "gold", None, size=14)}</div>' for n, i, p in shop_items[:4])
    boards["shop"] = ("Shop", "Cosmetics sink. No pay-to-win: ranks, districts, base vehicles and missions stay free. Existing gamepasses/products are not redrawn here.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Shop", sh)) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Shop", sh_p)) + "</div>" + states_strip())
    # 4 Garage
    gv = "".join(f'<div class="tile" style="width:150px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px">{ico(i,64)}<span class="t14">{n}</span>{btn("Drive" if o else "Rank " + r, "green" if o else "chalk", "enter" if o else "lock", "" if o else "dis", size=14)}</div>' for n, i, o, r in [("Patrol Bike", "bike", 1, ""), ("Scooter", "scooter", 1, ""), ("Patrol Car", "patrol-car", 0, "3"), ("Boat", "boat", 0, "5"), ("Helicopter", "helicopter", 0, "7"), ("SUV", "patrol-car", 0, "6")])
    boards["garage"] = ("Garage", "Six vehicles, owned vs locked. Locked tiles show a drawn padlock + needed rank, never a dead button.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Garage", gv)) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Garage", gv)) + "</div>" + states_strip())
    # 5 Daily
    days = "".join(f'<div class="tile" style="width:{"104px" if True else ""};text-align:center;{"background:var(--gold-soft)" if d==3 else ("background:var(--green-soft)" if d<3 else "")}"><div class="t14">Day {d}</div>{ico(ic,48)}<div class="d18">{a}</div>{ico("accept",22) if d<3 else ""}</div>' for d,(ic,a) in enumerate([("coin","50"),("coin","75"),("xp","40"),("coin","100"),("costume",""),("coin","150"),("star-badge","Big")],1))
    boards["daily"] = ("Daily", "7-day login calendar. Missing a day never resets; today's tile glows gold-soft; claimed tiles show a drawn tick.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Daily rewards", days + btn("Claim day 3", "gold", "accept"))) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Daily rewards", days + btn("Claim day 3", "gold", "accept"))) + "</div>" + states_strip())
    # 6 Radio
    qw = "".join(btn(t, "chalk", i, size=14) for t, i in [("Help!", "backup"), ("Follow me", "route"), ("On my way", "patrol-car"), ("Thank you", "heart"), ("Good job", "star-badge"), ("Wait here", "stop")])
    boards["radio"] = ("Radio", "Quick Words presets (Roblox filtered chat stays separate; voice OFF) + Backup button. Team free chat shows only during team quests, server-filtered.",
        '<div class="row">' + frame("land", hud_base("land", cta=None) + '<div class="hud panel" style="right:84px;bottom:16px;width:380px"><header style="font-size:18px">Quick words</header><div class="body">' + qw + '</div></div>' + f'<div class="hud" style="right:12px;bottom:16px">{btn("", "red", "backup")}</div>') + frame("port", hud_base("port", cta=None) + '<div class="hud panel" style="left:12px;right:12px;bottom:20px"><header style="font-size:18px">Quick words</header><div class="body" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:12px">' + qw + '</div></div>') + "</div>" + states_strip())
    # 7 Ranks
    rk = "".join(f'<div class="tile" style="width:{"170px"};text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px">{rank_icon(i,72)}<span class="d18">{n}</span><span class="t12">{xp:,} XP</span></div>' for i, (n, xp, c, _) in enumerate(RANKS))
    boards["ranks"] = ("Ranks", "Eight ranks with distinct costume silhouettes (see Character/). Rank-up uses a short banner, not a full-screen block.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Ranks", rk)) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Ranks", rk)) + "</div>" + states_strip())
    # 8 Onboarding
    steps = [("Welcome, Officer!", "star-badge"), ("Radio dispatch", "radio"), ("Follow the pin", "pin"), ("Earn coins and XP", "coin"), ("Rank up!", "rank")]
    ob = "".join(f'<div class="tile" style="width:{"150px"};text-align:center">{ico(i,72)}<div class="d18" style="margin-top:6px">{n}</div></div>' for n, i in steps)
    boards["onboarding"] = ("Onboarding", "First 60 seconds: five picture-first steps, one 6-word sentence each. Enzi and Mia wave on step 1. Balloon Rescue is the guided first mission.",
        '<div class="row">' + frame("land", hud_base("land", cta=None, mission=False) + modal("land", "Welcome to the city", ob + btn("Let's go", "gold", "enter"))) + frame("port", hud_base("port", cta=None, mission=False) + modal("port", "Welcome", ob + btn("Let's go", "gold", "enter"))) + "</div>" + states_strip())
    for k, (t, cap, body) in boards.items():
        (out / f"mockup-{k}-v1.html").write_text(page(t, cap, body))
        for ext in ("html",):
            MANIFEST.append(dict(id=f"mockup-{k}-v1", file=f"UI/Mockups/mockup-{k}-v1.html", category="mockup", view="board", tags=["mockup", k, "landscape-1280x720", "portrait-390x844"], format=ext, width=1280, height=720, status="Ready", notes="Single self-contained file; shows normal/press/disabled/badge/panel-open states; HUD coverage printed live in each frame."))
        # dispatch/shop etc each also folder copy
        dest = {"hud": "Mockups", "dispatch": "Dispatch", "shop": "Shop", "garage": "Garage", "daily": "Daily", "radio": "Radio", "ranks": "Ranks", "onboarding": "Onboarding"}[k]
        if dest != "Mockups":
            (ROOT / "UI" / dest / f"mockup-{k}-v1.html").write_text(page(t, cap, body))
            MANIFEST.append(dict(id=f"mockup-{k}-v1@{dest}", file=f"UI/{dest}/mockup-{k}-v1.html", category="mockup", view="board", tags=["mockup", k], format="html", width=1280, height=720, status="Ready", notes="Copy of the board in UI/Mockups."))

if __name__ == "__main__":
    build(); save_manifest()
