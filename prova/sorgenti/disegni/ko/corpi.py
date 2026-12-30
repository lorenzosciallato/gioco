import glob,numpy as np,json
from PIL import Image
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
D='/tmp/claude-chrome-screenshots-lKpsYR/';P='/home/claude/sz/pub/'
g=lambda n:np.asarray(Image.open(glob.glob(D+'*-%d.png'%n)[0]).convert('RGB'))
tt=lambda n:np.concatenate([g(n),g(n+1)]).astype(np.float32)
O=tt(56);T2=tt(39);c=lambda A,x,y:'#%02x%02x%02x'%tuple(int(v) for v in np.median(A[y-6:y+6,x-6:x+6].reshape(-1,3),0))
TE,TS,PA,PS,PE,PO,BA,BO,FA=c(O,760,1000),c(O,380,1060),c(O,560,1400),c(O,700,1300),c(O,560,430),c(O,480,440),c(O,714,660),c(O,560,548),c(O,850,290)
print(dict(TE=TE,TS=TS,PA=PA,PS=PS,PE=PE,PO=PO,BA=BA,BO=BO,FA=FA))
CA,GI,GS,NE,SU='#24466b','#1d3a5c','#142a4a','#141f2a','#0a131b';AC,AS='#c3cfd9','#8fa0ae'
# ---------- pezzi. coordinate: centro x=0, terra y=1270 (il dottore e' alto 1045, come nel disegno intero)
def scarpa(x,w,fr=0):
    h=w/2;b=f'<path d="M{x-h+6},1178 L{x+h-6},1178 C{x+h+4},1206 {x+h+6},1232 {x+h+3},1250 Q{x+h+1},1270 {x+h-18},1270 L{x-h+18},1270 Q{x-h-1},1270 {x-h-3},1250 C{x-h-6},1232 {x-h-4},1206 {x-h+6},1178Z" fill="{NE}"/><path d="M{x-h-4},1248 L{x+h+4},1248 Q{x+h+2},1270 {x+h-18},1270 L{x-h+18},1270 Q{x-h-2},1270 {x-h-4},1248Z" fill="{SU}"/>'
    return b+(f'<path d="M{x-h+8},1226 Q{x},1196 {x+h-8},1226" fill="none" stroke="#2c3b49" stroke-width="7" stroke-linecap="round"/>' if fr else f'<rect x="{x-6}" y="1186" width="12" height="42" rx="5" fill="{SU}"/>')
def gamba(x0,x1,b0,b1,y):return f'<path d="M{x0},{y} L{x1},{y} L{b1},1204 Q{(b0+b1)/2},1216 {b0},1204Z" fill="{PA}"/>'
SV={}
# --- dottore di schiena
bar=lambda s:f'<path d="M{s*128},345 L{s*146},414 Q{s*150},445 {s*161},468 Q{s*160},480 {s*156},487 L{s*143},480 Q{s*142},508 {s*122},540 L{s*60},520 L{s*60},360Z" fill="{BA}"/><path d="M{s*131},430 Q{s*128},480 {s*108},520 L{s*60},520 L{s*60},400Z" fill="{BO}"/>'
testaD=bar(-1)+bar(1)+f'<ellipse cx="-149" cy="381" rx="29" ry="40" fill="{PE}"/><ellipse cx="149" cy="381" rx="29" ry="40" fill="{PE}"/><path d="M-131,360 C-131,180 131,180 131,360 L126,440 Q120,520 80,540 L-80,540 Q-120,520 -126,440Z" fill="{PE}"/><path d="M-128,352 q14,30 1,64 q-10,-4 -8,-34z" fill="{PO}"/><path d="M128,352 q-14,30 -1,64 q10,-4 8,-34z" fill="{PO}"/><path d="M-127,300 Q0,372 127,300 L132,338 Q0,412 -132,338Z" fill="{FA}"/>'
def manica(s):return f'<path d="M{s*96},512 C{s*180},540 {s*222},610 {s*238},706 Q{s*170},738 {s*104},728 L{s*92},620Z" fill="{TE}"/>'
busto=f'<path d="M-84,500 Q0,474 84,500 C150,520 196,560 206,640 L224,925 Q0,985 -224,925 L-206,640 C-196,560 -150,520 -84,500Z" fill="{TE}"/>'
def braccio(s):return f'<path d="M{s*172},708 C{s*196},800 {s*150},842 {s*62},872" fill="none" stroke="{TS}" stroke-width="86" stroke-linecap="round" transform="translate({-s*4} 20)"/><path d="M{s*172},700 C{s*196},792 {s*150},832 {s*62},860" fill="none" stroke="{PE}" stroke-width="78" stroke-linecap="round"/><path d="M{s*132},716 Q{s*170},736 {s*214},722 L{s*217},736 Q{s*172},754 {s*134},734Z" fill="{PO}"/>'
def mano(s):return f'<g transform="translate({s*46} 872) rotate({-s*18})"><rect x="-38" y="-30" width="76" height="86" rx="34" fill="{PE}"/><path d="M-16,24 v24 M2,26 v26 M20,24 v24" stroke="{PO}" stroke-width="6" stroke-linecap="round"/></g>'
def manetta(s):return f'<g transform="translate({s*82} 850) rotate({s*66})"><rect x="-46" y="-13" width="92" height="30" rx="13" fill="{AS}"/><rect x="-46" y="-17" width="92" height="25" rx="12" fill="{AC}"/></g>'
catena=f'<g fill="none" stroke="{AC}" stroke-width="7"><ellipse cx="-24" cy="838" rx="13" ry="8"/><ellipse cx="0" cy="840" rx="13" ry="8"/><ellipse cx="24" cy="838" rx="13" ry="8"/></g>'
omb=lambda s:f'<path d="M{s*104},728 L{s*92},620 L{s*128},722Z" fill="{TS}"/>'
SV['kh0']=testaD
SV['kd']=busto+braccio(-1)+braccio(1)+manica(-1)+manica(1)+omb(-1)+omb(1)+catena+mano(-1)+mano(1)+manetta(-1)+manetta(1)
BS,MO=c(O,560,548),'#6f2533';BS='#bd7f22'
# --- la testa che si gira sopra la spalla sinistra (a sinistra nel disegno). Passo 1: spunta il naso. Passo 2: tre quarti, con la sua barba, i suoi baffi e il suo naso a triangolo
SV['kh1']=f'<path d="M-118,352 L-146,420 L-160,470 L-150,486 L-138,480 L-136,520 L-112,560 L-98,532 L-60,560 L40,540 L70,470 L40,380Z" fill="{BA}"/><path d="M-128,392 L-178,430 L-126,452Z" fill="#d85f3e"/><path d="M-178,430 L-126,452 L-128,434Z" fill="#c4502f"/><path d="M-134,360 C-134,180 128,180 130,356 L124,446 Q116,524 76,544 L-6,544 Q-40,470 -96,440 Q-128,420 -134,360Z" fill="{PE}"/><path d="M58,412 Q66,474 40,540 L-20,548 Q-52,482 -104,446 L-112,392 Q-40,440 26,398Z" fill="{BA}"/>'\
 f'<ellipse cx="54" cy="386" rx="30" ry="41" fill="{PE}"/><path d="M38,358 Q70,352 70,386 Q70,412 48,416 Q60,396 50,384 Q38,378 38,358Z" fill="{PO}"/><path d="M-133,304 Q-10,382 128,306 L131,344 Q-10,420 -135,340Z" fill="{FA}"/><path d="M-133,304 q-22,-32 2,-62 q16,10 18,30 q-2,24 -20,32z" fill="{AC}"/>'
def tq(am):
    occ=f'<path d="M-52,384 Q-28,352 -4,384" fill="none" stroke="{FA}" stroke-width="10" stroke-linecap="round"/>' if am else f'<path d="M-54,384 Q-30,354 -2,384 Q-8,404 -28,404 Q-48,404 -54,384Z" fill="#fff"/><ellipse cx="-34" cy="384" rx="13" ry="17" fill="{FA}"/><path d="M-58,382 Q-30,348 2,380" fill="none" stroke="{FA}" stroke-width="7" stroke-linecap="round"/>'
    sop=f'<path d="M-56,342 Q-28,322 6,338" fill="none" stroke="{BA}" stroke-width="21" stroke-linecap="round"/>' if am else f'<path d="M-54,350 Q-26,334 6,328" fill="none" stroke="{BA}" stroke-width="21" stroke-linecap="round"/>'
    # ombra della barba sulla casacca, poi testa, orecchio, barba, baffi, bocca, naso
    barba='M66,372 Q84,430 78,476 L62,540 L46,528 L22,580 L-2,556 L-40,606 L-66,566 L-104,592 L-118,548 L-146,556 L-148,506 L-166,502 Q-158,440 -132,404 Q-126,424 -118,430 Q-104,414 -84,420 L-44,424 Q-6,404 30,434 Q48,414 48,376 Q56,362 66,372Z'
    return f'<path d="{barba}" fill="{TS}" transform="translate(10 24)" clip-path="url(#cb)"/><defs><clipPath id="cb"><path d="M-84,500 Q0,474 84,500 C150,520 196,560 206,640 L224,925 L-224,925 L-206,640 C-196,560 -150,520 -84,500Z"/></clipPath></defs>'\
     f'<path d="M-132,372 C-150,180 124,170 128,356 L122,446 Q112,520 74,536 L-60,536 Q-126,470 -132,372Z" fill="{PE}"/><path d="{barba}" fill="{BA}"/>'\
     f'<ellipse cx="86" cy="392" rx="31" ry="42" fill="{PE}"/><path d="M62,356 Q52,392 66,424 Q46,392 62,356Z" fill="{PO}"/><path d="M76,362 Q110,358 106,392 Q102,420 80,422 Q92,404 84,392 Q74,384 76,362Z" fill="{PO}"/>'\
     f'<path d="M-60,468 C-30,488 14,484 54,452 C46,490 10,506 -20,498 L-13,486 C-32,490 -52,484 -60,468Z" fill="{BS}"/><path d="M-112,470 C-126,478 -140,468 -153,448 C-154,480 -140,496 -121,492 L-127,482 C-118,482 -112,478 -112,470Z" fill="{BS}"/><path d="M-94,466 L-80,482 L-60,468 L-80,452Z" fill="{BS}"/><path d="M-104,486 Q-68,504 -30,488 Q-42,512 -70,511 Q-94,508 -104,486Z" fill="{MO}"/>'\
     f'<ellipse cx="-112" cy="380" rx="13" ry="20" fill="#fff"/><ellipse cx="-114" cy="382" rx="9" ry="15" fill="{FA}"/><path d="M-128,374 Q-116,350 -98,370" fill="none" stroke="{FA}" stroke-width="7" stroke-linecap="round"/><path d="M-129,350 Q-117,334 -100,342" fill="none" stroke="{BA}" stroke-width="19" stroke-linecap="round"/>'+occ+sop+\
     f'<path d="M-82,358 L-128,440 L-88,462Z" fill="#ee7d56"/><path d="M-82,358 L-88,462 L-46,438Z" fill="#d85f3e"/><path d="M-128,440 L-88,432 L-46,438 L-88,466Z" fill="#c4502f"/>'\
     f'<path d="M-138,312 Q-40,248 124,286 L128,322 Q-40,284 -137,346Z" fill="{FA}"/><ellipse cx="-84" cy="270" rx="47" ry="51" fill="{AC}"/><ellipse cx="-90" cy="271" rx="12" ry="13" fill="#8497a3"/><path d="M-128,300 Q-84,344 -36,302 Q-60,340 -88,338 Q-116,334 -128,300Z" fill="{PO}"/>'
SV['kh2']=tq(0);SV['kh3']=tq(1)
SV['kdg']=gamba(-206,2,-168,-34,900)+f'<path d="M-206,920 L4,920 L4,962 Q-110,968 -203,948Z" fill="{PS}"/>'+scarpa(-101,150)
SV['kfg']=SV['kdg'].split('<path d="M-172')[0] if 0 else gamba(-206,2,-168,-34,900)+f'<path d="M-206,920 L4,920 L4,962 Q-110,968 -203,948Z" fill="{PS}"/>'+scarpa(-101,150,1)
# --- dottore davanti: mani dietro la schiena (le manette restano dietro). La testa e' la sua, aggiunta dopo
# davanti: il busto e' piu' stretto delle maniche, le braccia scendono e girano dietro la schiena (le mani e le manette non si vedono)
bustoF=f'<path d="M-84,500 Q0,474 84,500 C140,516 176,556 184,640 L214,925 Q0,985 -214,925 L-184,640 C-176,556 -140,516 -84,500Z" fill="{TE}"/>'
brF=lambda s:f'<path d="M{s*206},690 C{s*246},770 {s*236},838 {s*150},884" fill="none" stroke="{PE}" stroke-width="76" stroke-linecap="round"/><path d="M{s*170},704 L{s*246},690 L{s*252},724 Q{s*212},748 {s*172},742Z" fill="{PO}"/>'
# la manica: un pezzo suo, con l'orlo che si legge e la piega scura contro il busto
maF=lambda s:f'<path d="M{s*92},506 C{s*190},530 {s*238},606 {s*258},700 Q{s*212},728 {s*166},722 C{s*160},680 {s*150},640 {s*138},604Z" fill="{TE}"/><path d="M{s*138},604 C{s*150},640 {s*160},680 {s*166},722 L{s*150},716 C{s*146},680 {s*142},640 {s*138},604Z" fill="{TS}"/><path d="M{s*166},722 Q{s*212},728 {s*258},700 L{s*260},711 Q{s*212},741 {s*167},734Z" fill="{TS}"/>'
SV['kf']=brF(-1)+brF(1)+bustoF+maF(-1)+maF(1)+f'<path d="M-70,560 L-112,584 Q-122,760 -124,953" fill="none" stroke="{TS}" stroke-width="7"/>'
# l'ombra della casacca sulle due gambe
SV['kdg']=SV['kdg'].replace('L4,962 Q-110,968 -203,948Z','L4,978 Q-110,972 -201,950Z');SV['kfg']=SV['kfg'].replace('L4,962 Q-110,968 -203,948Z','L4,978 Q-110,972 -201,950Z')
# --- agente di schiena
MA,MS='#33608f','#24486f'
SV['ka']=f'<path d="M-62,410 h124 v80 h-124z" fill="{PE}"/><path d="M-62,424 Q0,462 62,424 L62,446 Q0,480 -62,446Z" fill="{PO}"/><path d="M-160,560 Q-150,470 -60,458 Q0,486 60,458 Q150,470 160,560Z" fill="{MA}"/>'\
 f'<path d="M-168,560 C-240,640 -236,740 -226,800" fill="none" stroke="{MA}" stroke-width="96" stroke-linecap="round"/><path d="M-196,600 Q-178,700 -182,800 L-170,800 L-166,600Z" fill="{MS}"/><rect x="-263" y="826" width="76" height="92" rx="34" fill="{PE}"/><path d="M-238,872 v28 M-222,876 v30 M-206,872 v28" stroke="{PO}" stroke-width="6" stroke-linecap="round"/><rect x="-274" y="800" width="98" height="40" rx="12" fill="{MA}"/>'\
 f'<path d="M-118,470 L-74,466 Q-62,530 0,530 Q62,530 74,466 L118,470 Q164,480 170,560 L182,800 Q182,842 142,844 L-142,844 Q-182,842 -182,800 L-170,560 Q-164,480 -118,470Z" fill="{GI}"/>'+''.join(f'<rect x="-108" y="{y}" width="216" height="60" rx="12" fill="{GS}"/>' for y in (572,656,740))+f'<rect x="-166" y="834" width="332" height="40" rx="10" fill="{GS}"/>'\
 f'<g transform="translate(0 30) scale(.93)"><path d="M-158,312 C-160,98 160,98 158,312 L152,392 Q148,430 108,430 L-108,430 Q-148,430 -152,392Z" fill="{CA}"/><path d="M-120,430 Q0,352 120,430 Q0,470 -120,430Z" fill="{GS}"/></g>'
SV['kag']=gamba(-162,2,-146,-28,856)+f'<path d="M-162,872 L2,872 L0,890 L-160,890Z" fill="{PS}"/>'+scarpa(-87,132)
# il braccio che lo tiene: passa davanti al dottore
SV['kab']=f'<path d="M150,562 C196,600 190,660 196,706" fill="none" stroke="{MS}" stroke-width="88" stroke-linecap="round" transform="translate(-7 10)"/><path d="M150,556 C196,594 190,654 196,700" fill="none" stroke="{MA}" stroke-width="86" stroke-linecap="round"/><g transform="translate(232 716) rotate(6)"><rect x="-46" y="-38" width="92" height="78" rx="34" fill="{PE}"/><path d="M12,-15 h24 M14,2 h26 M12,19 h22" stroke="{PO}" stroke-width="6" stroke-linecap="round"/></g>'
# ---------- il furgone: coordinate sue, terra y=1040, centro 0
FB,FO,AN,AL,ST,SD='#1f405f','#15304c','#2c5078','#1f3f61','#abd9f1','#7fb4d2';BP,BD='#3f9493','#2a7376'
def lamp(x):return f'<rect x="{x-70}" y="76" width="140" height="34" rx="12" fill="#15294a"/><path d="M{x-40},6 q2,-6 10,-6 h60 q8,0 10,6 l12,72 h-104z" fill="#3b8be3"/><path d="M{x},0 h30 q8,0 10,6 l12,72 h-52z" fill="#9fd3f3"/>'
ruota=lambda x:f'<rect x="{x-64}" y="900" width="128" height="140" rx="30" fill="#1b2f49"/><rect x="{x-64}" y="900" width="128" height="50" fill="#111d2c"/>'
SV['kv']=ruota(-300)+ruota(300)+lamp(-262)+lamp(262)+f'<rect x="-395" y="100" width="790" height="760" rx="48" fill="{FB}"/><rect x="-395" y="500" width="790" height="90" fill="{ST}"/><rect x="-343" y="142" width="686" height="678" rx="40" fill="{FO}"/><rect x="-328" y="157" width="656" height="648" rx="32" fill="#0f1c2e"/><rect x="-250" y="235" width="500" height="570" rx="22" fill="#152636"/>'\
 +''.join(f'<g transform="scale({s} 1)"><path d="M-328,440 h22 q16,0 16,16 v240 h-38z" fill="#efdfb8"/><path d="M-328,440 h12 v256 h-12z" fill="#d3bf92"/><rect x="-328" y="640" width="196" height="50" rx="12" fill="#efdfb8"/><rect x="-186" y="690" width="28" height="115" fill="#efdfb8"/><rect x="-186" y="690" width="28" height="18" fill="#d3bf92"/></g>' for s in (1,-1))\
 +f'<rect x="-421" y="840" width="842" height="98" rx="26" fill="{BP}"/><rect x="-421" y="912" width="842" height="26" rx="13" fill="{BD}"/>'+''.join(f'<rect x="{x}" y="862" width="130" height="50" rx="16" fill="#c9244a"/><rect x="{x+(0 if x<0 else 84)}" y="862" width="46" height="50" rx="16" fill="#ee4b45"/>' for x in (-366,236))+f'<rect x="-92" y="858" width="184" height="50" rx="10" fill="#f7f3e3"/>'
fin=lambda x,y,w,h:f'<rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+18}" rx="24" fill="{AL}"/>'
sba=lambda x,y,w,h:''.join(f'<rect x="{x+w*(i+1)/4-11}" y="{y}" width="22" height="{h}" fill="#a9b5b8"/>' for i in range(3))
# anta: chiusa (dietro, col vetro acceso) e aperta (la stessa, vista dall'interno, col vetro spento). Cardine a x=0, si allarga verso destra
def anta(ap):
    v='#17324f' if ap else 'url(#n)';w,h=328,648
    s=f'<path d="M0,0 h{w} v{h} h-{w-32} q-32,0 -32,-32 v-{h-64} q0,-32 32,-32z" fill="{AN}"/><rect x="0" y="343" width="{w}" height="90" fill="{SD if ap else ST}"/>'+fin(50,56,228,220)
    if ap:s=s.replace(AN,'#264668')+f'<rect x="50" y="56" width="228" height="220" rx="16" fill="{v}"/><g clip-path="url(#w)">'+sba(50,56,228,220)+'</g>'
    else:s+='<!--buco--><g clip-path="url(#w)">'+sba(50,56,228,220)+'</g>'+f'<rect x="{w-5}" y="0" width="5" height="{h}" fill="{AL}"/><rect x="{w-38}" y="460" width="15" height="66" rx="7" fill="{GS}"/>'
    return '<defs><clipPath id="w"><rect x="50" y="56" width="228" height="220" rx="16"/></clipPath></defs>'+s
SV['kax']=anta(False);SV['kao']=anta(True)
_h=(-190,196,190,640);BX={'kh0':_h,'kh1':_h,'kh2':_h,'kh3':_h,'kd':(-260,470,260,985),'kdg':(-212,896,10,1274),'kf':(-275,470,275,985),'ka':(-284,150,190,940),'kag':(-168,850,8,1274),'kab':(90,500,290,780),'kfg':(-212,896,10,1274),'kv':(-425,-4,425,1044),'kax':(0,0,328,648),'kao':(0,0,328,648)}
SC={'kv':1.0,'kax':1,'kao':1}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1300},device_scale_factor=1)
    for n,s in SV.items():
        x0,y0,x1,y1=BX[n];k=SC.get(n,1);w,h=x1-x0,y1-y0
        if '<!--buco-->' in s:s=s.replace(f'<rect x="41" y="47" width="246" height="238" rx="24" fill="{AL}"/>','').replace(f'fill="{AN}"/>',f'fill="{AN}" mask="url(#m)"/>',1).replace('</defs>',f'<mask id="m"><rect width="328" height="648" fill="#fff"/><rect x="50" y="56" width="228" height="220" rx="16" fill="#000"/></mask></defs>')+f'<rect x="45.5" y="51.5" width="237" height="229" rx="20" fill="none" stroke="{AL}" stroke-width="9"/>'
        pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{w*k}" height="{h*k}" viewBox="{x0} {y0} {w} {h}">{s}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True)
    b.close()
# ---------- la sua testa vera, con l'occhiolino: tutto dal disegno originale (occhio aperto e sopracciglio dalla posa delle dita)
Yo,Xo=np.mgrid[:1434,:1434]
def occhio(A,x0,x1):
    naso=lambda Z:(Z[...,0]-Z[...,1]>85)&(Z[...,2]<120)&(Z[...,1]<150)&(np.abs(Xo-714)<70);fascia=lambda Z:(Z[...,0]<60)&(Yo<350)
    m=(Xo>=x0)&(Xo<x1)&(Yo>=316)&(Yo<463)&~nd.binary_dilation(naso(A)|naso(T2),iterations=4)&~nd.binary_dilation(fascia(A)|fascia(T2),iterations=4)
    pel=lambda Z:np.median(Z[(Xo>=x0)&(Xo<x1)&(Yo>395)&(Yo<460)&(Z[...,0]>248)&(Z[...,1]>165)&(Z[...,1]<190)],0);C=A.copy();dl=pel(A)-pel(T2);cp=T2.copy();sk=(np.abs(T2-pel(T2)).max(2)<14);cp[sk]+=dl;f=np.clip(nd.gaussian_filter(m.astype(np.float32),1.2),0,1)[...,None];f=np.where(m[...,None],1,f);return C*(1-f)+cp*f
def testa(due):
    A=occhio(O.copy(),752,868)
    if due:A=occhio(A,560,676)
    return A
Image.open('kf.png').save('kf0.png')
def monta_(DUE,NOME):
    A=testa(DUE);Y,X=np.mgrid[:1434,:1434];R,G,B=[A[...,i] for i in range(3)];mgt=(np.minimum(R,B)-G)>60;teal=(G>R+20)&(B>R+15)&(G>105);sen=(R-B>90)&(G>95)&(R-G<90)&(B<95)
    su=(Y<596)&(X>440)&(X<990)&~mgt&~teal&~((X<498)&(Y>560)&(B>120));giu=(Y>=590)&(Y<800)&(X>495)&(X<935)&sen;m=nd.binary_closing(su|giu,iterations=3);lb,n=nd.label(m);z=np.bincount(lb.ravel());z[0]=0;m=nd.binary_fill_holes(lb==z.argmax());m=nd.binary_opening(m,iterations=2)
    bad=mgt|(teal&(Y>560));ok=~nd.binary_dilation(bad,iterations=3);ix=nd.distance_transform_edt(~ok,return_indices=True)[1];F=A[ix[0],ix[1]]
    def sm(m,s=2):return np.clip((nd.gaussian_filter(m.astype(np.float32),s)-.5)*3+.5,0,1)
    al=sm(m);om=sm(np.roll(nd.binary_dilation(m,iterations=3),26,0)&(Y>600))
    def rid(rgb,a):
        pm=np.dstack([rgb*a[...,None],a*255])[160:840,430:1000];w,h=round(570*.66),round(680*.66);return np.dstack([np.asarray(Image.fromarray(pm[...,i].astype(np.float32),'F').resize((w,h),Image.LANCZOS)) for i in range(4)])
    def im_(z):
        a=np.clip(z[...,3:],0,255);return Image.fromarray(np.dstack([np.clip(z[...,:3]/np.maximum(a/255,1e-3),0,255),a]).round().astype(np.uint8),'RGBA')
    hexa=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)
    te=im_(rid(F,al));sh=im_(rid(np.ones((1434,1434,3),np.float32)*hexa(TS),om))
    kf=Image.open('kf0.png').convert('RGBA');W_=Image.new('RGBA',(550,985-190),(0,0,0,0));W_.alpha_composite(kf,(0,470-190))
    ox,oy=round(275+(430-714)*.66),round(226+(160-215)*.66)-190
    s2=Image.new('RGBA',W_.size,(0,0,0,0));s2.alpha_composite(sh,(ox,oy));al_=np.minimum(np.asarray(s2)[...,3],np.asarray(W_)[...,3]);s2.putalpha(Image.fromarray(al_));W_.alpha_composite(s2);W_.alpha_composite(te,(ox,oy));W_.save(NOME+'.png')
monta_(0,'kf');monta_(1,'kfo')
for n in list(SV)+['kfo']:Image.open(n+'.png').save(P+'i_%s.webp'%n,quality=95,method=6)
# prova
T=Image.new('RGB',(1400,1200),'#8fa3b6')
def met(n,cx,x0,y0,fl=0,dy=0):
    x0=BX.get(n,(x0,))[0] if n!='kfo' else -275
    i=Image.open(n+'.png').convert('RGBA')
    if fl:i=i.transpose(Image.FLIP_LEFT_RIGHT);X_=cx-x0-i.width
    else:X_=cx+x0
    T.paste(i,(X_,y0-130+dy),i)
def dott(cx,fr=0,p=0):
    q='kfg' if fr else 'kdg';met(q,cx,-212,896,0,-p);met(q,cx,-212,896,1,0);met('kf' if fr else 'kd',cx,-275 if fr else -260,190 if fr else 470)
    if not fr:met(HN,cx,-190,196)
def ag(cx,f,p=0):
    met('kag',cx,-168,850,f,-p);met('kag',cx,-168,850,1-f,0);met('ka',cx,-284,150,f)
L_=[]
for FR,HN in ((0,'kh0'),(0,'kh1'),(0,'kh2'),(0,'kh3')):
    T=Image.new('RGB',(1400,1200),'#8fa3b6')
    for cx,fr in ((700,FR),):
        ag(cx-440,0,40);ag(cx+440,1,40);dott(cx,fr,36);met('kab',cx-440,90,500,0);met('kab',cx+440,90,500,1)
    L_.append(T)
T=Image.new('RGB',(2400,900))
for q_,l_ in enumerate(L_):T.paste(l_.crop((400,40,1000,940)),(q_*600,0))
T.save('z.png');V=Image.new('RGB',(2000,1100),'#7f95a9');v=Image.open('kv.png')
for i,(n,ap) in enumerate((('kao',1),('kax',0))):
    cx=500+i*950;V.paste(v,(cx-425,20),v);a=Image.open(n+'.png');bb=a.transpose(Image.FLIP_LEFT_RIGHT)
    if ap:
        a=a.resize((190,648));bb=a.transpose(Image.FLIP_LEFT_RIGHT);V.paste(bb,(cx-328-190,20+4+157),bb);V.paste(a,(cx+328,20+4+157),a)
    else:V.paste(a,(cx-328,20+4+157),a);V.paste(bb,(cx,20+4+157),bb)
V.save('z2.png');c=Image.new('RGB',(1100,560),'#8fa3b6')
for q,n in enumerate(('kf','kfo')):
    i_=Image.open(n+'.png');c.paste(i_.crop((0,0,550,560)),(q*550,0),i_.crop((0,0,550,560)))
c.resize((1650,840)).save('z5.png')
