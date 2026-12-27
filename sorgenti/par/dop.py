from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();e=[]
    for W,H in((390,844),(360,640)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(1200)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(1500)
        for i,n in(('#hNeg','n'),('#hSk','a')):
            pg.locator(i).click();pg.wait_for_timeout(1300);pg.screenshot(path=f'par/d_{W}{n}.png');
            for k in(('#gAg','#gPr') if n=='n' else ('#sVo',)):
                pg.locator(k).click();pg.wait_for_timeout(700);print(pg.evaluate("document.querySelector('#ui h1,#ui h2')?.textContent"));pg.locator('#zBack').click();pg.wait_for_timeout(900)
            pg.locator('#zBack').click();pg.wait_for_timeout(1300)
    print('errori',e);b.close()
