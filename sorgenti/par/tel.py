from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':360,'height':int(sys.argv[1])},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Leccamuffi','');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=405;CAR.round=2;0");ev("ZPG=2;carHome()");pg.wait_for_timeout(1800);pg.screenshot(path='par/tel.png')
    print(pg.evaluate("['.hx','.hxtop','.hxhd','.hxch','.hxsw','.hxpg:nth-child(3)','.zcq','.zhx','.zcn','.zcm','.zsq','.hxnv','.hxac','.hxtk'].map(s=>{const e=document.querySelector(s),r=e.getBoundingClientRect();return [s,Math.round(r.top),Math.round(r.height),e.scrollHeight,getComputedStyle(e).display]}).join('\\n')"));print(pg.evaluate("[getComputedStyle(document.querySelector('.zcn')).fontFamily,document.fonts.size,[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight).join()]"),e);b.close()
