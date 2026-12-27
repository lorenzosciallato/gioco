from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();e=[]
    for W,H in((390,844),(360,640)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2 if W==360 else 1.5);pg.on('pageerror',lambda x:e.append(str(x)[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=250;0");ev("ZPG=2;carHome()");pg.wait_for_timeout(1500);pg.screenshot(path=f'par/i{W}_0.png')
        pg.locator('#ctP').click();pg.wait_for_timeout(1300);pg.screenshot(path=f'par/i{W}_1.png')
        print(pg.evaluate("[document.querySelector('.scroll').scrollHeight-document.querySelector('.scroll').clientHeight,document.querySelector('.scroll').scrollWidth-document.querySelector('.scroll').clientWidth]"))
        pg.locator('[data-st="2"]').click();pg.wait_for_timeout(500);print(pg.locator('#zsG').inner_text().replace('\n','|'),pg.locator('#zsG').is_disabled())
        pg.locator('[data-st="1"]').click();pg.wait_for_timeout(500);pg.screenshot(path=f'par/i{W}_2.png');print(pg.locator('#zsG').inner_text().replace('\n','|'));pg.locator('#zsG').click();pg.wait_for_timeout(1500)
        pg.screenshot(path=f'par/i{W}_3.png');print(ev("JSON.stringify([CAR.pr,CAR.stars,st])"))
        pg.locator('#hNeg').click();pg.wait_for_timeout(1200);pg.screenshot(path=f'par/i{W}_n.png');pg.locator('#zBack').click();pg.wait_for_timeout(800)
        if W==390:
            for i,c in enumerate(['Prima Categoria','Serie D','Serie B','Serie A']):
                ev(f"CAR.cat='{c}';CAR.ag={{k:0,m:20}};CAR.stars=12345;0")
                try:ev("ZPG=2;carHome()")
                except Exception as x:print(str(x)[:150])
                pg.wait_for_timeout(1500);pg.screenshot(path=f'par/i_c{i}.png')
    print('errori',e);b.close()
