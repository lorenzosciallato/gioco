# quanto e' fuori posto il portiere quando parte un tiro (mio o del compagno) e quanto rende
import sys,json
from playwright.sync_api import sync_playwright
JS="""((cat,N,E)=>{const g=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return(u-3)/.707};CATEGORIA=cat;CAR.cur={home:true,passes:0,fails:0,chances:0,selfish:0,lg:0,sh:0,dr:0};newMatch();MATCH.started=true;STAT.potenza=STAT.tecnica=30;
 const o={},S=(k,off,ok)=>{const q=o[k]=o[k]||{n:0,gol:0,fuori:0,gFuori:0,m:0};q.n++;q.gol+=ok;q.m+=off;if(off>1.3){q.fuori++;q.gFuori+=ok}};
 const id=x=>clamp(GX+(x-GX)*.1,GX-2,GX+2);let LS=null;const T={};
 for(let i=0;i<N;i++){const type=pickType();MATCH.hold=0;newMoment(type,false);if(M.half!=='opp')continue;T[M.type]=(T[M.type]||0)+1;
  const L=M.mates.filter(m=>m.y<M.ball.y+3),dg=Math.hypot(M.ball.x-GX,M.ball.y);let pas=L.length&&(type==='B'||type==='C'||dg>24||Math.random()<.4),tx,ty=0;if(pas){const D=m=>Math.min(20,...M.defs.map(d=>Math.hypot(d.x-m.x,d.y-m.y)));const m=L.slice().sort((a,b)=>D(b)-D(a))[0];tx=m.x;ty=m.y}else tx=GX+(M.ball.x>GX?-1:1)*(POST-1.1);
  const u0=Math.hypot(tx-M.ball.x,ty-M.ball.y),o0=Math.abs(M.keeper.x-id(M.ball.x)),DD=M.type;aim={sx:0,sy:0,cx:0,cy:0,power:clamp((pas?clamp(u0/38,.3,.9):.85)+.08*E*g(),.2,1),ang:Math.atan2(ty-M.ball.y,tx-M.ball.x)+camRot+.035*E*g(),dPow:.8,dAng:null,maxed:false,active:false};classify();M.pressing=false;
  strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:type==='E',volley:type==='G',hit:null};M.scissor=false;st='hit';doKick(clamp(.2*E*g(),-1,1),clamp((pas?(type==='B'?.45:0):.12)+.2*E*g(),-1,1),false);
  let j=0,sh=null,pa=null;while(st==='fly'&&j<1800){const a=M.auto;const kx=M.keeper.x,bx=M.ball.x;update(1/60);if(!a&&M.auto&&sh==null){sh=Math.abs(kx-id(bx))}j++}
  const ok=res&&res.kind==='goal'?1:0;if(!pas)S('mio '+(DEAD[DD]?'piazzato':dg<16?'vicino':'lontano'),o0,ok);else if(sh!=null)S('compagno',sh,ok);else S('passaggio perso',0,ok);st='comm';res=null}
 for(const k in o){const q=o[k];o[k]=`n ${q.n} gol ${(100*q.gol/q.n).toFixed(0)}% scarto ${(q.m/q.n).toFixed(2)}m fuoriposto ${(100*q.fuori/q.n).toFixed(1)}% (gol ${(100*q.gFuori/(q.fuori||1)).toFixed(0)}%)`}return o})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
    for q in ((0,0),(.05,.1),(.1,.1),(.1,.2),(.15,.25)):
        pg.evaluate(f'window.ZQ0={q[0]};window.ZQ1={q[1]};0')
        print(q,' | '.join(c+' '+ev(JS+f"({json.dumps(c)},1000,1)")['compagno'] for c in ('Terza Categoria','Eccellenza','Serie A')),flush=True)
    b.close()
