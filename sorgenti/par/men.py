import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    for W,H in((360,635),(320,560),(412,860)):
        b,c,pg,e,ev=apri(p,W,H);pg.wait_for_timeout(3500);pg.screenshot(path=f'par/o/men{W}.png');b.close()
