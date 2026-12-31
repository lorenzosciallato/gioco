# gli scatoloni del trasloco, la lampada da tavolo (paralume e piede separati). Vettoriale piatto, luce da sinistra, colori della scatola che c'e' gia'
from playwright.sync_api import sync_playwright
from PIL import Image
P='/home/claude/sz_a1/pub/';DS=1.6
F,L,D,DD='#e6a73c','#f2bd62','#c98b2d','#a9701f';F2,L2,D2,DD2='#d6954a','#e3aa66','#b67634','#94591f';CR='#f3e2bd';BL='#17325c';RO='#d55d38';VE='#2a7f7b'
def sc(w,h,c,extra='',na='v'):
    f,l,d,dd=c;t=round(h*.075)
    s=f'<rect width="{w}" height="{h}" rx="7" fill="{f}"/><path d="M{w*.88},0 H{w-7} Q{w},0 {w},7 V{h-7} Q{w},{h} {w-7},{h} H{w*.88}Z" fill="{d}"/><rect width="{w}" height="{t}" rx="7" fill="{l}"/><path d="M{w*.88},0 H{w-7} Q{w},0 {w},7 V{t} H{w*.88}Z" fill="{f}"/>'
    if na=='v':s+=f'<rect x="{w*.38}" width="{w*.15}" height="{h*.42}" fill="{CR}"/><rect x="{w*.38}" width="{w*.15}" height="{t}" fill="#fff3d6"/><path d="M{w*.38},{h*.42} l{w*.025},-7 l{w*.025},7 l{w*.025},-7 l{w*.025},7 l{w*.025},-7 l{w*.025},7Z" fill="{CR}"/>'
    if na=='o':s+=f'<rect y="{h*.44}" width="{w*.88}" height="{h*.16}" fill="{CR}"/><rect x="{w*.88}" y="{h*.44}" width="{w*.12}" height="{h*.16}" fill="#d9c391"/>'
    return s+extra+f'<path d="M0,{h-12} H{w} V{h-7} Q{w},{h} {w-7},{h} H7 Q0,{h} 0,{h-7}Z" fill="{dd}" opacity=".55"/>'
fre=lambda x,y,k,c:f'<g transform="translate({x} {y}) scale({k})" fill="{c}"><path d="M0,-34 L24,-6 H10 V26 H-10 V-6 H-24Z"/><path d="M62,-34 L86,-6 H72 V26 H52 V-6 H38Z"/><rect x="-26" y="34" width="114" height="8" rx="4"/></g>'
bic=lambda x,y,k,c:f'<g transform="translate({x} {y}) scale({k})" fill="{c}"><path d="M-24,-40 H24 C26,-8 16,8 5,12 V34 H20 V43 H-20 V34 H-5 V12 C-16,8 -26,-8 -24,-40Z"/></g>'
man=lambda x,y,c:f'<rect x="{x-38}" y="{y-13}" width="76" height="26" rx="13" fill="{c}"/>'
eti=lambda x,y:f'<g transform="translate({x} {y})"><rect width="92" height="62" rx="5" fill="#f7efda"/><rect x="11" y="13" width="70" height="8" rx="4" fill="{BL}"/><rect x="11" y="28" width="52" height="8" rx="4" fill="#9db4c4"/><rect x="11" y="43" width="60" height="8" rx="4" fill="#9db4c4"/></g>'
A,B=(F,L,D,DD),(F2,L2,D2,DD2)
SV={}
def add(n,w,h,s):SV[n]=(w,h,s)
add('tr1',330,220,sc(330,220,A,fre(46,164,.72,DD)))
add('tr2',290,220,sc(290,220,B,man(127,78,DD2)+bic(212,164,.72,DD2),'n'))
add('tr3',250,220,sc(250,220,A,eti(24,132),'v'))
add('tr4',220,220,sc(220,220,B,bic(150,58,.62,DD2),'o'))
add('tr5',470,190,sc(470,190,B,fre(48,132,.7,DD2)+eti(296,96),'v'))
add('tr6',300,150,sc(300,150,A,man(132,52,DD),'o'))
# la lampada: piede e paralume nello stesso riquadro, cosi' si sovrappongono da soli
add('trl',330,420,f'<ellipse cx="165" cy="408" rx="74" ry="12" fill="#5e3d1c"/><rect x="91" y="392" width="148" height="18" rx="9" fill="#7a5128"/><path d="M165,206 C250,214 262,300 216,366 Q206,394 165,394 Q124,394 114,366 C68,300 80,214 165,206Z" fill="{VE}"/><path d="M165,206 C250,214 262,300 216,366 Q206,394 165,394 C206,350 214,262 165,206Z" fill="#1d625f"/><path d="M104,262 Q114,236 136,228" fill="none" stroke="#5cb0a6" stroke-width="12" stroke-linecap="round"/><rect x="150" y="176" width="30" height="42" rx="6" fill="#c9983a"/>')
add('trp',330,200,f'<path d="M92,0 H238 L322,184 Q326,196 312,197 Q165,206 18,197 Q4,196 8,184Z" fill="#e8b64c"/><path d="M196,0 H238 L322,184 Q326,196 312,197 Q282,199 252,200Z" fill="#c08c2e"/><path d="M92,0 H238 L244,14 H86Z" fill="{RO}"/><path d="M196,0 H238 L244,14 H200Z" fill="#ad4527"/><path d="M14,171 Q165,182 316,171 L322,184 Q326,196 312,197 Q165,206 18,197 Q4,196 8,184Z" fill="{RO}"/><path d="M248,176 Q282,174 316,171 L322,184 Q326,196 312,197 Q282,199 252,200Z" fill="#ad4527"/>')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':600,'height':600},device_scale_factor=DS)
    for n,(w,h,x) in SV.items():
        pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{x}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True);Image.open(n+'.png').save(P+'i_%s.webp'%n,quality=95,method=6)
    b.close()
T=Image.new('RGB',(1800,1000),'#efdfb4');x=10;y=10
for n in SV:
    i=Image.open(n+'.png')
    if x+i.width>1790:x=10;y+=400
    T.paste(i,(x,y),i);x+=i.width+20
T.save('z.png')
