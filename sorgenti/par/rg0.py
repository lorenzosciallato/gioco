import sys;sys.path.insert(0,'par')
from tuo import *
import json as j
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zZaVia(0);0");w(1500);ev("MATCH.pending=null;newMoment('P');M.mates.length=0;M.defs.length=0;st='aim';0");w(900);pg.screenshot(path='par/o/R0.png')
    print(ev("JSON.stringify([W,H,S,ZOOM,wx(GX-3.66),wx(GX+3.66),wy(0),wy(11),st])"))
    x=j.loads(ev("JSON.stringify([wx(M.ball.x),wy(M.ball.y),W])"));s=360/x[2]
    pg.mouse.move(x[0]*s,x[1]*s);pg.mouse.down();pg.mouse.move(x[0]*s+20,x[1]*s+90,steps=6);w(200);pg.screenshot(path='par/o/R1.png');pg.mouse.up();w(500);print(ev("st"));pg.screenshot(path='par/o/R2.png')
    pg.mouse.click(180,330);w(350);pg.screenshot(path='par/o/R3.png');print(ev("st"));w(300);pg.screenshot(path='par/o/R4.png');w(500);pg.screenshot(path='par/o/R5.png');print(e);b.close()
