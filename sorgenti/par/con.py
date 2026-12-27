from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();e=[];f=[]
    for W,H in((320,568),(360,647),(431,761)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1200);pg.locator('#zTap').click();pg.wait_for_timeout(6500)
        ev("CSL=1;carNew('Leccamuffi','');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=342;CAR.ag={k:2,m:40};CAR.pr={k:1,m:47};ZPG=2;carHome()");pg.wait_for_timeout(1000)
        pg.evaluate("document.querySelectorAll('.zcq .nu b').forEach((x,i)=>x.textContent=[128,45,38][i])");pg.wait_for_timeout(1800)
        print(W,pg.evaluate("[...document.querySelectorAll('.zcq .zcm>div')].map(d=>[d.clientWidth,d.querySelector('.nu').offsetWidth,!!d.querySelector('.nu svg')].join())"));pg.screenshot(path=f'par/o/co{W}.png');f.append(f'par/o/co{W}.png');pg.close()
    print(e);b.close()
