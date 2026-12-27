from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':635},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1200);pg.locator('#zTap').click();pg.wait_for_timeout(6500)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=99999;CAR.ag={k:2,m:40};0")
    for W,H in((320,568),(360,635),(390,780),(431,761)):
        pg.set_viewport_size({'width':W,'height':H})
        for z in(1,1.15,1.3,1.5):
            ev("ZVIS={p2:1};ZPG=2;carHome()");pg.wait_for_timeout(900)
            pg.evaluate("z=>{document.querySelectorAll('.zcq .nu').forEach((n,i)=>{n.querySelector('b').textContent=['1250','480','365'][i];const u=n.querySelector('u');if(u)u.textContent='+375';n.querySelectorAll('b,u').forEach(x=>x.style.fontSize=parseFloat(getComputedStyle(x).fontSize)*z+'px')})}",z);ev("zSqFit()");pg.wait_for_timeout(120)
            r=pg.evaluate("[...document.querySelectorAll('.zcq .zcm>div')].map(d=>{const a=d.getBoundingClientRect(),n=d.querySelector('.nu'),L=[...n.children].map(x=>x.getBoundingClientRect());return +Math.min(...L.map(q=>q.left-a.left),...L.map(q=>a.right-q.right),...L.map(q=>q.top-a.top)).toFixed(1)})");print(W,z,r,'TAGLIO' if min(r)<0 else 'ok')
            if W==320 and z==1.3:pg.screenshot(path='par/o/mo.png')
    print(e);b.close()
