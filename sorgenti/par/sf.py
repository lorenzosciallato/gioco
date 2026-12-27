import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSave();CSL=2;carNew('Luca','Bianchi');CAR.club='SIROLO';carSave();CSL=1;0");pg.locator('#mCar').tap();w(3400);pg.screenshot(path='par/o/s0.png')
    # orologio lento per vedere la regia
    pg.locator('#zSfi').tap();w(60)
    for i in range(24):
        w(4);pg.screenshot(path=f'par/o/s{i+1}.png')
    w(3000);pg.screenshot(path='par/o/s30.png')
    pg.locator('.zfd [data-x="0.1"]').tap();w(1400);pg.screenshot(path='par/o/s31.png');print(e);b.close()
