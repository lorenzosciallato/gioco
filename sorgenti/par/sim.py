# migliaia di azioni giocate da un giocatore "umano" (mira e tocco imprecisi): vecchio contro nuovo
import sys,json
from playwright.sync_api import sync_playwright
P=sys.argv[1].split(',') if len(sys.argv)>1 else ['vecchio','dbg'];N=int(sys.argv[2]) if len(sys.argv)>2 else 250
JS="""(()=>{const R={},g=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return(u-3)/.707};const oldD=draw;
 for(const cat of ['Terza Categoria','Serie D','Serie A'])for(const pot of [cat==='Terza Categoria'?0:cat==='Serie D'?50:85]){CATEGORIA=cat;STAT.potenza=pot;STAT.tecnica=pot;
  for(const cosa of (window.COSE||['tiro','passaggio']))for(const type of ['A','B','C','E','G']){if(cosa==='tiro'&&(type==='B'||type==='C'))continue;const o={};let T=0,n=0;
   for(let k=0;k<NN;k++){MATCH.hold=99;MATCH.speed=1;st='comm';newMoment(type,false);if(M.half!=='opp')continue;let tx,ty=0;if(cosa==='tiro'){const s=M.ball.x>GX?-1:1;tx=GX+s*(POST-1.1)}else{const L=M.mates.filter(m=>m.y<M.ball.y+3);if(!L.length)continue;const m=L[0];tx=m.x;ty=m.y}
     aim={sx:0,sy:0,cx:0,cy:0,power:clamp((cosa==='tiro'?.85:.62)+.08*g(),.2,1),ang:Math.atan2(ty-M.ball.y,tx-M.ball.x)+camRot+.035*g(),dPow:.8,dAng:null,maxed:false,active:false};classify();M.pressing=false;
     const u=clamp(.22*g(),-1,1),v=clamp((cosa==='tiro'?.12:type==='B'?.45:0)+.22*g(),-1,1);strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:type==='E',volley:type==='G',hit:null};M.scissor=false;st='hit';doKick(u,v,false);
     let i=0;while(st==='fly'&&i<900){update(1/60);i++}T+=i/60;n++;const k_=st!=='result'?st:(res.kind==='goal'?(res.assist?'assist':'gol'):res.sub||res.text);o[k_]=(o[k_]||0)+1;st='comm';res=null}
   for(const q in o)o[q]=Math.round(o[q]/n*100);R[cat+' '+cosa+' '+type]=[+(T/n).toFixed(2),Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,5).map(q=>q.join(' ')).join(', ')]}}return R})()"""
with sync_playwright() as p:
    b=p.chromium.launch();O={}
    for f in P:
        pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto(f'http://localhost:8133/{f}.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
        O[f]=ev(JS.replace('NN',str(N)));print(f,e);pg.close()
    for k in O[P[0]]:
        for f in P:print(f'{k:28s}' if f==P[0] else ' '*28,f'{f:8s}',O[f][k][0],O[f][k][1])
