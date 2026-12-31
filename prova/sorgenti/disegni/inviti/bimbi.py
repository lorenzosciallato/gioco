# i tre bambini a palla (dal piccoletto col cappellone arancione): tutto vettoriale, cappellino staccato, facce intercambiabili
from playwright.sync_api import sync_playwright
from PIL import Image
P='/home/claude/sz/pub/'
PE,PO,TS,TSo,PA,PAo,NA,IN='#fbb088','#ee9872','#fbe5c8','#ecccA4','#173561','#10284a','#ec6a3b','#1f3a5f'
K={'a':dict(c='#f06c2c',o='#c94c14',h='#ffd34f',ho='#eab52f'),'b':dict(c='#d8403f',o='#a92a33',h='#e8742b',ho='#c65a18'),'c':dict(c='#3f7fc4',o='#2c5f9c',h='#7a432c',ho='#5e301e')}
def corpo(k,f):
    d=K[k];s=''
    # trecce dietro
    if k=='c':
        for q in (-1,1):s+=f'<g transform="scale({q} 1)"><path d="M196,-452 Q250,-470 268,-430 Q262,-398 214,-404Z" fill="{d["h"]}"/><path d="M256,-446 Q312,-456 322,-410 Q308,-380 262,-396Z" fill="{d["ho"]}"/><path d="M306,-428 Q354,-428 356,-386 Q338,-362 300,-384Z" fill="{d["h"]}"/><path d="M342,-400 q22,2 20,24 q-14,14 -34,2z" fill="{d["c"]}"/><path d="M344,-378 L386,-366 L360,-352 L374,-326 L334,-352Z" fill="{d["ho"]}"/></g>'
    # gambe, calzini, scarpe
    for q in (-1,1):
        s+=f'<g transform="scale({q} 1)"><path d="M34,-120 H92 L88,-50 H44Z" fill="{PE}"/><path d="M42,-86 H90 L88,-40 H46Z" fill="{TS}"/><path d="M42,-78 H90 V-66 H43Z" fill="{d["c"]}"/><path d="M26,-22 Q20,-62 48,-70 Q70,-84 92,-66 Q130,-48 134,-24 Q134,-12 120,-12 H40 Q28,-12 26,-22Z" fill="{PA}"/>'+''.join(f'<path d="M{x},-14 h16 l-3,14 h-10z" fill="{PAo}"/>' for x in (36,66,98))+f'<path d="M62,-60 l26,10 M58,-48 l26,10" stroke="{TS}" stroke-width="6" stroke-linecap="round"/></g>'
    # calzoncini, uovo, maglia
    s+=f'<path d="M-184,-218 Q0,-206 184,-218 Q160,-140 100,-132 L98,-96 H12 L0,-128 L-12,-96 H-98 L-100,-132 Q-160,-140 -184,-214Z" fill="{PA}"/><path d="M12,-96 L0,-128 L-2,-170 L40,-96Z" fill="{PAo}"/>'
    for q in (-1,1):s+=f'<g transform="scale({q} 1)"><path d="M206,-270 L246,-262 L250,-150 Q248,-122 226,-124 Q204,-120 200,-146 Q190,-150 192,-166 L204,-176Z" fill="{PE}"/><path d="M206,-262 L247,-254 L248,-236 L205,-244Z" fill="{PO}"/></g>'
    s+=f'<path d="M-232,-420 C-240,-690 240,-690 232,-420 C236,-250 120,-196 0,-196 C-120,-196 -236,-250 -232,-420Z" fill="{PE}"/>'
    s+=f'<path d="M-228,-352 L-256,-262 L-206,-246 Q-196,-216 -184,-206 Q0,-176 184,-206 Q196,-216 206,-246 L256,-262 L228,-352 Q150,-268 0,-264 Q-150,-268 -228,-352Z" fill="{TS}"/><path d="M-228,-352 Q-150,-268 0,-264 Q150,-268 228,-352 L230,-340 Q150,-250 0,-246 Q-150,-250 -230,-340Z" fill="{PO}"/><path d="M-206,-246 Q-214,-280 -208,-312 L-196,-300 Q-200,-260 -184,-206Q-198,-216 -206,-246Z M206,-246 Q214,-280 208,-312 L196,-300 Q200,-260 184,-206Q198,-216 206,-246Z" fill="{TSo}"/>'
    # capelli (si vedono tutti quando vola il cappellino)
    h,o=d['h'],d['ho']
    if k=='a':s+=f'<path d="M-233,-440 C-230,-560 -170,-624 -60,-628 L-86,-676 L-30,-634 L-16,-700 L14,-634 L64,-672 L50,-626 C170,-610 230,-550 234,-440 L262,-456 L240,-398 L214,-424 L196,-392 L178,-470 Q120,-520 60,-512 L-10,-476 L-20,-506 L-82,-458 L-88,-494 L-150,-446 L-160,-480 L-206,-396 L-222,-424 L-260,-402Z" fill="{h}"/>'
    if k=='b':s+=f'<path d="M-234,-430 C-232,-570 -160,-630 0,-632 C160,-630 232,-570 234,-430 L206,-400 Q206,-470 176,-500 Q60,-520 0,-500 Q-60,-520 -176,-500 Q-206,-470 -206,-400Z" fill="{h}"/><path d="M-40,-628 Q-30,-680 10,-690 Q-4,-660 30,-630Z" fill="{o}"/>'
    if k=='c':s+=f'<path d="M-236,-420 C-236,-570 -160,-632 0,-634 C160,-632 236,-570 236,-420 L204,-438 Q200,-500 120,-520 Q40,-500 0,-520 Q-40,-500 -120,-520 Q-200,-500 -204,-438Z" fill="{h}"/><path d="M-5,-633 h10 l-2,112 h-6z" fill="{o}"/>'
    # faccia
    def occhio(x,t):
        if t=='.':return f'<circle cx="{x}" cy="-448" r="17" fill="{IN}"/>'
        if t=='^':return f'<path d="M{x-24},-436 Q{x},-476 {x+24},-436" fill="none" stroke="{IN}" stroke-width="11" stroke-linecap="round"/>'
        if t=='v':return f'<path d="M{x-22},-446 Q{x},-424 {x+22},-446" fill="none" stroke="{IN}" stroke-width="10" stroke-linecap="round"/>'
        if t=='@':return f'<circle cx="{x}" cy="-448" r="33" fill="#fff"/><path d="M{x},-448 m0,0 a7,7 0 0 1 12,6 a16,16 0 0 1 -27,3 a20,20 0 0 1 32,-24 a24,24 0 0 1 3,32" fill="none" stroke="{IN}" stroke-width="6" stroke-linecap="round"/>'
        if t=='o':return f'<circle cx="{x}" cy="-450" r="34" fill="#fff"/><circle cx="{x}" cy="-446" r="12" fill="{IN}"/>'
    if k=='b':s+=''.join(f'<circle cx="{q*x}" cy="{y}" r="6" fill="{PO}"/>' for q in (-1,1) for x,y in ((118,-408),(146,-398),(134,-424)))
    gu=lambda r=26:''.join(f'<ellipse cx="{x}" cy="-392" rx="{r}" ry="{r*.72}" fill="#f58d70"/>' for x in (-146,146))
    naso=f'<path d="M0,-486 L42,-404 Q0,-392 -42,-404Z" fill="{NA}"/>'
    if f=='0':
        s+=occhio(-78,'.')+occhio(78,'.')+gu()+naso
        s+={'a':f'<path d="M-76,-376 Q0,-318 76,-376 M-94,-364 L-76,-376 L-74,-396 M94,-364 L76,-376 L74,-396" fill="none" stroke="{IN}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            'b':f'<path d="M-84,-378 Q0,-352 84,-378 Q70,-300 0,-298 Q-70,-300 -84,-378Z" fill="#8c1f38"/><path d="M-50,-369 L-10,-364 L-12,-330 H-46Z M10,-364 L50,-369 L46,-330 H12Z" fill="#fff"/><path d="M-46,-316 Q0,-344 46,-316 Q26,-299 0,-298 Q-26,-299 -46,-316Z" fill="#e2575b"/>',
            'c':f'<path d="M-30,-352 Q10,-340 40,-366" fill="none" stroke="{IN}" stroke-width="8" stroke-linecap="round"/><circle cx="58" cy="-346" r="38" fill="#ff8fa6"/><path d="M42,-364 q8,-12 20,-12" stroke="#ffd0da" stroke-width="7" fill="none" stroke-linecap="round"/>'}[k]
    if f=='r':s+=occhio(-78,'^')+occhio(78,'^')+gu(30)+naso+f'<path d="M-96,-384 Q0,-356 96,-384 Q88,-284 0,-282 Q-88,-284 -96,-384Z" fill="#8c1f38"/><path d="M-60,-374 Q0,-360 60,-374 L56,-350 Q0,-338 -56,-350Z" fill="#fff"/>'+(f'<path d="M-9,-368 h18 v24 h-18z" fill="#8c1f38"/>' if k=='b' else '')+'<path d="M-56,-304 Q0,-342 56,-304 Q34,-283 0,-282 Q-34,-283 -56,-304Z" fill="#e2575b"/>'
    if f=='o':s+=occhio(-82,'o')+occhio(82,'o')+gu()+naso+f'<ellipse cx="0" cy="-348" rx="26" ry="30" fill="#8c1f38"/>'
    if f=='x': # dopo la pallonata: il segno del pallone stampato in faccia
        s+=f'<circle cx="0" cy="-420" r="138" fill="#f28063"/>'+f'<path d="M0,-476 l46,34 -18,54 h-56 l-18,-54z M0,-558 l26,20 -10,24 h-32 l-10,-24z M-132,-446 l28,-14 18,26 -20,28 -24,-10z M132,-446 l-28,-14 -18,26 20,28 24,-10z M-80,-314 l12,-30 30,2 6,32 -22,16z M80,-314 l-12,-30 -30,2 -6,32 22,16z" fill="#dd6248"/>'+occhio(-84,'@')+occhio(84,'@')+f'<path d="M0,-462 L46,-398 Q0,-380 -46,-398Z" fill="#dd4a2e"/><path d="M-56,-338 q14,-18 28,0 t28,0 t28,0 t28,0" fill="none" stroke="{IN}" stroke-width="9" stroke-linecap="round"/>'
    if f=='1': # occhi incrociati, naso rosso e lingua fuori
        s+=''.join(f'<circle cx="{q*62}" cy="-452" r="38" fill="#fff"/><circle cx="{q*42}" cy="-436" r="14" fill="{IN}"/>' for q in (-1,1))+gu(30)+'<path d="M0,-470 L58,-392 Q0,-366 -58,-392Z" fill="#d93a2b"/><circle cx="0" cy="-398" r="40" fill="#e8452f"/><ellipse cx="-13" cy="-412" rx="10" ry="7" fill="#ff8d77"/>'+f'<path d="M-52,-344 Q0,-330 52,-344" fill="none" stroke="{IN}" stroke-width="9" stroke-linecap="round"/><path d="M8,-338 L52,-342 Q58,-286 32,-284 Q8,-286 8,-338Z" fill="#e2575b"/><path d="M31,-336 v30" stroke="#b93a48" stroke-width="5" stroke-linecap="round"/>'
    if f=='2': # imbambolato: un occhio grande e uno piccolo, sorriso storto senza un dente
        s+=f'<circle cx="-80" cy="-452" r="44" fill="#fff"/><circle cx="-72" cy="-446" r="11" fill="{IN}"/><path d="M52,-450 L104,-436 M52,-430 L104,-452" stroke="{IN}" stroke-width="10" stroke-linecap="round"/>'+gu(30)+'<path d="M6,-480 L62,-404 Q14,-384 -30,-410Z" fill="#d93a2b"/>'+f'<path d="M-80,-366 Q10,-372 84,-394 Q86,-312 10,-300 Q-64,-300 -80,-366Z" fill="#8c1f38"/><path d="M-58,-364 L-20,-367 L-22,-338 L-52,-338Z M22,-374 L62,-384 L58,-352 L26,-344Z" fill="#fff"/><path d="M-30,-312 Q10,-336 46,-314 Q14,-298 -30,-312Z" fill="#e2575b"/>'
    if f=='3': # faccia rincagnata: tutto strizzato verso il centro
        s+=f'<path d="M-104,-470 L-52,-446 L-104,-424 M104,-470 L52,-446 L104,-424" fill="none" stroke="{IN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'+gu(38)+'<ellipse cx="0" cy="-420" rx="50" ry="26" fill="#d93a2b"/><ellipse cx="-16" cy="-428" rx="12" ry="6" fill="#ff8d77"/>'+f'<path d="M-40,-366 Q-20,-384 0,-366 Q20,-384 40,-366" fill="none" stroke="{IN}" stroke-width="10" stroke-linecap="round"/><path d="M-34,-350 Q0,-338 34,-350" fill="none" stroke="{PO}" stroke-width="8" stroke-linecap="round"/>'
    if f=='t':s+=occhio(-78,'v')+occhio(78,'v')+f'<path d="M-112,-476 L-64,-492 M112,-476 L64,-492" stroke="{o}" stroke-width="12" stroke-linecap="round"/>'+naso+f'<path d="M-46,-338 Q0,-374 46,-338" fill="none" stroke="{IN}" stroke-width="9" stroke-linecap="round"/><path d="M104,-424 q18,26 0,38 q-18,-12 0,-38z" fill="#7bb7e6"/>'
    return s
def cappello(k):
    d=K[k];c,o=d['c'],d['o'];h=d['h']
    base=f'<path d="M-236,-470 C-250,-760 250,-760 236,-486 Q0,-560 -236,-470Z" fill="{c}"/>';bot=f'<path d="M-34,-690 q4,-24 34,-24 q30,0 34,24z" fill="{o}"/>'
    if k=='a': # visiera di lato, dietro il buco col ciuffo
        return f'<path d="M-222,-520 Q-330,-486 -372,-420 Q-372,-370 -230,-376 L-226,-470Z" fill="{o}"/><path d="M-222,-520 Q-330,-486 -372,-420 Q-300,-466 -226,-470Z" fill="{c}"/>'+bot+base+f'<path d="M20,-528 Q24,-602 90,-600 Q154,-596 160,-500 Q90,-522 20,-528Z" fill="{o}"/><path d="M26,-532 Q26,-592 80,-596 Q124,-600 156,-622 Q146,-588 128,-582 Q152,-560 150,-520 L126,-546 L128,-498 L104,-540 Q60,-552 26,-532Z" fill="{h}"/>'
    if k=='b': # cappellino a spicchi con l'elica (l'elica e' un pezzo a parte e gira)
        T='M-236,-470 C-250,-760 250,-760 236,-470 Q0,-556 -236,-470Z'
        return f'<defs><clipPath id="t"><path d="{T}"/></clipPath></defs><path d="M-7,-742 h14 v60 h-14z" fill="#c9d3da"/><path d="{T}" fill="#d8403f"/><g clip-path="url(#t)"><path d="M0,-700 C-90,-690 -128,-600 -132,-440 H132 C128,-600 90,-690 0,-700Z" fill="#ffd34f"/><path d="M0,-700 C-34,-690 -48,-600 -50,-440 H50 C48,-600 34,-690 0,-700Z" fill="#3f7fc4"/><path d="M0,-700 C150,-690 210,-600 250,-460 L250,-720Z" fill="#a92a33" opacity=".0"/><path d="M132,-440 C128,-600 90,-690 0,-700 C170,-700 240,-600 240,-440Z" fill="#b93238"/></g><path d="M-238,-466 Q0,-560 238,-466 L240,-436 Q0,-530 -240,-436Z" fill="#fbe5c8"/><circle cx="0" cy="-690" r="17" fill="#fbe5c8"/>'
    return f'<path d="M150,-576 Q300,-560 372,-500 Q376,-470 236,-464 L226,-500Z" fill="{o}"/>'+bot+base+f'<path d="M-60,-672 C-160,-640 -236,-570 -236,-470 Q-160,-510 -90,-522 Q-110,-600 -60,-672Z" fill="{o}" opacity=".5"/>'
if __name__=='__main__':
    B=(-400,-730,400,4);Q={}
    for k in 'abc':
        for f in '0rot123':Q[f'bi{k}{f}']=corpo(k,f)
        Q[f'bi{k}c']=cappello(k)
    Q['bielica']='<path d="M-8,-6 Q-70,-44 -150,-26 Q-170,0 -150,20 Q-70,14 -8,6Z" fill="#3f7fc4"/><path d="M8,-6 Q70,-44 150,-26 Q170,0 150,20 Q70,14 8,6Z" fill="#ffd34f"/><circle r="16" fill="#d8403f"/>'
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':900,'height':900})
        for n,x in Q.items():
            pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="800" height="{734 if n=="bielica" else 764}" viewBox="{"-180 -60 800 734" if n=="bielica" else "-400 -760 800 764"}">{x}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True)
        b.close()
    e=Image.open('bielica.png').crop((0,0,360,120));e.save('bielica.png')
    T=Image.new('RGB',(2400,1900),'#8fc46a')
    for i,k in enumerate('bac'):
        for j,f in enumerate('0r'):
            for n in (f'bi{k}{f}',f'bi{k}c'):m=Image.open(n+'.png');T.paste(m,(i*800,70+j*900),m)
            if k=='b':m=e.resize((330,110));T.paste(m,(i*800+400-165,70+j*900+18-55),m)
    T.resize((1500,1187),Image.LANCZOS).save('foglio.png')
