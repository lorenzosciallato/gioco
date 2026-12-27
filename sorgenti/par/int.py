import sys,json as j;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(500)
    ev("carNew('Mario','Rossi');CAR.club=CAR_TEAMS[0].name;carSeason();carSave();0");R=[]
    for g in range(8):
        ev("CAR.cur=null;CAR.live=null;CAR.energy=80;carHome();0");w(700);ev("carPreMatch();0");w(4300);ev("MATCH.started=true;MATCH.min=44;MATCH.tick=0;MATCH.plan=[];MATCH.pending=null;advanceMinute();0");w(900);rt=ev("ZCS.rot");R.append(rt)
        if rt==2 and not any(x==2 for x in R[:-1]):
            q=j.loads(ev("JSON.stringify(commLayout().cbtn)"));s=W/ev("W")
            # tempo fermo: si fotografa ogni punto dell'animazione
            pg.screenshot(path=f'par/o/I{W}_0.png');ev("window.__pn=performance.now.bind(performance);performance.now=()=>window.__F||window.__pn();0")
            ev("window.__T0=window.__pn();window.__F=window.__T0;0");pg.touchscreen.tap((q['x']+q['w']/2)*s,(q['y']+q['h']/2)*s);w(80)
            for i,u in enumerate((.18,.34,.43,.55,.7,.95,1.15,1.6,1.95)):ev(f"window.__F=window.__T0+{u/1.75*1000};0");w(90);pg.screenshot(path=f'par/o/I{W}_{i+1}.png')
            ev("window.__F=0;0");w(1500);print('riparte',ev("JSON.stringify([MATCH.halftime,MATCH.min])"))
        elif g<4:
            q=j.loads(ev("JSON.stringify(commLayout().cbtn)"));s=W/ev("W");pg.touchscreen.tap((q['x']+q['w']/2)*s,(q['y']+q['h']/2)*s);w(1900);print(rt,ev("JSON.stringify([MATCH.halftime,MATCH.min])"))
    print('ordine',R,e);b.close()
