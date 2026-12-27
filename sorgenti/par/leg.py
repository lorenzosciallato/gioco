import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3]);salta=len(sys.argv)>3
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(2500)
    n=0
    for giro in range(2):
        pg.evaluate("document.querySelector('#mSfi').click()")
        if salta:w(700);pg.touchscreen.tap(W/2,H/2);w(900)
        else:w(5200)
        pg.evaluate("window.__T=[];const q=()=>{const o=document.querySelector('.zfd');if(!o){return}const L=[];for(const x of o.querySelectorAll('.an,.an>*,.pz_,.pz_ *,.zc_,.zc_ *,.sc_,.po,.ar>*,.pl')){const r=x.getBoundingClientRect(),s=getComputedStyle(x);if(r.width&&r.bottom>4&&r.top<innerHeight-4&&r.right>4&&r.left<innerWidth-4&&s.visibility!=='hidden'&&+s.opacity>.05)L.push((x.className.baseVal??x.className)+' '+(r.top|0)+'..'+(r.bottom|0));}__T.push([Math.round(performance.now()-__t0),L.join(' ; ')]);requestAnimationFrame(q)};window.__t0=performance.now();document.querySelector('.zfd .bk').click();q()")
        for i in range(6):
            w(60);pg.screenshot(path=f'par/o/lg{giro}_{i}.png')
        w(1800)
        T=pg.evaluate("__T")
        for t in T[::max(1,len(T)//14)]:print(giro,t[0],t[1][:300])
        print('resti',pg.evaluate("[document.querySelectorAll('.zfd,.zfl,.sc_,.po,.an').length,[...document.getElementById('stage').children].map(x=>x.id||x.className).join(',')]"))
    print(e);b.close()
