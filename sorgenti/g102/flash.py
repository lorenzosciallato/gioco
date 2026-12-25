# registra ogni passaggio e segna i fotogrammi che non somigliano ne' a prima ne' a dopo
import sys,base64,time,cv2,numpy as np
from playwright.sync_api import sync_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500)
    cd=pg.context.new_cdp_session(pg);F=[]
    def fr(m):F.append((m['metadata']['timestamp'],m['data']));cd.send('Page.screencastFrameAck',{'sessionId':m['sessionId']})
    cd.on('Page.screencastFrame',fr)
    def reg(nome,fa,ms=1900):
        F.clear();cd.send('Page.startScreencast',{'format':'jpeg','quality':60,'maxWidth':W//2,'maxHeight':H//2,'everyNthFrame':1});pg.wait_for_timeout(200);t0=time.time();fa();pg.wait_for_timeout(ms);cd.send('Page.stopScreencast');pg.wait_for_timeout(80)
        L=[(t-t0,cv2.imdecode(np.frombuffer(base64.b64decode(d),np.uint8),1)) for t,d in F]
        if len(L)<3:print(nome,'pochi fotogrammi',len(L));return
        h,w=L[0][1].shape[:2];L=[(t,cv2.resize(x,(w,h))) for t,x in L];s=[cv2.resize(x,(6,13),interpolation=cv2.INTER_AREA).astype(float) for _,x in L];A,Z=s[0],s[-1];dif=lambda a,c:np.abs(a-c).mean()
        j=[dif(s[i],s[i-1]) for i in range(1,len(s))];piatto=[x.std(axis=(0,1)).mean() for _,x in L];strano=[min(dif(x,A),dif(x,Z)) for x in s]
        k=int(np.argmax(j))+1;print(f'{nome:22s} fotogrammi {len(L):3d} salto max {max(j):5.1f} a {L[k][0]*1000:5.0f}ms  lontano da entrambi {max(strano):5.1f}  piu\' piatto {min(piatto):.0f}')
        n=12;I=[L[0]]+[min(L,key=lambda q:abs(q[0]-t)) for t in np.linspace(.03,ms/1000*.75,n-1)];r=np.hstack([cv2.resize(x,(150,int(150*h/w))) for _,x in I]);cv2.putText(r,nome,(4,14),0,.45,(0,0,255),1);righe.append(r)
    righe=[];S=lambda q:lambda:pg.locator(q).first.click()
    pg.locator('#zTap').click();pg.wait_for_timeout(9000)
    for m in('m1','m3'):
        ev(f"zScene('{m}',0);0");pg.wait_for_timeout(500)
        reg('menu>carriera '+m,S('#mCar'));reg('carriera>menu '+m,S('#zBack'))
    reg('menu>impostazioni',S('#mSingle'));reg('impostazioni>menu',S('#ziBack'))
    reg('menu>locura',S('#mNew'));reg('locura>menu',S('.zlc [data-z=in]:not([hidden])'),1600)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0")
    reg('->giocatore',lambda:ev("carHome();0"))
    print([x[:25] for x in pg.locator('#ui button').all_text_contents()],pg.evaluate("[...document.querySelectorAll('#ui button')].map(b=>b.id)"))
    if pg.locator('#zBack').count():reg('giocatore>indietro',S('#zBack'))
    reg('->menu',lambda:ev("showModePicker();0"));reg('menu>carriera piena',S('#mCar'))
    print(pg.evaluate("[...document.querySelectorAll('#ui button')].map(b=>b.id)"))
    if pg.locator('#zBack').count():reg('carriera piena>menu',S('#zBack'))
    ev("carHome();0");pg.wait_for_timeout(1500);reg('giocatore>gioca',S('#hPlay'),2600);print(ev('st'),pg.evaluate("[...document.querySelectorAll('#ui button')].map(b=>b.id+':'+b.textContent.slice(0,14))"))
    ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';window.__q=1;return 0})()")
    reg('in partita',lambda:ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;cpEntra(CAR,g,home,home?g.a:g.h);return 0})()"),2600)
    reg('partita>menu',lambda:ev("MATCH.over=true;MATCH.started=false;st='hub';showModePicker();0"),2200)
    P=lambda m,x,y:ev(f"(zScene('{m}',0),(()=>{{const q=stage.getBoundingClientRect(),W=stage.clientWidth,H=stage.clientHeight,k=Math.max(W/1290,H/2293)*2.15*ZQ.s;return [q.left+W/2+({x}-300)*k,q.top+H+ZQ.d+({y}-2293/2.15)*k]}})())")
    for m,x,y in(('m3',77,788),('m2',131,893)):
        q=P(m,x,y);pg.wait_for_timeout(500)
        def cl():
            for i in range(5):pg.mouse.click(*q);pg.wait_for_timeout(170)
        reg(m+' minigioco',cl,3400);pg.wait_for_timeout(500);pg.evaluate("window.__ev('ZMAI&&ZMAI.chiudi&&ZMAI.chiudi();0')");print(ev("Object.keys(ZMAI||{}).join()"));break
    print(e);w=max(r.shape[1] for r in righe);cv2.imwrite('g102/flash.png',np.vstack([np.hstack([r,np.zeros((r.shape[0],w-r.shape[1],3),np.uint8)]) for r in righe]))
