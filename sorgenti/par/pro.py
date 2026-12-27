import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(3000)
    pg.locator('#mCar').tap();w(3000);pg.evaluate("document.querySelector('[data-sl=\"1\"]').click()");w(2500);pg.screenshot(path=f'par/o/pro{W}.png');print(e);b.close()
