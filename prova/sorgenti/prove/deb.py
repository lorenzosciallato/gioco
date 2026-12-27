import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);w=pg.wait_for_timeout;er=[];pg.on('response',lambda r:print('MANCA',r.url) if r.status==404 else 0);pg.on('pageerror',lambda x:er.append((x.stack or str(x))[:900]));pg.on('console',lambda m:0)
    ev("ZGIO['col1999']();0");w(4500)
    for t in range(14):
        pg.touchscreen.tap(195,420);w(900);s=ev("st+' '+(ZRG?JSON.stringify([ZRG.a.length,ZRG.b.length]):'-')")
        print(s,end=' | ')
        if er:break
    pg.screenshot(path='par/im/deb.png');print(er[:2],e[:1]);b.close()
