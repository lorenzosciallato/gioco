# tutto quello che tocca la visuale: allenamenti, rigori, schedina, contropiede, larghezze diverse
import cv2,numpy as np
from playwright.sync_api import sync_playwright
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for W,H in((390,844),(360,640),(1084,700)):
        pg=b.new_page(viewport={'width':W,'height':H},has_touch=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);sh=lambda:I.append(cv2.resize(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1),(int(W*500/H),500),interpolation=cv2.INTER_AREA))
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600)
        for k in ('pace','power','tec','vision'):
            try:ev(f"TRIAL={{k:'{k}',lv:0}};cpDrillGo();0");pg.wait_for_timeout(700);sh();print(W,k,ev("st+' S '+S.toFixed(2)"))
            except Exception as x:print(W,k,str(x)[:120])
        ev("TRIAL=null;st='hub';0");ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
        for t in 'AF':ev(f"MATCH.hold=99;st='comm';newMoment('{t}');0");pg.wait_for_timeout(500);sh()
        print(W,'partita S',ev("S.toFixed(2)"),'porta %',ev("(2*POST*S/W*100).toFixed(1)"),e);pg.close()
n=6;w=max(i.shape[1] for i in I);R=[]
for j in range(0,len(I),n):r=np.hstack(I[j:j+n]);R.append(r)
m=max(r.shape[1] for r in R);cv2.imwrite('par/giro.png',np.vstack([np.pad(r,((0,0),(0,m-r.shape[1]),(0,0))) for r in R]))
