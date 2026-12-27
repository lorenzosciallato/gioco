from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();e=[]
    for W,H in((390,844),(360,640)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(1200)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(2000);pg.screenshot(path=f'par/c_{W}_ok.png')
        ev("CAR.energy=42;CAR.sn={0:2};CAR.stars=1245;CAR.bt={k:1,m:12};CAR.cap=true;carHome()");pg.wait_for_timeout(2300)
        pg.evaluate("document.getAnimations().filter(a=>/zfame/.test(a.animationName)).forEach(a=>{a.pause();a.currentTime=1300})");pg.screenshot(path=f'par/c_{W}_giu.png')
        print(W,pg.evaluate("[...document.querySelectorAll('.hxa,.hxsn,.hxch')].map(x=>{const r=x.getBoundingClientRect();return [x.id,Math.round(r.left),Math.round(r.right),x.scrollWidth-x.clientWidth]})"))
        T=lambda:pg.evaluate("document.querySelector('#ui h1,#ui h2')?.textContent")
        for i in('#hNrg','#hSca'):
            pg.locator(i).click();pg.wait_for_timeout(900);t=T();pg.locator('#zBack').click();pg.wait_for_timeout(1200);print(i,t,'->',T())
        pg.locator('#hNeg').click();pg.wait_for_timeout(900);pg.screenshot(path=f'par/c_{W}_neg.png');print(pg.evaluate("document.querySelector('#ui').innerText")[:260].replace('\n','|'))
    print('errori',e);b.close()
