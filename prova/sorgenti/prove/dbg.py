import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);w=pg.wait_for_timeout;pg.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None)
    print(ev(sys.argv[1]));w(1500);print(ev(sys.argv[2]) if len(sys.argv)>2 else '');print(e);b.close()
