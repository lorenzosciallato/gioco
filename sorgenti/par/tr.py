# cerca, per distanza, il colpo che segna di piu' (punto toccato, bersaglio) con mira precisa
from playwright.sync_api import sync_playwright
import json,sys
J="""((cat,pot,D,N)=>{CATEGORIA=cat;STAT.potenza=STAT.tecnica=pot;const R=[];
 const uno=(u,v,tg)=>{let g=0,sv=0;for(let i=0;i<N;i++){let k=0;do{newMoment('A',false);k++}while(k<60&&(Math.abs(Math.hypot(M.ball.x-GX,M.ball.y)-D)>2.5));MATCH.hold=0;const s=M.ball.x>GX?-1:1,tx=GX+s*tg*POST,d=Math.hypot(tx-M.ball.x,M.ball.y);
   // compensa l'effetto: prova a vuoto senza avversari e corregge l'angolo
   let ang=Math.atan2(-M.ball.y,tx-M.ball.x);const S0={d:M.defs,m:M.mates,k:Object.assign({},M.keeper),b:Object.assign({},M.ball)},uu=u*s;
   const prep=a=>{aim={sx:0,sy:0,cx:0,cy:0,power:1,ang:a+camRot,dPow:1,dAng:null,maxed:false,active:false};classify();M.pressing=false;strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:false,volley:false,hit:null};M.scissor=false;st='hit';doKick(uu,v,false)};
   for(let c=0;c<2;c++){M.defs=[];M.mates=[];prep(ang);let b=M.ball,n=0;M.keeper.x=GX+60;while(b.y>.5&&n++<400&&st==='fly')physics(1/60);const ex=b.x-tx;ang+=Math.atan2(-S0.b.y,tx-S0.b.x)-Math.atan2(-S0.b.y,tx+ex-S0.b.x);Object.assign(M.ball,S0.b);st='aim';res=null;M.kicked=false;M.trail=[];}
   M.defs=S0.d;M.mates=S0.m;Object.assign(M.keeper,S0.k);M.t=0;prep(ang+(Math.random()-.5)*.02);let j=0;while(st==='fly'&&!M.auto&&j<900){update(1/60);if(M.parried){sv++;break}j++}if(res&&res.kind==='goal'&&!M.auto)g++;else if(res&&res.sub==='Parato')sv++;st='comm';res=null}return [g/N,sv/N]};
 for(const u of[-.9,-.5,0,.5,.9])for(const v of[-.6,0,.35,.7,.95])for(const tg of[.6,.88]){const q=uno(u,v,tg);R.push([u,v,tg,+q[0].toFixed(2),+q[1].toFixed(2)])}
 R.sort((a,b)=>b[3]-a[3]);return R.slice(0,6)})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9500);pg.locator('#mCar').click();pg.wait_for_timeout(1500)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3500);ev("MATCH.started=true;0")
    J3=J.replace("let j=0;while(st==='fly'&&!M.auto&&j<900){update(1/60);","let j=0;const TT=[];while(st==='fly'&&!M.auto&&j<900){update(1/60);if(j%6==0)TT.push([+M.ball.y.toFixed(1),+M.ball.z.toFixed(2),+(M.ball.x-GX).toFixed(2),+(M.keeper.x-GX).toFixed(2),M.keeper.dive,+(M.keeper.lift||0).toFixed(2),+M.keeper.react.toFixed(2)]);").replace("st='comm';res=null}return [g/N,sv/N]","window.TT=[TT,res&&res.kind,res&&res.sub];st='comm';res=null}return [g/N,sv/N]").replace("[-.9,-.5,0,.5,.9]","[0]").replace("[-.6,0,.35,.7,.95]","[.7]").replace("[.6,.88]","[.6]")
    for k in range(3):print(ev(J3+"('Terza Categoria',30,23,1)"));t=pg.evaluate("TT");print(t[1:]);[print('   ',x) for x in t[0]]
    b.close()
