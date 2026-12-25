# costo per fotogramma con processore rallentato (telefono medio): mis.py [rallenta]
import sys,json,time
from playwright.sync_api import sync_playwright
R=float(sys.argv[1]) if len(sys.argv)>1 else 4;Q=sys.argv[2].split(',') if len(sys.argv)>2 else ['menu','galline','mucca','locura']
INI="""window.__nodi=0;window.__ctx=0;for(const n of['createBufferSource','createOscillator','createBiquadFilter','createGain']){const o=BaseAudioContext.prototype[n];BaseAudioContext.prototype[n]=function(){__nodi++;return o.apply(this,arguments)}}const AC0=window.AudioContext;window.AudioContext=class extends AC0{constructor(...a){super(...a);__ctx++}};
const r0=window.requestAnimationFrame.bind(window);window.__c=[];let acc=0,fr=-1;window.requestAnimationFrame=f=>r0(t=>{const a=performance.now();f(t);const d=performance.now()-a;if(t!==fr){if(fr>=0)__c.push([fr,acc]);fr=t;acc=0}acc+=d})"""
def med(l,q):l=sorted(l);return l[min(len(l)-1,int(len(l)*q))] if l else 0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    def nuova():
        pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3,has_touch=True);pg.add_init_script(INI);pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);return pg,pg.context.new_cdp_session(pg)
    def misura(pg,cd,nome,s):
        cd.send('Emulation.setCPUThrottlingRate',{'rate':R});pg.evaluate("__c.length=0;__nodi=0;0");pg.wait_for_timeout(int(s*1000));c=pg.evaluate("__c");n=pg.evaluate("__nodi");x=pg.evaluate("__ctx");cd.send('Emulation.setCPUThrottlingRate',{'rate':1});d=[c[i+1][0]-c[i][0] for i in range(len(c)-1)];w=[q[1] for q in c]
        print(f"{nome:22s} fps {1000*len(d)/max(1,sum(d)):5.1f}  lavoro ms med {med(w,.5):5.1f} 95% {med(w,.95):5.1f} max {max(w):6.1f}  buchi>50ms {sum(q>50 for q in d)}  max {max(d):.0f}  nodi audio/s {n/s:.0f} ctx {x}",flush=True)
    ev=lambda pg,q:pg.evaluate('(c)=>window.__ev(c)',q)
    if 'menu' in Q:pg,cd=nuova();misura(pg,cd,'menu fermo',5);pg.close()
    if 'galline' in Q:
        pg,cd=nuova();ev(pg,"zScene('m2',0);0");pg.wait_for_timeout(900);ev(pg,"ZMNI.g={n:4,t:performance.now()};zMini('g');0");pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.prova)')",timeout=30000);pg.wait_for_timeout(1500);misura(pg,cd,'galline film pioggia',6);g="ZMAI.prova";print(ev(pg,"Object.keys(ZMAI.prova).join()"))
        ev(pg,g+".parti();0");pg.wait_for_timeout(2600);ev(pg,"(()=>{const g=ZMAI.prova;let n=0;window.__sp=setInterval(()=>{n++;g.fuoco(true);g.lev(Math.sin(n*.05)>0?1:-1);g.N.inv=9;g.N.colpo=-1},50)})();0");misura(pg,cd,'galline battaglia',14);misura(pg,cd,'galline battaglia 2',14);print('stato',ev(pg,g+'.onda+" vive "+'+g+'.vive+" tela "+document.querySelector(".zmini canvas").width'));pg.close()
    if 'mucca' in Q:
        pg,cd=nuova();ev(pg,"zScene('m3',0);0");pg.wait_for_timeout(900);ev(pg,"ZMNI.m={n:4,t:performance.now()};zMini('m');0");pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.prova)')",timeout=30000);misura(pg,cd,'mucca inizio',4);misura(pg,cd,'mucca corsa',10);pg.close()
    if 'locura' in Q:
        pg,cd=nuova();cd.send('Emulation.setCPUThrottlingRate',{'rate':R});pg.locator('#mNew').click();misura(pg,cd,'locura entrata',7);pg.wait_for_function("window.__ev('ZLO.gamba.fase')==='gelo'",timeout=60000);misura(pg,cd,'locura regione ferma',3);ev(pg,"ZLO.gamba.prova.calcia(3);0");misura(pg,cd,'locura tiro e prato',4);misura(pg,cd,'locura categorie ferme',3);pg.close()
