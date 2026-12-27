import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,320,560);w=pg.wait_for_timeout;w(1000);ev("zLgApri();0");w(2200);pg.screenshot(path='par/o/M1.png')
    ev("(()=>{const C=CAR;C.cur={home:true,passes:1,fails:1,chances:4};newMatch();score={h:2,a:1};gol=2;MATCH.energy=.4;zLgFine();})();0");w(1500);pg.screenshot(path='par/o/M2.png')
    print(pg.evaluate("(()=>{const a=document.querySelector('.zbd');return a&&[a.scrollHeight,a.clientHeight]})()"))
    pg.locator('#bk').tap();w(1500)
    for k in (1,2):
        ev("(()=>{const C=CAR,g=carMyGame();C.cur={home:g.h==='LEI',passes:0,fails:3,chances:3};newMatch();score={h:0,a:1};gol=0;MATCH.energy=.4;zLgFine();})();0");w(1300);pg.screenshot(path='par/o/M3.png');print('male',k,ev("CAR.ma+carStatusCalc()"),pg.evaluate("(()=>{const a=document.querySelector('.zbd');return a&&[a.scrollHeight,a.clientHeight]})()"));pg.locator('#bk').tap();w(1800)
    pg.screenshot(path='par/o/M6.png');pg.locator('#hPlay').tap();w(5500);print('panchina',ev("JSON.stringify([MATCH.bench,CAR.ma,HOME.name])"));pg.screenshot(path='par/o/M4.png')
    pg.locator('#pBack').tap();w(1500);pg.locator('#lgB').tap();w(2500);i=ev("ZSFD[1].L.findIndex(x=>x.id==='lei2016')");pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1300);pg.screenshot(path='par/o/M5.png')
    pg.locator('.gz').tap();w(300);print(pg.locator('.gz').text_content());pg.locator('.gi').tap();w(2000);print('continua',ev("CAR.round"));pg.locator('#lgB').tap();w(2500);pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1300);pg.locator('.gz').tap();w(200);pg.locator('.gz').tap();w(2000);print('ricomincia',ev("CAR.round"))
    print('carriera intatta',pg.evaluate("Object.keys(localStorage)"),e);b.close()
