import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zRgVia();0");w(5500);ev("ZTIFO.ev=()=>{};0")
    print(ev(r"""(()=>{const O={},F=zRgMio;const upd=dt=>update(dt);
     for(const [nome,cat] of [['serie A','Serie A'],['terza','Terza Categoria']])for(const [t,dx] of [['centrale',.4],['medio',2.4],['angolato',3.7]]){let g=0,N=200;CATEGORIA=cat;for(let i=0;i<N;i++){newMoment('P');M.mates.length=0;M.defs.length=0;const b=M.ball,s=Math.random()<.5?-1:1,tx=GX+s*dx,sp=22;const dd=Math.hypot(tx-b.x,b.y);b.vx=(tx-b.x)/dd*sp;b.vy=-b.y/dd*sp;b.vz=3;b.z=.1;const K=M.keeper;K.react=(K.slow*.96+rand(-.08,.1))/(KQ[cat]*zDif(.88,1.1))-.15;K.sv=1.2;M.kicked=true;M.t=0;M.pastKeeper=false;st='fly';K.ind='s';let q=0;while(st==='fly'&&q++<200)upd(.0167);if(res&&res.kind==='goal')g++;{const k_=(res?res.kind+'/'+res.sub:st+q);O['_'+k_]=(O['_'+k_]||0)+1;}res=null;}O[nome+' '+t]=Math.round(100*g/N)+'% gol';}
     return JSON.stringify(O);})()"""),e);b.close()
