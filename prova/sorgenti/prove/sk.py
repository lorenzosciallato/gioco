import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);w=pg.wait_for_timeout
    for i in sys.argv[1:]:
        g=ev(f"ZSFD.findIndex(g=>g.L.some(x=>x.id==='{i}'))");k=ev(f"ZSFD[{g}].L.findIndex(x=>x.id==='{i}')")
        ev(f"ZSFQ=1;ZSFP={g};showModePicker();setTimeout(zSfApri,90);0");w(2800);pg.locator(f'.zfd [data-x="{g}.{k}"]').first.tap(no_wait_after=True);w(1500);w(1500);pg.screenshot(path=f"par/im/sk_{i}.png");pg.locator(".zfd .sk .x").tap(no_wait_after=True);w(700);ev("document.querySelector(\".zfd\").fuori();0");w(500)
    print(e[:2]);b.close()
