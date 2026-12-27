from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':320,'height':568},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1200);pg.locator('#zTap').click();pg.wait_for_timeout(6500)
    for W,H in((320,568),(360,600),(360,647),(390,780),(431,761)):
        pg.set_viewport_size({'width':W,'height':H});ev("CPF.naz='vg';carProfile()");pg.wait_for_timeout(1200);pg.screenshot(path=f'par/o/F{W}_{H}.png')
        print(W,H,pg.evaluate("(()=>{const d=document.querySelector('.zbd'),b=document.querySelector('#pOk').getBoundingClientRect(),s=[...document.querySelectorAll('.two')].pop().getBoundingClientRect();return [document.querySelector('.zsheet').className,d.scrollHeight-d.clientHeight,Math.round(b.top-s.bottom),document.querySelector('.znk').scrollWidth-document.querySelector('.znk').clientWidth]})()"))
    print(e);b.close()
