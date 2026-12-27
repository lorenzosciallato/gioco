# ascolto con le misure: si gioca davvero e si registra il volume che esce, ogni 40 ms
from playwright.sync_api import sync_playwright
import sys,numpy as np,json
from PIL import Image,ImageDraw
cat=sys.argv[1];sec=int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(2600)
    ev("""(()=>{const C=SND.ctx,a=C.createAnalyser();a.fftSize=2048;a.smoothingTimeConstant=0;SND.efx.connect(a);const d=new Float32Array(2048);window.RG=[];window.EV=[];const o=sfx;setInterval(()=>{a.getFloatTimeDomainData(d);let e=0,m=0;for(const x of d){e+=x*x;m=Math.max(m,Math.abs(x))}RG.push([C.currentTime,10*Math.log10(e/2048+1e-9),st,m])},40);return 0})()""")
    ev("CAR.cat=%s;0"%json.dumps('Terza Categoria'));ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");ev("CATEGORIA=%s;0"%json.dumps(cat));pg.wait_for_timeout(200)
    for _ in range(12):pg.wait_for_timeout(250);ev("CATEGORIA=%s;0"%json.dumps(cat))
    ev("sfx('fischio');MATCH.started=true;0")
    for i in range(sec*2):
        pg.wait_for_timeout(500);ev("""(()=>{MATCH.halftime=false;if(st==='aim'&&!window.zz){window.zz=1;setTimeout(()=>{window.zz=0;if(st!=='aim')return;const s=M.ball.x>GX?-1:1,L=M.mates.filter(m=>m.y<M.ball.y);const t=M.half==='opp'?[GX+s*(POST-1.2),0]:L.length?[L[0].x,L[0].y]:[GX,0];aim={sx:0,sy:0,cx:0,cy:0,power:.85,ang:Math.atan2(t[1]-M.ball.y,t[0]-M.ball.x)+camRot,dPow:.8,dAng:null,maxed:false,active:false};classify();startStrike();setTimeout(()=>{if(st==='strike'){strike.hit={u:.05,v:.1,px:0,py:0,t:.4,sn:sfx('colpo')};st='hit'}},1100)},900)}if(st==='result'&&res&&res.t>2.2)backToComm();return 0})()""")
    R=pg.evaluate('RG');fine=ev("[MATCH.min,score.h,score.a,JSON.stringify(ZTIFO.stato)]");print(cat,fine,e);b.close()
t0=next(i for i,r in enumerate(R) if r[1]>-60);R=R[t0+12:];d=np.array([r[1] for r in R]);T=np.array([r[0] for r in R])-R[0][0]
sm=np.convolve(d,np.ones(8)/8,'same')[8:-8];print('piu basso',round(sm.min(),1),'mediana',round(np.median(d),1),'forte',round(np.percentile(d,98),1),'picco',max(r[3] for r in R))
for s in ('comm','aim','strike','hit','fly','result'):
    q=[r[1] for r in R if r[2]==s];
    if q:print('  ',s,round(np.median(q),1),'min',round(np.percentile(q,3),1),'max',round(max(q),1))
im=Image.new('RGB',(1500,150),'#111');g=ImageDraw.Draw(im);col={'comm':'#223','aim':'#143','strike':'#632','hit':'#632','fly':'#255','result':'#424'}
for a,r in zip(T,R):x=a/T[-1]*1500;g.line((x,0,x,150),fill=col.get(r[2],'#111'))
g.line([(a/T[-1]*1500,150-max(0,x+50)*3) for a,x in zip(T,d)],fill='#ff0');im.save(f'par/mis_{cat.split()[0]}_{cat[-1]}.png')
