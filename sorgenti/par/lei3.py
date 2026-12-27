import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(800)
    for n in (1,19):
        ev(f"(()=>{{CAR=zLgNuova();const C=CAR;while(C.round<{n}){{for(const g of C.fx[C.round].games){{const R=g.r||[2,1];g.hg=R[0];g.ag=R[1];}}C.round++;}}carSave();carHome();}})();0");w(1200)
        pg.locator('#lgB').tap();w(2800);pg.screenshot(path=f'par/o/P{W}_{n}.png');i=ev("ZSFD[1].L.findIndex(x=>x.id==='lei2016')");pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1500);pg.screenshot(path=f'par/o/Q{W}_{n}.png')
        print(pg.evaluate("[...document.querySelectorAll('.zfd .av')].map(e=>{const r=e.getBoundingClientRect(),q=e.closest('.ri').getBoundingClientRect();return [e.textContent,r.left>=q.left-2,r.right<=q.right+2]})"))
        pg.locator('.zfd .sk .x').tap();w(500);pg.locator('.zfd .bk').tap();w(1800)
    print(e);b.close()
