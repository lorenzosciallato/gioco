# python3 par/lo.py W H id id ...   [storia=1 nell'ambiente apre la storia]
import sys,os;sys.path.insert(0,'par')
from vero import *
W,H=int(sys.argv[1]),int(sys.argv[2]);ST=os.environ.get('storia')
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    for i in sys.argv[3:]:
        if ev(f"ZSFD.findIndex(g=>g.L.some(x=>x.id==='{i}'))")<0:print('manca',i);continue
        g=ev(f"ZSFD.findIndex(g=>g.L.some(x=>x.id==='{i}'))");k=ev(f"ZSFD[{g}].L.findIndex(x=>x.id==='{i}')")
        ev(f"ZSFQ=1;ZSFP={g};showModePicker();setTimeout(zSfApri,90);0");w(1500)
        if not ev("!!document.querySelector('.zfd')"):ev("zSfApri();0");w(1500)
        pg.wait_for_selector(f'.zfd.ok [data-x="{g}.{k}"]',timeout=20000);w(600);pg.locator(f'.zfd [data-x="{g}.{k}"]').first.tap(no_wait_after=True);w(2600)
        if ST:pg.locator(".zfd .sk .zl-s").tap(no_wait_after=True);w(1200)
        pg.screenshot(path=f"par/im/v_{i}_{W}{'s' if ST else ''}.png")
        if ST:pg.locator(".zfd .sk .zl-r").tap(no_wait_after=True,position={'x':5,'y':5});w(500)
        pg.locator(".zfd .sk .x").tap(no_wait_after=True);w(600);ev("document.querySelector(\".zfd\").fuori();0");w(400)
    print(e[:3]);b.close()
