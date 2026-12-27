import sys;sys.path.insert(0,'par')
from tuo import *
W,H=360,635
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(2000)
    ev("CSL=1;carNew('Ugo','Po');carSigned('FIASTRA');0");w(2300)
    cd=c.new_cdp_session(pg);y=500
    def tr(x0,x1,n=12,dt=16):
        cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y}]})
        for i in range(1,n+1):
            cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x0+(x1-x0)*i/n,'y':y}]});w(dt)
        cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});w(1200)
        print(x0,x1,pg.evaluate("[document.querySelector('.znw .on').textContent,document.querySelector('.znw>div').scrollLeft]"))
    tr(300,60);tr(300,200);tr(60,300);tr(60,300,5,10);print(pg.evaluate("document.elementFromPoint(180,500).outerHTML.slice(0,80)"),e)
    ev("""(()=>{const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99999;background:#a3cbe6;display:flex;flex-wrap:wrap;align-content:flex-start';for(const t of CAR_TEAMS){const c=document.createElement('canvas');c.width=c.height=260;c.style.cssText='position:static;width:88px;height:88px';const g=c.getContext('2d');zDivisa(g,8,8,244,kitOf(t,null));zNumM(g,8,8,244,kitOf(t,null),23,'Rossi');d.append(c);}document.body.append(d);return 0})()""");w(300);pg.screenshot(path='par/o/nuT.png');b.close()
