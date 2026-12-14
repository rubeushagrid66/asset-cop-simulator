from lib import *
from vehicles import VEH

def shade(c, f):
    c = c.lstrip("#"); r, g, b = (int(c[i:i+2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

def front_face(body, top=292, glass=True):
    """Foreshortened nose: parallelogram going back from the front bumper at x~920."""
    dk = shade(body, 0.82)
    b = [path("M905 470 L985 500 V705 L905 695 Z", dk)]
    if glass: b.append(path(f"M918 492 L972 512 V560 L918 548 Z", "#9CCBEF"))
    b.append(rect(922, 590, 50, 14, P["ink"], 5)); b.append(rect(922, 612, 50, 14, P["ink"], 5))      # grille
    b.append(circ(932, 560 + 0, 0.1, P["ink"], k=False))
    b.append(circ(930, 650, 15, P["goldS"])); b.append(circ(970, 662, 14, P["goldS"]))                  # headlights
    b.append(rect(905, 688, 86, 24, P["ink"], 8))                                                        # bumper
    return "".join(b)

def tq(folder, sl, fn, body=None):
    inner = fn()
    if body:
        ns = f'<g transform="translate(36 60) scale(0.84 0.93) skewY(-5)">{inner}</g>'
        out = ns + f'<g transform="translate(-14 52)">{front_face(body)}</g>'
    else:
        out = f'<g transform="translate(60 54) scale(0.9 0.94) skewY(-6)">{inner}</g>'
    asset(f"Vehicle/{folder}", f"{sl}-three-quarter-v2", 1024, 1024, out, "vehicle", "three-quarter", ["vehicle", sl, "v2"])

def build():
    bodies = {}  # nose-face experiment looked detached; angled side view only
    for folder, (sl, fn) in VEH.items():
        tq(folder, sl, fn, bodies.get(folder))

if __name__ == "__main__":
    build(); save_manifest()
