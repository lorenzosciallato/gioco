import sys,cv2,numpy as np
from playwright.sync_api import sync_playwright
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8800)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));carHome();0");pg.wait_for_timeout(1500)
    F=[];sh=lambda:F.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));stato=lambda:ev("JSON.stringify([st,!!(MATCH&&MATCH.started),CAR.round,!!CAR.live,!!CAR.cur,CAR.nrg,CAR.status,ZHUB])")
    print('prima',stato());a=ev("JSON.stringify(CAR)");pg.locator('#hPlay').click();pg.wait_for_timeout(700);sh();pg.wait_for_timeout(3300);sh();print('prepartita',stato())
    if pg.locator('#pBack').count():
        pg.locator('#pBack').click();pg.wait_for_timeout(1500);sh();print('dopo indietro',stato(),pg.locator('#pBack').is_visible());c=ev("JSON.stringify(CAR)");print('carriera identica',a==c)
        if a!=c:
            import json;A,C=json.loads(a),json.loads(c);print({k:(str(A.get(k))[:80],str(C.get(k))[:80]) for k in set(A)|set(C) if A.get(k)!=C.get(k)})
        pg.locator('#hMenu').click();pg.wait_for_timeout(1500);sh();print('menu',stato());pg.locator('#mCar').click();pg.wait_for_timeout(1200);pg.locator('#cCont').click();pg.wait_for_timeout(1700);pg.locator('#hPlay').click();pg.wait_for_timeout(4000);print('di nuovo',stato(),pg.locator('#pBack').is_visible());sh()
        q=ev("(()=>{const r=cv.getBoundingClientRect(),L=commLayout();return [r.left+L.cx*r.width/W,r.top+L.cy*r.height/H]})()");pg.mouse.click(*q);pg.wait_for_timeout(1200);sh();print('iniziata',stato(),pg.locator('#pBack').is_visible())
    print(e);cv2.imwrite('g102/pre.png',np.hstack([cv2.resize(f,(300,int(300*H/W)),interpolation=cv2.INTER_AREA) for f in F]))
