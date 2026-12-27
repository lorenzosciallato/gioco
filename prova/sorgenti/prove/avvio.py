import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);w=pg.wait_for_timeout;pg.screenshot(path='par/im/a0.png')
    ev("zSfApri();0");w(5000);pg.screenshot(path='par/im/a1.png');print(ev("document.querySelectorAll('.zfd').length"),e[:5])
    try:
        pg.locator('.zfd [data-x="0.0"]').first.tap(no_wait_after=True);w(2500);pg.screenshot(path='par/im/a2.png')
    except Exception as x:print(str(x)[:200])
    print(e[:5]);b.close()
