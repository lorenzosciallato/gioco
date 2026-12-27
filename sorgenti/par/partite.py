# partite intere giocate da un giocatore "umano": occasioni e gol per rapporto coi compagni, scarpe, bravura
import sys,json
from playwright.sync_api import sync_playwright
F=sys.argv[1];N=int(sys.argv[2]);CASI=json.loads(sys.argv[3])
JS="""((c,N)=>{const g=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return(u-3)/.707};const E=c.err||1;
 const b0=c.b||0;const o={occ:0,mieocc:0,gol:0,ass:0,gf:0,ga:0,gaC:0,aOcc:0,hOcc:0,w:0,d:0,l:0,opp:0,own:0,fail:0};CATEGORIA=c.cat||'Terza Categoria';
 for(let q=0;q<N;q++){CAR.rel.team=c.team;CAR.energy=100;CAR.cur={home:q%2===0,bench:false,passes:0,fails:0,chances:0,selfish:0,lg:0,sh:0,dr:0};STAT.potenza=c.pot;STAT.tecnica=c.tec;STRDIFF=c.sd||0;newMatch();MATCH.started=true;MATCH.speed=3;CAR.cur.home?0:0;let guard=0;
  while(!MATCH.over&&guard++<900){MATCH.halftime=false;MATCH.hold=0;
   if(MATCH.pending){const p=MATCH.pending;MATCH.pending=null;st='comm';newMoment(p.type,p.big);if(p.fwd)M.fwd=1;o.occ++;const type=M.type,opp=M.half==='opp';o[opp?'opp':'own']++;let tx,ty=0,cosa='tiro';const L=M.mates.filter(m=>m.y<M.ball.y+3);
     const dg=Math.hypot(M.ball.x-GX,M.ball.y);if(!opp||(L.length&&(type==='B'||type==='C'||dg>24||dg>15&&Math.random()<.5))){cosa='passaggio'}
     if(cosa==='tiro'){const s=M.ball.x>GX?-1:1;tx=GX+s*(POST-1.1)}else{const LL=L.length?L:M.mates;if(!LL.length){tx=GX}else{const D=m=>Math.min(20,...M.defs.map(d=>Math.hypot(d.x-m.x,d.y-m.y)));const m=LL.slice().sort((a,b)=>D(b)-D(a))[0];tx=m.x;ty=m.y;}}
     const u0=Math.hypot(tx-M.ball.x,ty-M.ball.y);
     aim={sx:0,sy:0,cx:0,cy:0,power:clamp((cosa==='tiro'?.85:clamp(u0/38,.3,.9))+.08*E*g(),.2,1),ang:Math.atan2(ty-M.ball.y,tx-M.ball.x)+camRot+.035*E*g(),dPow:.8,dAng:null,maxed:false,active:false};classify();M.pressing=false;
     const u=clamp(.2*E*g(),-1,1),v=clamp((cosa==='tiro'?.12:type==='B'?.45:0)+.2*E*g(),-1,1);strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:type==='E',volley:type==='G',hit:null};M.scissor=false;st='hit';doKick(u,v,false);
     let i=0;while(st==='fly'&&i<1800){update(1/60);i++}if(st!=='result'){st='comm';res=null;continue}const a0=score.a;if(res.kind==='fail'||res.counter)o.fail++;backToComm();continue}
   MATCH.lines=[];const a1=score.a,h1=score.h;advanceMinute();for(const l of MATCH.lines){if(l.min==null||l.min===45||l.min>=90)continue;if(/Contropiede/.test(l.text))o.aC=(o.aC||0)+1;else if(l.team==='a')o.aOcc++;else if(l.team==='h'&&!MATCH.pending)o.hOcc++;}o.gaSim=(o.gaSim||0)+score.a-a1;o.gfSim=(o.gfSim||0)+score.h-h1}
  o.gf+=score.h;o.ga+=score.a;o.gol+=gol;o.ass+=assist;score.h>score.a?o.w++:score.h<score.a?o.l++:o.d++;}
 for(const k in o)o[k]=+(o[k]/N).toFixed(2);return o})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto(f'http://localhost:8133/{F}.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
    for c in CASI:print(json.dumps(c),'\n   ',json.dumps(ev(JS+f"({json.dumps(c)},{N})")).replace('"',''),flush=True)
    print(e[:3])
