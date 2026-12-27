import sys;sys.path.insert(0,'par')
from tuo import *
i=sys.argv[1]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,360,635);w=pg.wait_for_timeout
    if i=='?':print(ev("ZSFD.flatMap(g=>g.L.map(x=>x.id+' '+x.t+' '+(x.an||''))).join('\\n')"));sys.exit()
    s=lambda n:pg.screenshot(path=f'par/im/{i}_{n}.png')
    tap=lambda q:pg.locator(q).first.tap(no_wait_after=True)
    ev(f"localStorage.removeItem('sz_l_{i}');0");g=ev(f"ZSFD.findIndex(g=>g.L.some(x=>x.id==='{i}'))");k=ev(f"ZSFD[{g}].L.findIndex(x=>x.id==='{i}')")
    ev(f"ZSFQ=1;ZSFP={g};showModePicker();setTimeout(zSfApri,90);0");w(2800);tap(f'.zfd [data-x="{g}.{k}"]');w(1300);tap('.zfd .gi');w(2600)
    if pg.locator('#hPlay').count():
        s('1');tap('#hPlay');w(3200);pg.touchscreen.tap(180,300);w(1500)
    else:w(4000)
    s('2');ev("MATCH.hold=0;MATCH.queued=[];MATCH.pending={type:'A'};MATCH.pendingT=.1;0")
    for _ in range(80):
        if ev("st")=='aim':break
        w(80)
    w(500);s('3');ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();strike.vx*=.2;0");w(900);s('4');print(i,e[:1]);b.close()
