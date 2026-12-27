import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();zPro(zFix(CAR));CAR.energy=90;0")
    # due stagioni vere passando da fine partita; a gennaio della prima cambia squadra
    print(ev("""(()=>{const C=CAR,o=[];for(const c of C.cups)if(c.id!=='c')c.al=0;let g=0;const r0=Math.floor(C.fx.length/2);
     while(C.round<C.fx.length&&g++<80){if(C.round===r0&&!C.jr){const n=carTableRows()[1].name===C.club?carTableRows()[0].name:carTableRows()[1].name;cpTransfer(C,n,C.cat);for(const c of C.cups)c.al=0;}
       cpNext(C);const x=C.xm,m=carMyGame(),me=cpMe();const h=m.h===me;if(x)cpXmEnd(3,0,0);else{if(h){m.hg=4;m.ag=0;}else{m.hg=0;m.ag=4;}carSimRound(m);}zStatAdd(C,1,1,3,7.5,x?x.c:'l');if(!x)C.round++;}
     o.push('squadra '+C.club+' jr '+C.jr);return o.join();})()"""))
    ev("CAR.xm=null;for(const c of CAR.cups)c.al=0;carSave();carSeasonEnd()");w(900);pg.locator('#bk').tap();w(900);print('premi',pg.evaluate("document.querySelector('#ui').innerText.slice(0,120)"))
    for i in range(9):
        if ev("CAR.year")>1:break
        L=pg.locator('#bk');n=L.count()
        if n:L.first.tap()
        else:pg.evaluate("(()=>{const b=[...document.querySelectorAll('#ui button')].filter(x=>x.offsetWidth);b[b.length-1].click()})()")
        w(900)
    print('anno',ev("CAR.year"),ev("CAR.pal.map(p=>p.slice(0,3).join('/')+' '+(p[3]?p[3].t+' '+p[3].cal.length+' s'+JSON.stringify(p[3].s):'-')).join(' || ')"))
    ev("for(let k=CSL;k===CSL;k++){carSave();CAR=carLoad(CSL);}ZVIS={};ZSTV=4;ZPG=0;if(CAR.year<2)cpNew(CAR);else carHome()");w(1800);print(pg.locator('[data-tro]').count(),'sc',ev("JSON.stringify([CAR.scY,CAR.sc&&CAR.sc.l&&CAR.sc.l.apps])"))
    if pg.locator('[data-tro]').count():pg.locator('[data-tro]').first.tap();w(1500);pg.screenshot(path='par/o/Z1.png');pg.locator('[data-tt="1"]').tap();w(900);pg.screenshot(path='par/o/Z2.png')
    # salvataggio vecchio a meta' stagione
    print('vecchio',ev("(()=>{const C=CAR;C.sc=null;C.scY=0;C.ss.apps=5;C.ss.gol=3;C.hb=null;zStatAdd(C,1,0,2,7,'l');return JSON.stringify([C.sc,C.ss.apps])})()"));print(e);b.close()
