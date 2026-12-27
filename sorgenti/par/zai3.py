import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zZaVia(0);0");w(1500)
    print(ev(r"""(()=>{const R={},Y=[];for(let i=0;i<1500;i++){const t=pickType();newMoment(t);R[t]=(R[t]||0)+1;Y.push(M.ball.y);if(M.half==='own')R.own=(R.own||0)+1;}
      const F={};for(let i=0;i<300;i++){MATCH.pending=null;afterFoul('us',GX+Math.random()*30-15,2+Math.random()*34);const k=MATCH.pending?MATCH.pending.type:'niente';F[k]=(F[k]||0)+1;}
      return JSON.stringify([R,'palla da',Math.min(...Y).toFixed(1),'a',Math.max(...Y).toFixed(1),'metri; falli',F]);})()"""),e);b.close()
