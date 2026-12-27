import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;sh=lambda n:pg.screenshot(path=f'par/o/HB{W}_{n}.png')
    g=ev("ZSFD.findIndex(g=>g.L.some(x=>x.id==='ita1934'))");i=ev(f"ZSFD[{g}].L.findIndex(x=>x.id==='ita1934')")
    ev(f"ZSFQ=1;ZSFP={g};showModePicker();setTimeout(zSfApri,90);0");w(3000);sh('a');pg.locator(f'.zfd [data-x="{g}.{i}"]').tap();w(1500);sh('b');pg.locator('.zfd .gi').tap();w(1300);sh('c');w(4500);sh('d')
    print(ev("JSON.stringify([MATCH.plan,st,MATCH.min])"))
    ev("MATCH.min=MATCH.plan[0]-1;0")
    for _ in range(100):
        if ev("st")=='aim':break
        w(100)
    w(500);sh('e');ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();strike.vx*=.2;0");w(500);sh('f')
    ev("strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");w(900);sh('g');w(2500)
    def fine(h,a):
        ev(f"M=null;res=null;aim=null;st='comm';score={{h:{h},a:{a}}};MATCH.pending=null;MATCH.chainMin=0;MATCH.queued=[];MATCH.plan=[];MATCH.min=93;MATCH.hold=0;0")
        pg.wait_for_selector('#zLu',timeout=20000);w(3400);print(h,a,pg.locator('#zLu').inner_text().replace('\n','|'),pg.evaluate("localStorage.getItem('sz_sfide')"))
    fine(2,3);sh('ko');pg.locator('#zzR').tap();w(1800);print('riparte',ev("[score.h,score.a,MATCH.min,st].join()"));ev('0');sh('comm');fine(3,3);sh('ok');pg.locator('#zzB').tap();w(2800);sh('z')
    print('pulito',ev("[!!ZDR,zBn(),!!document.getElementById('zTv')].join()"),e)
    # quanto e' difficile: col motore della partita, occasioni a probabilita'

    b.close()
