# una partita intera giocata da sola: quanto passa tra un'azione e l'altra, e dove va il tempo
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':700},device_scale_factor=1,has_touch=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1200)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(800);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()")
    ev("""(()=>{window.__L=[];let ps='',t0=0;const f=()=>{const t=performance.now();if(st!==ps){__L.push([st,(t/1000).toFixed(2),MATCH&&MATCH.min,M&&M.type,res&&(res.sub||res.text)]);ps=st;t0=t}
      if(st==='aim'&&t-t0>1300){const m=M.mates.length&&Math.random()<.5?M.mates[0]:null,tx=m?m.x:GX+(Math.random()-.5)*6,ty=m?m.y:0;aim={sx:0,sy:0,cx:0,cy:0,power:m?.65:.9,ang:Math.atan2(ty-M.ball.y,tx-M.ball.x)+camRot,dPow:.8,dAng:null,maxed:false,active:false};classify();startStrike()}
      else if(st==='strike'&&t-t0>200&&strike.x>W*.2&&strike.x<W*.8&&strike.y>0){strike.hit={u:0,v:.1,px:strike.x,py:strike.y,t:.4,mis:false,high:false};st='hit'}
      if(MATCH&&MATCH.halftime&&t-(window.__h||t)>1200)0;requestAnimationFrame(f)};f();return 0})()""")
    pg.wait_for_timeout(2600);ev('MATCH.started=true;0')
    for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 75):
        pg.wait_for_timeout(1000)
        if ev("MATCH&&MATCH.halftime"):ev("MATCH.halftime=false;0")
        if ev("st")=='final':break
    L=pg.evaluate('__L');from collections import defaultdict
    D=defaultdict(float);s=None;T=[]
    for a,n in zip(L,L[1:]):D[a[0]]+=float(n[1])-float(a[1]);T+=[float(a[1])] if a[0]=='aim' else []
    print('azioni',len(T),'intervalli',[round(y-x,1) for x,y in zip(T,T[1:])]);print({k:round(v/max(1,len(T)),1) for k,v in D.items()},'velocita',ev('MATCH.speed'));print([x for x in L if x[0]=='result'][:12],e)
