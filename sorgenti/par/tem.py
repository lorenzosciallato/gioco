import sys,time;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;w(500)
    ev("carNew('Mario','Rossi');CAR.club=CAR_TEAMS[0].name;carSeason();CAR.ag={k:1,m:5};CAR.ct={lv:3,x:[2,2,2]};CAR.energy=30;carSave();0")
    t=time.time();ev("carWeekly({played:true,goals:2,ass:1});0")
    k=0
    while not pg.locator('.zbs.si').count() and time.time()-t<40:
        w(100);k+=1
        if k in(12,30):pg.screenshot(path=f'par/o/T{k}.png')
    print('secondi',round(time.time()-t,1));w(500);pg.screenshot(path='par/o/T99.png')
    print(ev("JSON.stringify([...UI.querySelectorAll('.zrk .rw')].map(r=>r.innerText.replace(/\\n/g,' ')))"),pg.locator('#rsT').text_content(),ev("CAR.stars"))
    for g in (1,2):
        ev("CAR.cur=null;CAR.live=null;CAR.energy=80;carHome();0");w(800);ev("carPreMatch();0");w(4500);ev("MATCH.started=true;MATCH.min=44;MATCH.tick=0;MATCH.plan=[];MATCH.pending=null;advanceMinute();0");w(1500)
        print('rotondo',ev("ZCS.rot"));x=ev("JSON.stringify([commLayout().cbtn,W,H])");import json as j;q,_,_=j.loads(x)
        pg.screenshot(path=f'par/o/H{g}_0.png');s=360/ev("W");pg.touchscreen.tap((q['x']+q['w']/2)*s,(q['y']+q['h']/2)*s)
        for i in range(1,7):pg.screenshot(path=f'par/o/H{g}_{i}.png');w(60)
        w(1500);print(ev("JSON.stringify([MATCH.halftime,MATCH.min])"))
    print(e);b.close()
