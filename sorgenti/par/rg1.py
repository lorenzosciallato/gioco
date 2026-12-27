import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zZaVia(0);0");w(1500);ev("""MATCH.pending=null;M=null;zZaScena();0""");w(600)
    ev("""ZOOM=2.5;S=zScala()*2.5;M.mates=[];M.defs=[];const kk=mk(GX+.4,12.6,HOME);kk.face=0;kk.vy=-5;kk.moving=true;kk.phase=2;M.defs.push(kk);M.ball={x:GX,y:11,z:0,vx:0,vy:0,vz:0,rot:0,curve:0,ct:0};M.keeper.dive=1;M.keeper.diveT=.25;M.keeper.lift=.6;M.zz={t:0,f:9,tut:[],ar:kk,mio:kk,br:[]};window.__z=zZaUp;0""") if 0 else None
    pg.evaluate("1")
    print(ev("""(()=>{ZOOM=2.5;S=zScala()*2.5;camX=GX;M.mates=[];M.defs=[];const kk=mk(GX+.6,12.2,HOME);kk.face=0;kk.vy=-6;kk.moving=true;kk.phase=2;M.defs.push(kk);M.ball.x=GX;M.ball.y=11;Object.assign(M.keeper,{x:GX+1,dive:1,diveT:.25,lift:.6});M.zz.t=-1e9;M.zz.f=0;M.zz.c0=-7;M.zz.br=[];camTop=-7;return S})()"""));w(700);pg.screenshot(path='par/o/Z0.png');print(e);b.close()
