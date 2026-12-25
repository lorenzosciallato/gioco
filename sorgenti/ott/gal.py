# galline: foto delle fasi, sfondo fermo, errori
import sys,cv2,numpy as np
from playwright.sync_api import sync_playwright
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.add_init_script("window.__m=[];const o=AudioBufferSourceNode.prototype.stop;AudioBufferSourceNode.prototype.stop=function(...a){if(this.buffer.duration>30)__m.push('stop');return o.apply(this,a)};const u=AudioContext.prototype.suspend;AudioContext.prototype.suspend=function(){__m.push('sosp');return u.apply(this)};const c=AudioContext.prototype.close;AudioContext.prototype.close=function(){__m.push('chiuso');return c.apply(this)}")
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);ev("zScene('m2',0);0");pg.wait_for_timeout(900);I=[];sh=lambda:I.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
    ev("ZMNI.g={n:4,t:performance.now()};zMini('g');0");pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.prova)')",timeout=30000);g="ZMAI.prova"
    for t in(1500,3000,2600,3000,2500,2500,2000,2600):pg.wait_for_timeout(t);sh()
    pg.wait_for_function("window.__ev('ZMAI.prova.stato===\"gioco\"&&ZMAI.prova.batt')",timeout=30000)
    ev("(()=>{const g=ZMAI.prova;let n=0;window.__sp=setInterval(()=>{n++;g.fuoco(true);g.lev(Math.sin(n*.05)>0?1:-1);g.N.inv=9;g.N.colpo=-1},50)})();0")
    # lo sfondo: la tela di sotto deve essere identica fra un istante e l'altro
    S=[]
    for i in range(6):pg.wait_for_timeout(500);S.append(pg.evaluate("(()=>{const c=document.querySelector('.zmini [data-z=cb]'),x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<x.length;i+=97)h=(h*31+x[i])|0;return h+'/'+c.getBoundingClientRect().top+'/'+c.width})()"))
    sh();print('sfondo uguale',len(set(S))==1,S[0]);n=ev(g+".mette({uccidi:1});1");pg.wait_for_timeout(5500);sh();print('livello',ev(g+".onda"))
    pg.evaluate("clearInterval(__sp)");ev("(()=>{const g=ZMAI.prova;g.N.inv=0;g.fuoco(false);g.mette({vite:1});g.guano.push({x:g.N.x,y:g.N.y-60,v:300,a:0,ph:1});return 0})()");pg.wait_for_function("window.__ev('ZMAI.prova.stato===\"fine\"')",timeout=9000);pg.wait_for_timeout(700);sh();pg.locator('.zmini [data-z=es]').click();pg.wait_for_timeout(1300);sh();print('chiuso',ev('ZMAI'),'musica',ev('SND.ctx.state+!!SND.cur'),pg.evaluate('__m'),'immagini nascoste',ev("[...zSc.querySelectorAll('img')].filter(i=>i.style.visibility==='hidden').length"),e)
w=310;I=[cv2.resize(i,(w,int(w*H/W)),interpolation=cv2.INTER_AREA) for i in I]
while len(I)%6:I.append(I[0]*0)
cv2.imwrite('ott/g%d.png'%W,np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
