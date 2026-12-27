import sys;sys.path.insert(0,'par')
from tuo import *
W,H=(int(x) for x in (sys.argv[2:4] or (390,844)));i=sys.argv[1]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    s=lambda n:pg.screenshot(path=f'par/im/{i}_{n}.png')
    tap=lambda q:pg.locator(q).first.tap(no_wait_after=True)
    ev(f"zPolso=()=>{{}};localStorage.removeItem('sz_l_{i}');ZGIO['{i}']();0");w(4500);s('1')
    if pg.locator('#hPlay').count():
        tap('#hPlay');w(3800)
        for _ in range(6):
            pg.touchscreen.tap(W/2,300);w(900)
            if ev('!!(MATCH&&MATCH.started)'):break
        w(700)
    s('2');ev("if(MATCH){MATCH.hold=0;MATCH.queued=[];MATCH.pending={type:'A'};MATCH.pendingT=.1;}0")
    for _ in range(80):
        if ev("st")=='aim':break
        w(80)
    w(500);s('3')
    try:ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();strike.vx*=.2;0")
    except Exception as x:print(str(x)[:100])
    w(900);s('4');print(i,e[:2]);b.close()
