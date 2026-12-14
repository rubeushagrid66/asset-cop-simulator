from lib import *
from buildings import star

def wheel(cx, cy, r=70):
    return circ(cx, cy, r, P["ink"]) + circ(cx, cy, r * 0.5, P["paper"]) + circ(cx, cy, r * 0.14, P["ink"], k=False)

def bar_lights(x, y, w=190):
    return rect(x, y, w, 36, P["paper"], 12) + rect(x + 8, y + 4, w / 2 - 12, 28, P["red"], 8, extra='stroke-width="3"') + rect(x + w / 2 + 4, y + 4, w / 2 - 12, 28, P["sky"], 8, extra='stroke-width="3"')

def car(kind="car"):
    b = [ground_shadow(512, 800, 400)]
    if kind == "suv":
        b.append(rect(110, 420, 800, 280, P["navy"], 60)); b.append(path("M230 420 Q250 270 400 262 H700 Q800 270 830 420 Z", P["navy"]))
        top = 262
    else:
        b.append(rect(100, 460, 820, 230, P["white"], 70)); b.append(path("M260 460 Q290 300 420 292 H640 Q730 300 780 460 Z", P["white"]))
        top = 292
    b.append(rect(100, 600, 820, 90, P["navy"], 40) if kind == "car" else rect(110, 620, 800, 80, P["white"], 40))
    b.append(path(f"M300 450 Q320 {top+30} 430 {top+24} H500 V450 Z", "#BFE3FF")); b.append(path(f"M530 450 V{top+24} H640 Q700 {top+30} 730 450 Z", "#BFE3FF"))
    b.append(bar_lights(420, top - 40, 180))
    b.append(star(512 if False else 470, 560, 40)); b.append(rect(420, 520, 100, 18, P["goldS"], 4, extra='stroke-width="3"') if False else "")
    b.append(rect(860, 520, 56, 40, P["goldS"], 12)); b.append(rect(104, 530, 40, 36, P["red"], 10))
    b.append(wheel(280, 700)); b.append(wheel(740, 700))
    b.append(line("M520 470 V690", P["ink"], 5))
    return "".join(b)

def bike():
    b = [ground_shadow(512, 800, 360)]
    b.append(wheel(260, 690, 130)); b.append(wheel(770, 690, 130))
    b.append(line("M260 690 L420 470 L640 470 L770 690 M420 470 L500 690 L260 690 M640 470 L560 690 L500 690", P["navy"], 26))
    b.append(line("M260 690 L420 470 L640 470 L770 690", P["ink"], 6) if False else "")
    b.append(rect(380, 430, 130, 40, P["ink"], 18)); b.append(line("M640 470 L660 380 M620 380 H700", P["ink"], 18))
    b.append(circ(500, 690, 28, P["gold"])); b.append(rect(560, 620, 150, 36, P["white"], 12) if False else "")
    b.append(rect(560, 420, 90, 90, P["sky"], 18)); b.append(star(605, 468, 28))
    b.append(circ(660, 380, 26, P["goldS"]))
    return "".join(b)

def scooter():
    b = [ground_shadow(512, 800, 330)]
    b.append(wheel(260, 690, 100)); b.append(wheel(770, 690, 100))
    b.append(rect(250, 600, 520, 60, P["sky"], 24)); b.append(path("M700 600 L730 330 H770 L760 600 Z", P["navy"])); b.append(line("M690 330 H830", P["ink"], 22))
    b.append(rect(300, 560, 340, 36, P["navy"], 12)); b.append(path("M280 560 L240 440 H430 L470 560 Z", P["navy"])); b.append(circ(330, 520, 30, P["gold"]))
    b.append(rect(370, 470, 70, 40, P["red"], 10, extra='stroke-width="4"'))
    b.append(circ(850, 330, 24, P["goldS"]))
    return "".join(b)

def boat():
    b = [ground_shadow(512, 900, 380, 18)]
    b.append(path("M90 560 H900 L820 740 H210 Z", P["navy"])); b.append(path("M90 560 H900 L880 610 H108 Z", P["white"]))
    b.append(path("M330 560 V420 Q330 360 400 360 H590 Q640 360 660 420 L690 560 Z", P["chalk"])); b.append(rect(380, 400, 120, 90, "#BFE3FF", 14)); b.append(rect(530, 400, 100, 90, "#BFE3FF", 14))
    b.append(bar_lights(420, 318, 150)); b.append(line("M600 360 V280 M600 280 H660", P["ink"], 8)); b.append(star(260, 640, 36))
    b.append(path("M-0 745 q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 V790 H0 Z", "#60A5FA", k=False, extra='opacity="0.9"'))
    return "".join(b)

def heli():
    b = [ground_shadow(512, 860, 300, 16)]
    b.append(rect(130, 810, 740, 24, P["ink"], 12, k=False)); b.append(line("M330 740 V810 M660 740 V810", P["ink"], 14))
    b.append(path("M230 520 Q230 360 420 340 H600 Q760 350 770 520 Q770 700 580 710 H400 Q230 700 230 520 Z", P["navy"]))
    b.append(path("M600 380 Q730 390 740 520 H600 Z", "#BFE3FF")); b.append(rect(300, 520, 160, 60, P["white"], 14)); b.append(star(380, 550, 24))
    b.append(path("M230 500 L40 460 L40 540 L230 580 Z", P["navy"])); b.append(circ(40, 500, 50, P["goldS"]) if False else "")
    b.append(rect(480, 290, 40, 60, P["ink"], 8)); b.append(rect(120, 270, 790, 22, P["paper"], 11)); b.append(circ(500, 280, 14, P["gold"]))
    b.append(bar_lights(440, 330, 140) if False else circ(380, 360, 18, P["red"]))
    return "".join(b)

VEH = {"Patrol Bike": ("patrol-bike", bike), "Scooter": ("scooter", scooter), "Patrol Car": ("patrol-car", lambda: car("car")),
       "SUV Interceptor": ("suv-interceptor", lambda: car("suv")), "Patrol Boat": ("patrol-boat", boat), "Helicopter": ("helicopter", heli)}

def three_quarter(fn):
    inner = fn()
    face = (path("M905 360 L990 400 V740 L905 760 Z", "#9AA8C1") + circ(944, 640, 20, P["goldS"]) + rect(920, 520, 56, 70, P["navy"], 8))
    return (f'<g transform="translate(40 40) scale(0.88) skewY(-4)">{inner}</g>')

def build():
    for folder, (sl, fn) in VEH.items():
        asset(f"Vehicle/{folder}", f"{sl}-side-v1", 1024, 1024, fn(), "vehicle", "side", ["vehicle", sl])
        # three-quarter: rotate-ish pseudo-perspective via skew + foreshortened nose face
        inner = fn()
        tq = (f'<g transform="translate(110 70) scale(0.82 0.9) skewY(-5)">{inner}</g>'
              + path("M905 380 L1000 440 V760 L905 800 Z", "#7B8CA8", extra='transform="translate(-20 -10)"')
              + rect(932, 560, 44, 40, P["goldS"], 10) + rect(932, 650, 44, 30, P["paper"], 8))
        asset(f"Vehicle/{folder}", f"{sl}-three-quarter-v1", 1024, 1024, tq, "vehicle", "three-quarter", ["vehicle", sl])

if __name__ == "__main__":
    build(); save_manifest()
