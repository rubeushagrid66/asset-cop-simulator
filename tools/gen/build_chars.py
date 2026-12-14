from chars import *
import re

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def scaled(body, s):
    if s == 1: return body
    return f'<g transform="translate(512 962) scale({s}) translate(-512 -962)">{body}</g>'

def portrait_svg(body_fn):
    body = body_fn()
    clip = f'<clipPath id="pc"><circle cx="512" cy="330" r="250"/></clipPath>'
    return (clip + circ(512, 330, 250, P["paper"], k=False) + f'<g clip-path="url(#pc)">{body}</g>' +
            f'<circle cx="512" cy="330" r="250" fill="none" stroke="{P["ink"]}" stroke-width="10"/>')

def dog(happy=False):
    b = [ground_shadow(512, 900, 300)]
    b.append(path("M760 640 Q860 560 830 480 Q780 520 740 580 Z", "#D6A25E"))  # tail
    b.append(rect(300, 560, 110, 300, "#D6A25E", 40)); b.append(rect(430, 580, 110, 280, "#D6A25E", 40))
    b.append(rect(600, 580, 110, 280, "#D6A25E", 40)); b.append(rect(480, 560, 110, 300, "#E8BE7F", 40))
    b.append(ell(540, 560, 270, 170, "#E8BE7F"))
    b.append(path("M370 450 Q540 400 700 470 L700 640 Q540 690 370 640 Z", P["navy"]))
    b.append(rect(370, 540, 330, 26, P["goldS"], 0, k=False)); b.append(line("M370 540 H700 M370 566 H700", P["ink"], 4))
    b.append(path("M520 470 l14 28 31 4 -23 21 6 31 -28 -15 -28 15 6 -31 -23 -21 31 -4 z", P["gold"]))
    b.append(ell(300, 400, 190, 170, "#E8BE7F"))
    b.append(path("M170 300 Q120 360 160 470 Q220 440 230 340 Z", "#B07A3A")); b.append(path("M430 300 Q480 360 440 470 Q380 440 370 340 Z", "#B07A3A"))
    b.append(ell(240, 460, 110, 80, P["paper"])); b.append(ell(200, 440, 30, 22, P["ink"], k=False))
    b.append(ell(250, 360, 20, 26, P["ink"], k=False) if not happy else line("M225 366 Q250 336 275 366", P["ink"], 8))
    b.append(ell(350, 360, 20, 26, P["ink"], k=False) if not happy else line("M325 366 Q350 336 375 366", P["ink"], 8))
    b.append(path("M230 500 Q250 560 290 500 Z", P["red"]))
    b.append(path("M212 258 L300 232 L388 258 L388 290 L212 290 Z", P["navy"]) if False else "")
    return "".join(b)

def kids():
    specs = [dict(skin=SKIN["brown"], hair=HAIRC["black"], hairstyle="curly", cap=False, vest=False, shirt=P["goldS"], sleeve=P["goldS"], pants=P["navy"], collar=False),
             dict(skin=SKIN["light"], hair=HAIRC["red"], hairstyle="ponytail", cap=False, vest=False, shirt=P["greenS"], sleeve=P["greenS"], pants=P["sky"], collar=False),
             dict(skin=SKIN["tan"], hair=HAIRC["black"], hairstyle="short", cap=False, vest=False, shirt=P["sky"], sleeve=P["sky"], pants=P["redD"], collar=False)]
    return specs

def peds():
    return [dict(skin=SKIN["tan"], hair=HAIRC["brown"], hairstyle="short", cap=False, vest=False, shirt="#FB923C", sleeve="#FB923C", pants="#475569", collar=False),
            dict(skin=SKIN["deep"], hair=HAIRC["black"], hairstyle="long", cap=False, vest=False, shirt=P["white"], sleeve=P["white"], pants=P["green"], collar=False),
            dict(skin=SKIN["pale"], hair=HAIRC["grey"], hairstyle="short", cap=False, vest=False, shirt="#0EA5E9", sleeve="#0EA5E9", pants="#1F2937", collar=False, glasses=True),
            dict(skin=SKIN["brown"], hair=HAIRC["black"], hairstyle="bun", cap=False, vest=False, shirt=P["redD"], sleeve=P["redD"], pants=P["ink"], collar=False)]

def lineup(specs, scales=None):
    n = len(specs); step = 1024 / n; out = []
    for i, o in enumerate(specs):
        k = (scales[i] if scales else 1) * (0.9 if n > 2 else 1) * (3 / max(3, n)) ** 0.2
        k = min(k, 0.34 * (n * 1.0) if n > 3 else k)
        s = 1.0 / n * 1.0
        sc = min(0.9, (1024 / n) / 395)
        out.append(f'<g transform="translate({step*i + step/2 - 512*sc} {1024-962*sc - 40}) scale({sc})">{person(o)}</g>')
    return "".join(out)

def build():
    # ranks
    for i, rn in enumerate(RANK_NAMES):
        folder = f"Character/{RANK_DIR[i]}"
        kw = dict(skin=RANK_SKIN[i], hairstyle=RANK_HAIR[i][0], hair=RANK_HAIR[i][1])
        nm = slug(rn)
        for view, happy in (("full", False), ("happy", True)):
            asset(folder, f"officer-{nm}-{view}-v1", 1024, 1024, officer(i, happy, **kw), "character", view, ["officer", "rank", nm])
        asset(folder, f"officer-{nm}-portrait-v1", 512, 512, portrait_svg(lambda: officer(i, False, **kw)), "character", "portrait", ["officer", "rank", nm],
              vb="232 40 560 560", size=512)
    # named civilians
    for name, o in civilians().items():
        o = dict(o); sc = o.pop("scale", 1.0); nm = slug(name)
        folder = f"Character/{name}"
        tags = ["npc", nm] + (["mandatory"] if name in ("Enzi", "Mia") else [])
        for view, happy in (("full", False), ("happy", True)):
            if name == "Officer Pip":
                body = scaled(officer(1, happy, skin=o["skin"], hair=o["hair"], hairstyle=o["hairstyle"]), sc)
            else:
                body = scaled(person(dict(o, happy=happy)), sc)
            asset(folder, f"{nm}-{view}-v1", 1024, 1024, body, "character", view, tags)
        if name == "Officer Pip":
            pb = lambda: officer(1, False, skin=o["skin"], hair=o["hair"], hairstyle=o["hairstyle"])
        else:
            pb = lambda o=o: person(dict(o))
        asset(folder, f"{nm}-portrait-v1", 512, 512, portrait_svg(pb), "character", "portrait", tags, vb="232 40 560 560", size=512)
    # Biscuit
    f = "Character/Biscuit K9"
    asset(f, "biscuit-k9-full-v1", 1024, 1024, dog(False), "character", "full", ["npc", "dog", "k9"])
    asset(f, "biscuit-k9-happy-v1", 1024, 1024, dog(True), "character", "happy", ["npc", "dog", "k9"])
    asset(f, "biscuit-k9-portrait-v1", 512, 512, portrait_svg(lambda: f'<g transform="translate(130 -20) scale(1.0)">{dog(True)}</g>'), "character", "portrait", ["npc", "dog", "k9"], vb="232 40 560 560", size=512)
    # groups
    for folder, name, specs in (("Character/School Kids", "school-kids", kids()), ("Character/Pedestrians", "pedestrians", peds())):
        asset(folder, f"{name}-full-v1", 1024, 1024, lineup(specs), "character", "full", ["npc", "group"])
        happy = [dict(s, happy=True) for s in specs]
        asset(folder, f"{name}-happy-v1", 1024, 1024, lineup(happy), "character", "happy", ["npc", "group"])
        asset(folder, f"{name}-portrait-v1", 512, 512, portrait_svg(lambda s=specs[0]: person(s)), "character", "portrait", ["npc", "group"], vb="232 40 560 560", size=512)

if __name__ == "__main__":
    build(); save_manifest()
