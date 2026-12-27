import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;S=lambda n:pg.screenshot(path=f'par/o/T{n}.png')
    ev("CSL=1;carNew('Massimiliano Alessandr','Quattrocchi-Della Rove');CAR.club='SAN SEVERINO MARCHE';CAR.cat='Seconda Categoria';CAR.year=12;carSave();CSL=2;carNew('Mario','Rossi');CAR.club='FIASTRA';carSave();CSL=3;carNew('WWWWWWWWWWWWWWWWWW','WWWWWWWWWWWWWWWWWW');CAR.club=\"PORTO SANT'ELPIDIO\";carSave();CSL=1;0")
    pg.locator('#mCar').tap();w(3300);S('f')
    ev("CSL=2;CAR=carLoad(2);carSeason();zPro(zFix(CAR));CAR.stars=40;CAR.energy=30;CAR.pr={k:0,m:20};CAR.own={cantina:90,cascina:90};ZSNI=0;0")
    ev("carWeekly({played:true,goals:2,ass:0})")
    for i in range(5):w(620);S(f'm{i}')
    pg.wait_for_function("[...document.querySelectorAll('.zrk .en')].some(x=>x.style.opacity=='1')",timeout=25000)
    for i in range(16):w(190);S(f'b{i}')
    print(ev("CAR.energy"),pg.evaluate("[...document.querySelectorAll('.zrk .en b')].map(x=>x.textContent)+' '+document.querySelectorAll('.zmo,.zsc').length"),e);b.close()
