import sys;sys.path.insert(0,'par')
from tuo import *
i=sys.argv[1]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,360,635);w=pg.wait_for_timeout
    pg.evaluate("()=>{const o=AudioBufferSourceNode.prototype.start;window.__s=[];AudioBufferSourceNode.prototype.start=function(...a){__s.push(this.buffer.duration.toFixed(1)+(this.loop?'L':''));return o.apply(this,a)}}")
    if i=='scl2026':ev("localStorage.removeItem('sz_l_scl2026');zLgApri('scl2026',1);0");w(1500);pg.locator('#hPlay').tap(no_wait_after=True);w(3500);pg.touchscreen.tap(180,298)
    else:ev(f"zDrVia(0,'{i}');0")
    w(7500);print(i,'inizio',pg.evaluate("__s.splice(0)"),ev("JSON.stringify(ZTIFO.stato)"))
    ev("MATCH.hold=0;MATCH.queued=[];MATCH.pending={type:'A'};MATCH.pendingT=.1;0")
    for _ in range(80):
        if ev("st")=='aim':break
        w(80)
    w(700);ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();0");w(300);ev("strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");w(500);print('calcio',pg.evaluate("__s.splice(0)"))
    ev("if(!M.goalIn&&st!=='comm'){st='fly';M.auto=false;M.kicked=true;goal();}0");w(1500);print('gol',pg.evaluate("__s.splice(0)"),e);b.close()
