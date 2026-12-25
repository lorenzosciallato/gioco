import sys,cv2,numpy as np
from playwright.sync_api import sync_playwright
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    I=[];sh=lambda:I.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));att=lambda c:pg.wait_for_function("c=>window.__ev(c)",arg=c,timeout=25000);liv=lambda l:(att("ZLO.gamba.prova.liv==='%s'"%l),pg.wait_for_timeout(250));R=lambda n:pg.locator('.zlc .r').nth(n).click();ind=lambda:pg.locator('.zlc [data-z=in]').click()
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mNew').click();att("ZLO&&ZLO.gamba&&ZLO.gamba.fase==='gelo'");ev("ZLO.gamba.prova.calcia(ZLO.gamba.prova.R.findIndex(r=>r.n==='Marche'));0");att("ZLO.gamba.fase==='scelta'");pg.wait_for_timeout(300)
    # Seconda: otto gironi
    R(7)
    for i in range(5):pg.wait_for_timeout(60);sh()
    print(e[:2],ev('ZLO.gamba.fase+ZLO.gamba.prova.liv+JSON.stringify(ZLO.dataset)'));cv2.imwrite('/tmp/q.png',I[-1]);liv('gir');pg.wait_for_timeout(900);sh();n1=pg.locator('.zlc .r').count();T=[pg.locator('.zlt,.zlc h1').first.inner_text()]
    R(1)
    for i in range(3):pg.wait_for_timeout(60);sh()
    liv('squ')
    for i in range(3):sh();pg.wait_for_timeout(60)
    pg.wait_for_timeout(1000);sh();n2=pg.locator('.zlc .r').count();T.append(pg.locator('.zlc h1').first.inner_text());R(1);pg.wait_for_timeout(300);sh();print(n1,n2,T,ev("JSON.stringify(ZLO.dataset)"))
    ind();liv('gir');T=[pg.locator('.zlc h1').inner_text()];ind();liv('cat');pg.wait_for_timeout(500);sh();T.append(pg.locator('.zlc h1').inner_text());print('indietro',T,pg.locator('.zlc .r').count())
    ok=0
    for c in range(9):
        R(c);pg.wait_for_timeout(500);att("['gir','squ'].includes(ZLO.gamba.prova.liv)");l=ev('ZLO.gamba.prova.liv');ng=pg.locator('.zlc .r').count()
        if l=='gir':
            pg.wait_for_timeout(700)
            if c in(5,8,6):sh()
            R(ng-1);liv('squ')
        if c==0:pg.wait_for_timeout(900);sh()
        ok+=pg.locator('.zlc .r').count()==6;ind();pg.wait_for_timeout(250)
        if l=='gir':liv('gir');ind()
        liv('cat')
    print('categorie ok',ok);ind();att("ZLO.gamba.fase==='gelo'");pg.wait_for_timeout(300);ind();pg.wait_for_timeout(1500);print('chiusa',ev('ZLO===null'),e)
w=300;I=[cv2.resize(i,(w,int(w*H/W)),interpolation=cv2.INTER_AREA) for i in I]
while len(I)%7:I.append(I[0]*0)
cv2.imwrite('g102/squ_%d.png'%W,np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]))
