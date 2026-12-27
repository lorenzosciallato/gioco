import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(3000)
    pg.locator('#mCar').tap();w(3000);pg.evaluate("document.querySelector('[data-sl=\"1\"]').click()");w(2000);pg.locator('#pOk').tap();w(1500);pg.screenshot(path=f'par/o/pr{W}_1.png')
    print(pg.evaluate("[...UI_=document.querySelectorAll('#ui button')].map(x=>x.id+'|'+x.className+'|'+x.textContent.slice(0,20)).slice(0,30)"))
    x=pg.locator('#ui .zg2 button, #ui [data-t]');print(x.count());x.nth(2).tap();w(2200);pg.screenshot(path=f'par/o/pr{W}_2.png')
    print(pg.evaluate("[...document.querySelectorAll('#ui button')].map(x=>x.id+'|'+x.className+'|'+x.textContent.slice(0,20)).slice(0,30)"));print(e);b.close()
