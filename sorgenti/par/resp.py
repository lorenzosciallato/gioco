import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zRgVia();0")
    for k in range(90):
        if ev("st")=='aim':break
        w(100)
    ev("st='fly';M.auto=false;M.kicked=true;M.ball.y=2;M.ball.vy=-20;parry();0");print(ev("st+' '+JSON.stringify(res)+' '+M.rebound"));w(300);pg.screenshot(path='par/o/resp.png')
    for k in range(80):
        if ev("ZRG.a.length"):break
        w(100)
    print('italia',ev("JSON.stringify(ZRG.a)"),'dopo ms',k*100+300)
    # carriera ai rigori: stessa regola; in partita normale invece si gioca
    ev("zZaPulisci();carNew('Mario','Rossi');CAR.club=CAR_TEAMS[0].name;carSeason();carHome();0");w(900);ev("carPreMatch();0");w(4500);ev("MATCH.started=true;MATCH.min=30;newMoment('P');st='fly';M.auto=false;M.kicked=true;M.ball.y=2;parry();0");print('partita',ev("st+' '+M.rebound"));ev("MATCH.so={a:[],b:[],t:9,me:1,sv:[0,0,0]};newMoment('P');st='fly';M.auto=false;M.kicked=true;M.ball.y=2;parry();0");print('dischetto carriera',ev("st+' '+M.rebound"),e);b.close()
