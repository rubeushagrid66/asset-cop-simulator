from lib import *
from chars import officer, civilians, person
from ui import icon_inner, rank_badge, RANKS
import re
def wrap(name, w, h, body, cat, tags, notes):
    sp = write(ROOT/"Reference"/f"{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>.k{{stroke:{P["ink"]};stroke-width:4;stroke-linejoin:round;stroke-linecap:round}}.n{{stroke:none}}</style>{body}</svg>'); render(sp, w)
    for e in ("svg","png"): MANIFEST.append(dict(id=name,file=f"Reference/{name}.{e}",category="reference",view="board",tags=tags,format=e,width=w,height=h,status="Ready",notes=notes))
def inner(fn):
    return fn() if callable(fn) else fn
def txt(x,y,t,s=40,c=None,a="middle"): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="DejaVu Sans, Arial" font-weight="700" font-size="{s}" fill="{c or P["ink"]}">{t}</text>'
def build():
    # character lineup: 8 ranks + Enzi + Mia
    b=[rect(0,0,2048,1024,P["chalk"],0,extra='style="stroke:none"'), txt(1024,80,"Character lineup: 8 ranks, Enzi and Mia",54)]
    for i in range(8):
        b.append(f'<g transform="translate({30+i*250} 150) scale(0.24)">{officer(i,False)}</g>'); b.append(txt(30+i*250+120,640,RANKS[i][0],30))
    cv=civilians()
    for j,n in enumerate(["Enzi","Mia"]):
        b.append(f'<g transform="translate({600+j*450} 660) scale(0.3)">{person(dict(cv[n],happy=True))}</g>'); b.append(txt(740+j*450,1000,n,34))
    wrap("reference-character-lineup-v1",2048,1024,"".join(b),"reference",["lineup","characters"],"Scale check: all officers share a head-to-body ratio; Enzi and Mia stand at the same height as Sergeant.")
    # building lineup
    b=[rect(0,0,2048,1024,"#BFE3FF",0,extra='style="stroke:none"'), rect(0,780,2048,244,P["green_soft"] if "green_soft" in P else P["greenS"],0,extra='style="stroke:none"'), txt(1024,70,"Building lineup",54)]
    import glob
    fs=sorted(glob.glob(str(ROOT/"Building/*/*-front-v1.svg")))[:12]
    for i,f in enumerate(fs):
        t=open(f).read(); t=re.sub(r"^<svg[^>]*>","",t); t=re.sub(r"</svg>\s*$","",t); t=re.sub(r"<style>.*?</style>","",t,flags=re.S)
        x=20+(i%6)*335; y=130+(i//6)*420
        b.append(f'<g transform="translate({x} {y}) scale(0.31)">{t}</g>'); 
    wrap("reference-building-lineup-v1",2048,1024,"".join(b),"reference",["lineup","buildings"],"Front views of 12 buildings at one scale.")
    # colour script
    cols=[("chalk",P["chalk"]),("paper",P["paper"]),("navy",P["navy"]),("sky",P["sky"]),("gold",P["gold"]),("red",P["red"]),("green",P["green"]),("ink",P["ink"]),("gold-soft",P["goldS"]),("green-soft",P["greenS"]),("red-dark",P["redD"]),("green-dark","#047857"),("cream","#FEF3C7")]
    b=[rect(0,0,2048,1024,P["white"],0,extra='style="stroke:none"'),txt(1024,80,"Colour script: day, dusk, night, rain",54)]
    for i,(n,c) in enumerate(cols):
        x=40+(i%7)*290; y=130+(i//7)*210
        b.append(rect(x,y,260,150,c,24)); b.append(txt(x+130,y+190,f"{n} {c}",24))
    moods=[("Day","#9ED2FF","#7FD6A5"),("Dusk","#F59E0B","#B45309"),("Night","#1E3A8A","#141E30"),("Rain","#64748B","#334155")]
    for i,(n,a,c) in enumerate(moods):
        x=40+i*500; y=570
        b.append(f'<defs><linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'); b.append(f'<rect x="{x}" y="{y}" width="460" height="340" rx="28" fill="url(#g{i})" class="k"/>'); b.append(txt(x+230,y+380,n,34))
    wrap("reference-colour-script-v1",2048,1024,"".join(b),"reference",["colour","palette"],"Exact brief tokens plus four time-of-day gradients (backdrops only; never on TextLabel/TextButton).")
    # key art
    b=[f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED2FF"/><stop offset="1" stop-color="#FEF3C7"/></linearGradient></defs><rect width="2048" height="1152" fill="url(#sk)"/>',rect(0,820,2048,332,P["greenS"],0,extra='style="stroke:none"'),rect(-20,860,2100,170,"#475569",0)]
    b.append(f'<path d="M0 940 H2048" stroke="{P["goldS"]}" stroke-width="12" stroke-dasharray="90 70"/>')
    for i,f in enumerate(sorted(glob.glob(str(ROOT/"Building/*/*-front-v1.svg")))[:5]):
        t=open(f).read(); t=re.sub(r"^<svg[^>]*>","",t); t=re.sub(r"</svg>\s*$","",t); t=re.sub(r"<style>.*?</style>","",t,flags=re.S)
        b.append(f'<g transform="translate({40+i*400} 260) scale(0.4)">{t}</g>')
    b.append(f'<g transform="translate(300 560) scale(0.62)">{officer(3,True)}</g><g transform="translate(700 650) scale(0.5)">{person(dict(cv["Enzi"],happy=True))}</g><g transform="translate(1000 650) scale(0.5)">{person(dict(cv["Mia"],happy=True))}</g>')
    b.append(txt(1500,200,"Cop Simulator",110,P["navy"])); b.append(txt(1500,290,"City Patrol",62,P["red"]))
    b.append(txt(2008,1120,"© Copyright 2026 by Enzi Studio",30,None,"end"))
    wrap("reference-key-art-v1",2048,1152,"".join(b),"reference",["key-art","listing"],"16:9 listing key art. Footer text exactly as required by the brief. Title uses baked DejaVu text; Muse/owner may swap for Fredoka in a v2.")
if __name__=="__main__": build(); save_manifest()
