from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H in((360,640),(390,844)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);e=[];pg.on('pageerror',lambda x:e.append(str(x)));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mSingle').click();pg.wait_for_timeout(1200);pg.locator('#ziPv').click();pg.wait_for_timeout(900)
        pg.screenshot(path=f'par/rap{W}.png')
        if W==390:
            for v in(0,35,70,100):
                bb=pg.locator('#zp_r').bounding_box();pg.locator('#zp_r').fill(str(v));pg.locator('#zpGo').click();pg.wait_for_timeout(4500)
                print(v,ev("ZPVR"),'occasioni previste medie',ev("(()=>{let t=0;for(let i=0;i<2000;i++){planChances();t+=MATCH.plan.length}return t/2000})()"));ev("zPvFine()");pg.wait_for_timeout(900);print('  resta',pg.locator('#zp_r').input_value(),pg.locator('#zp_p').input_value())
        print(W,e);pg.close()
    b.close()
