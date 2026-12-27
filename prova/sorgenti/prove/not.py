import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);ev("ZGIO['mln2005']();0");pg.wait_for_timeout(3000)
    print(ev("JSON.stringify([zMondo(),zCasa(),zSid(),zFlu(),zBn(),z82(),st,LHOST&&LHOST.name,TRIAL])"));print(ev("ZKX[zSid()]"));ev("buildPitchTex();buildPitchCache();0");pg.wait_for_timeout(800);pg.screenshot(path='cat/o.png');b.close()
