from playwright.sync_api import sync_playwright
import sys,json
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=23;CAR.energy=60;ZVIS={};carHome();0");w(1200)
    pg.locator('#hPlay').click();w(3500);ev("MATCH.started=true;MATCH.min=45;MATCH.halftime=true;MATCH.energy=.45;score.h=1;score.a=2;0");w(1600)
    pg.evaluate("window.__rn=performance.now.bind(performance);window.__k=0")
    for i,t in enumerate([500,640,800,900,1000,1100,1250,1400,1550,1700,1850,1990]):
        ev(f"window.performance.now=()=>window.__fz;window.__fz=window.__rn();ZCS.ht1=__fz;ZCS.hx=__fz-{t}/1.75;ZCS.hk=ZCS.hk||0;ZCS.hb=ZCS.hb||[];0");w(60);pg.screenshot(path=f'par/o/pk{i}.png')
    print(ev("MATCH.halftime"));ev(f"ZCS.hx=__fz-1400;0");w(80);print(ev("MATCH.halftime"));ev("performance.now=window.__rn;0");w(400);pg.screenshot(path='par/o/pk12.png');print(e);b.close()
