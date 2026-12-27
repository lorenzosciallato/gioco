from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    H=lambda:pg.evaluate("(document.querySelector('h1')||{}).textContent||(document.querySelector('#hPlay')?'HUB':document.querySelector('.zfil')?'FILO':'MENU')")
    C=lambda s:pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,e=document.elementFromPoint(x,y);return [x,y,e&&(e.tagName+'.'+e.className+'#'+e.id),getComputedStyle(document.querySelector(s)).pointerEvents]}",s)
    def tap(s):
        r=C(s);print(s,r[2:],end=' ');pg.touchscreen.tap(r[0],r[1]);w(1700);print('->',H())
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.touchscreen.tap(195,400);w(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();0")
    for s in ['[data-sl="1"]','[data-sl="2"]','[data-sl="3"]','[data-dl="1"]','.zfil #zBack']:
        ev("showModePicker()");w(1500);tap('#mCar');w(1500);tap(s)
    ev("showModePicker()");w(1500);tap('#mCar');w(300);tap('[data-sl="2"]');w(300);tap('#zBack');w(1500);tap('[data-sl="1"]')
    print(e);b.close()
