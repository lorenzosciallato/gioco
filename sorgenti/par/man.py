from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2.6);pg=c.new_page();d=c.new_cdp_session(pg);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2500)
    ev("""(()=>{window.__m=[];const o=zManAt;zManAt=t=>{const a=performance.now();o(t);const B=t<0?zJug(t):t<ZF?zFall(t):ZFIN;__m.push([Math.round(t),+(performance.now()-a).toFixed(1),+B.x.toFixed(1),+B.y.toFixed(1),+B.b.toFixed(1),...B.lN.map(Math.round),...B.aN.map(Math.round)]);}})()""")
    d.send('Emulation.setCPUThrottlingRate',{'rate':float(sys.argv[1])});pg.locator('#zTap').click();pg.wait_for_timeout(8000)
    m=pg.evaluate("__m");pr=None
    for x in m:
        if -160<x[0]<700:print(x,'' if pr is None else x[0]-pr)
        pr=x[0]
    b.close()
