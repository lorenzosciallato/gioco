import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,360,635);w=pg.wait_for_timeout
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();0");pg.reload();w(3000);pg.touchscreen.tap(180,300);w(5000)
    print(pg.evaluate("[...document.querySelectorAll('button')].filter(x=>x.offsetWidth).map(x=>x.id+'|'+x.textContent.trim().slice(0,40)+'|'+(x.getBoundingClientRect().top|0)+'-'+(x.getBoundingClientRect().bottom|0))"));pg.screenshot(path='par/o/men2.png');b.close()
