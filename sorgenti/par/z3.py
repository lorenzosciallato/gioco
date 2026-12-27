import sys;sys.path.insert(0,'par')
from tuo import *
W,H=360,635
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(1000)
    ev("zZaVia(1);0");w(3600);pg.screenshot(path='par/o/z3a.png');pg.touchscreen.tap(W/2,H/2);w(500);ev("MATCH.speed=3;0")
    for i in range(45):
        print(ev("st+'|'+(MATCH?MATCH.min+'|h'+(MATCH.hold||0).toFixed(1)+'|p'+JSON.stringify(MATCH.pending)+JSON.stringify(MATCH.plan):'')+'|'+(M?M.type:'')+(res?JSON.stringify(res):'')"),end=' ; ')
        if ev("st")=='aim':
            ev("M.auto=false;M.kicked=true;goal();0" if i<14 else "M.kicked=true;fail('Fuori');0")
        w(400)
    print(e);pg.screenshot(path='par/o/z3b.png');b.close()
