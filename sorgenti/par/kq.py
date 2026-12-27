# esiti dei tiri nel nostro gioco per tipo, con giocatore piu' o meno preciso
import sys,json
from playwright.sync_api import sync_playwright
JS="""((cat,N,E,pot,mira)=>{const g=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return(u-3)/.707};CATEGORIA=cat;CAR.cur={home:true,passes:0,fails:0,chances:0,selfish:0,lg:0,sh:0,dr:0};newMatch();MATCH.started=true;STAT.potenza=STAT.tecnica=pot;const o={};
 for(let i=0;i<N;i++){const type=pickType();MATCH.hold=0;newMoment(type,false);if(M.half!=='opp')continue;
  const L=M.mates.filter(m=>m.y<M.ball.y+3),dg=Math.hypot(M.ball.x-GX,M.ball.y);let pas=L.length&&(type==='B'||type==='C'||dg>34),tx,ty=0;if(pas){const D=m=>Math.min(20,...M.defs.map(d=>Math.hypot(d.x-m.x,d.y-m.y)));const m=L.slice().sort((a,b)=>D(b)-D(a))[0];tx=m.x;ty=m.y}else{const s=M.ball.x>GX?-1:1;tx=GX+s*(POST-mira)}
  const u0=Math.hypot(tx-M.ball.x,ty-M.ball.y);aim={sx:0,sy:0,cx:0,cy:0,power:clamp((pas?clamp(u0/38,.3,.9):.88)+.06*E*g(),.2,1),ang:Math.atan2(ty-M.ball.y,tx-M.ball.x)+camRot+.035*E*g(),dPow:.8,dAng:null,maxed:false,active:false};classify();M.pressing=false;
  const c=(pas?'P ':'T ')+(M.cat==='Colpi di testa'?'testa':dg<=17?'fino a 17m':dg<=23?'17-23m':dg<=30?'23-30m':'oltre 30m');
  strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:type==='E',volley:type==='G',hit:null};M.scissor=false;st='hit';doKick(clamp(.2*E*g(),-1,1),clamp((pas?(type==='B'?.45:0):.15)+.2*E*g(),-1,1),false);
  let j=0,par=0,leg=0;while(st==='fly'&&j<1800){update(1/60);if(M.parried&&!M.auto)par=1;if(M.postHit&&!M.auto)leg=1;j++}
  const q=o[c]=o[c]||{n:0,gol:0,par:0,fuori:0,muro:0,altro:0,pass:0,ass:0};q.n++;const k=res&&res.kind,s=res&&res.sub;
  if(M.auto){q.pass++;if(k==='goal')q.ass++}else if(k==='goal'&&!par&&!leg)q.gol++;else if(par||s==='Parato')q.par++;else if(s==='Fuori'||leg)q.fuori++;else if(s==='Intercettato'||s==='Spazzata')q.muro++;else q.altro++;st='comm';res=null}
 for(const k in o){const q=o[k];if(k[0]==='P')o[k]=`n ${q.n} riusciti ${(100*q.pass/q.n).toFixed(0)}% assist/riusciti ${(100*q.ass/(q.pass||1)).toFixed(0)}%`;else o[k]=`n ${q.n} gol ${(100*q.gol/q.n).toFixed(0)} parati ${(100*q.par/q.n).toFixed(0)} fuori/palo ${(100*q.fuori/q.n).toFixed(0)} muro ${(100*q.muro/q.n).toFixed(0)} altro ${(100*(q.altro+q.pass)/q.n).toFixed(0)}  parate su in porta ${(100*q.par/(q.par+q.gol||1)).toFixed(0)}`}return o})"""
CASI=json.loads(sys.argv[1]) if len(sys.argv)>1 else [["Terza Categoria",1500,.5,30,1.1],["Terza Categoria",1500,.25,30,.7],["Serie A",1500,.5,30,1.1]]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9500);pg.locator('#mCar').click();pg.wait_for_timeout(1500)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3500)
    for k,R,V in ((.85,.1,0),(.85,.2,0),(.85,.2,.2),(.9,.2,.3),(.9,.3,.4)):
        pg.evaluate(f'window.ZR={R};window.ZS={V};0')
        ev("KQ['Terza Categoria']=%s;0"%k);print('KQ',k,R,V)
        for E,mi in((.5,1.1),(.3,.7)):
            o=ev(JS+f"('Terza Categoria',1300,{E},30,{mi})");print('  precisione',E,' | '.join(f"{q[2:]}: "+' '.join(o[q].split()[2:6]) for q in sorted(o) if q[0]=='T'),'ass',o.get('P oltre 30m','')[-4:],flush=True)
    print(e[:3]);b.close()
