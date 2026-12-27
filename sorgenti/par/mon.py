from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':360,'height':635},device_scale_factor=1.5);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(800)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.cat='Eccellenza';CAR.energy=42;0");ev("carHome()");pg.wait_for_timeout(1500)
    for pr in(0,1):
        ev("carHome()");pg.wait_for_timeout(1500);ev("carWeekly({played:true,goals:3,ass:2})");t=time.time();pg.wait_for_timeout(500)
        if pr:pg.mouse.move(180,300);pg.mouse.down()
        if False:
            for i in range(11):pg.wait_for_timeout(330);pg.screenshot(path=f'par/z{i}.png')
        pg.wait_for_selector('.zbs.si',timeout=40000);print('premuto' if pr else 'fermo',round(time.time()-t,1),'s');pg.mouse.up();pg.wait_for_timeout(700)
        pg.screenshot(path='par/z12.png');print(e,pg.locator('#rsT').inner_text(),pg.evaluate("document.querySelectorAll('.zmo,.zan2,.zsc').length"))
    b.close()
