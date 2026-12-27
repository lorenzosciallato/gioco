import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;S=lambda n:pg.screenshot(path=f'par/o/U{n}.png');d=c.new_cdp_session(pg)
    T=lambda t,x,y=0:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=40;CAR.energy=40;ZSNI=0;carHome();carNrg()");w(1900);S(0)
    r=pg.evaluate("(()=>{const f=s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};return {pi:f('.zpz .pi'),sc:f('.zpz .sc')}})()");py,sy=r['pi'][1],r['sc'][1]
    def sw(y,a,z,n=8,ms=12,foto=None):
        T('touchStart',a,y)
        for i in range(1,n+1):
            T('touchMove',a+(z-a)*i/n,y);w(ms)
            if foto and i==n//2:S(foto)
        T('touchEnd',0)
    pg.evaluate("window.__f=[];(function g(t){__f.push(t);requestAnimationFrame(g)})(0)")
    sw(py,280,120,12,16,1);w(60);S(2);w(1100);S(3);print('avanti',ev('ZSNI'));sw(py,100,250);w(1200);print('indietro',ev('ZSNI'));sw(sy,300,60,6,8);w(120);S(4);w(1500);print('spinta sotto',ev('ZSNI'));S(5)
    sw(py,200,190,3,20);w(900);print('poco',ev('ZSNI'))
    f=pg.evaluate("__f.slice(3)");g=[f[i]-f[i-1] for i in range(1,len(f))];print('fotogrammi',len(g),'lenti',sum(x>25 for x in g))
    x=pg.evaluate("(()=>{const r=document.querySelector('[data-sn=\"1\"]').getBoundingClientRect();return [Math.min(340,Math.max(20,r.left+r.width/2)),r.top+r.height/2]})()");pg.touchscreen.tap(*x);w(1200);print('tocco',ev('ZSNI'))
    pg.locator('.zpz .co').tap();w(500);S(6);w(1000);pg.locator('.zpz .ma').tap();w(420);S(7);w(2300);S(8);pg.locator('.sl button').first.tap();w(1600);S(9);print(ev("[CAR.stars,CAR.energy,ZSNI,JSON.stringify(CAR.sn)].join()"));sw(py,280,150);w(1200);print('dopo',ev('ZSNI'))
    pg.locator('.zpz .bk').tap();w(1200);ev("CAR.nz=Object.assign(ZSTAT0(),{});ZVIS={};ZSTV=2;ZPG=0;carHome()");w(2300);pg.screenshot(path='par/o/Un.png')
    print(e);b.close()
