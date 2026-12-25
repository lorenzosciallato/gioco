import sys,cv2,numpy as np,time
from playwright.sync_api import sync_playwright
W,H=int(sys.argv[1]),int(sys.argv[2]);sc=sys.argv[3] if len(sys.argv)>3 else ''
INI="window.__s=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){__s.push(+this.buffer.duration.toFixed(2));return o.apply(this,a);};window.__stop=[];const q=AudioBufferSourceNode.prototype.stop;AudioBufferSourceNode.prototype.stop=function(...a){if(this.buffer.duration>30)__stop.push(1);return q.apply(this,a)}"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':W,'height':H});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:300]));pg.on('console',lambda m:e.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text else 0);pg.add_init_script(INI);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    F=[];cd=pg.context.new_cdp_session(pg);got=[]
    def fr(x):got.append((time.time(),x['data']));cd.send('Page.screencastFrameAck',{'sessionId':x['sessionId']})
    cd.on('Page.screencastFrame',fr)
    import base64
    fase=lambda f:pg.wait_for_function("f=>window.__ev('ZLO&&ZLO.gamba&&ZLO.gamba.fase')===f",arg=f,timeout=60000)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500)
    if sc:ev("zScene('%s',0);0"%sc);pg.wait_for_timeout(1000)
    for giro in(0,1):
        if not giro:cd.send('Page.startScreencast',{'format':'jpeg','quality':80,'maxWidth':W,'maxHeight':H,'everyNthFrame':1})
        t0=time.time();pg.locator('#mNew').click();fase('gelo');print('regione dopo',round(time.time()-t0,2),'s');pg.wait_for_timeout(500)
        if not giro:cd.send('Page.stopScreencast');E=[(t-t0,d) for t,d in got]
        C="()=>{const g=window.__ev('ZLO.gamba.prova');return g.centri().map((c,i)=>{const p=g.dove(c[0],c[1]),el=document.elementFromPoint(p[0],p[1]);return[p[0],p[1],g.quale(c[0],c[1])===i&&!!el&&el.dataset.z==='vo',g.R[i].n]})}"
        Q=pg.evaluate(C);print('regioni',sum(q[2] for q in Q),[q[3] for q in Q if not q[2]]);q=next(q for q in Q if q[3]==('Toscana' if giro else 'Friuli-Venezia Giulia'));n=pg.evaluate('__s.length')
        A=cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1);pg.mouse.click(q[0],q[1]);fase('taglia');pg.wait_for_timeout(700);T=cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1);fase('scelta');print('suoni',pg.evaluate('__s')[n:],'musica fermata',pg.evaluate('__stop.length'))
        pg.locator('.zlc .r').nth(6).click();pg.wait_for_timeout(400);B=cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1);print(ev("ZLO.dataset.reg+' / '+ZLO.dataset.cat"))
        pg.wait_for_timeout(900);pg.locator('.zlc [data-z=in]').click();pg.wait_for_timeout(1300);pg.locator('.zlc [data-z=in]').click();fase('gelo');pg.wait_for_timeout(500);pg.locator('.zlc [data-z=in]').click();S=[]
        for i in range(3):pg.wait_for_timeout(120);S.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
        pg.wait_for_timeout(900);S.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));print('chiusa',ev('ZLO===null'),pg.locator('#zLo').count(),pg.locator('.zmb').count(),e)
        if not giro:R=[A,T,B]+S
    k=np.linspace(0,1,1);ts=[0,.15,.3,.45,.55,.65,.75,.85,.95,1.05,1.15,1.25,1.3,1.35,1.4,1.45,1.5,1.6,1.7,1.9,2.2,2.6,3,3.4,3.8,4.2,4.5];I=[]
    for t in ts:
        d=min(E,key=lambda x:abs(x[0]-t));i=cv2.imdecode(np.frombuffer(base64.b64decode(d[1]),np.uint8),1);i=cv2.resize(i,(210,int(210*H/W)));cv2.putText(i,'%.2f'%d[0],(4,16),0,.45,(0,0,0),1);I.append(i)
    I+=[cv2.resize(i,(210,int(210*H/W)),interpolation=cv2.INTER_AREA) for i in R]
    while len(I)%9:I.append(I[0]*0)
    cv2.imwrite('g102/matta_%d.png'%W,np.vstack([np.hstack(I[i:i+9]) for i in range(0,len(I),9)]));print('fotogrammi',len(E))
