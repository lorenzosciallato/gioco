from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();e=[]
    for W,H in((390,844),(360,640)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(1200)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=900;0")
        for s,j in(('v','0'),('p',"CAR.ag={k:2,m:94};CAR.pr={k:1,m:4};0")):
            ev(j);ev("carHome()");pg.wait_for_timeout(1500);pg.evaluate("document.querySelector('#hSw').scrollLeft=9999");pg.wait_for_timeout(1500);pg.screenshot(path=f'par/ct_{W}{s}.png')
        ev("cpStaff('ag')");pg.wait_for_timeout(1300);pg.screenshot(path=f'par/ct_{W}s.png')
    print('errori',e);b.close()
