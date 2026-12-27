import sys;sys.path.insert(0,'par')
from tuo import *
W,H=360,635
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(2500);cd=c.new_cdp_session(pg)
    for giro in range(3):
        pg.evaluate("document.querySelector('#mSfi').click()");w(5600)
        cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
        pg.evaluate("window.__F=[];(()=>{let a=performance.now();const t0=a;document.querySelector('.zfd .bk').click();window.__sync=performance.now()-t0;const q=t=>{const n=performance.now();__F.push([Math.round(n-t0),Math.round(n-a)]);a=n;if(n-t0<1800)requestAnimationFrame(q)};requestAnimationFrame(q)})()");w(2600)
        F=pg.evaluate("__F");cd.send('Emulation.setCPUThrottlingRate',{'rate':1})
        print('giro',giro,'subito',round(pg.evaluate("__sync")),'fotogrammi',len(F),'lenti',[f for f in F if f[1]>34])
    print(e);b.close()
