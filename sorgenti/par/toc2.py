from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=1);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.touchscreen.tap(195,400);w(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();0");pg.locator('#mCar').tap();w(3500);pg.screenshot(path='par/o/tt.png')
    r=pg.evaluate("(()=>{const r=document.querySelector('[data-sl=\"1\"]').getBoundingClientRect();return [r.left+r.width/2,r.top+30]})()");pg.touchscreen.tap(*r);w(1800)
    ev("CAR.stars=40;CAR.energy=30;0");pg.locator('.hxsn').first.tap();w(1200);pg.locator('[data-sn="2"]').tap();w(700);pg.locator('.zpz .co').tap();w(1300);pg.locator('.zpz .ma').tap();w(2700);pg.locator('.sl button').first.tap();w(1500);pg.locator('.zpz .bk').tap();w(1200)
    print(ev("JSON.stringify([CAR.stars,CAR.energy,CAR.rel])"),pg.evaluate("!!document.querySelector('#hPlay')"))
    pg.locator('#hPlay').tap();w(3500);ev("MATCH.started=true;MATCH.min=45;MATCH.halftime=true;MATCH.energy=.4;0");w(1400);import json;l=json.loads(ev("JSON.stringify(commLayout())"));t=lambda k:pg.touchscreen.tap(l[k]['x']+l[k]['w']/2,l[k]['y']+l[k]['w']/2)
    t('snk');w(1200);print(pg.evaluate("!!document.querySelector('.zpz')"));pg.locator('.zpz .bk').tap();w(700);t('cbtn');w(2500);print(ev("[MATCH.halftime,MATCH.min].join()"),e);b.close()
