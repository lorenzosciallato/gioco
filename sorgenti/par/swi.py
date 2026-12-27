from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':647},has_touch=True,is_mobile=True,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout;d=c.new_cdp_session(pg)
    T=lambda t,x,y=230:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    pg.goto('http://localhost:8133/dbg.html');w(1200);pg.touchscreen.tap(180,300);w(7500)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=40;CAR.energy=40;ZSNI=0;carHome();carNrg()");w(1700);S=lambda n:pg.screenshot(path=f'par/o/w{n}.png');S(0)
    def sw(a,z,n=8,ms=12,foto=None):
        T('touchStart',a)
        for i in range(1,n+1):
            T('touchMove',a+(z-a)*i/n);w(ms)
            if foto and i==n//2:S(foto)
        T('touchEnd',0)
    sw(280,120,10,16,1);w(60);S(2);w(90);S(3);w(700);S(4);print('avanti',ev('ZSNI'))
    sw(100,260);w(700);print('indietro',ev('ZSNI'));sw(100,260);w(700);print('indietro oltre il primo',ev('ZSNI'));sw(200,185);w(600);print('poco: resta',ev('ZSNI'))
    for _ in range(3):sw(280,150,4,8);w(70)
    w(700);print('tre veloci',ev('ZSNI'));pg.locator('[data-sn="1"]').tap();w(700);print('tocco',ev('ZSNI'));sw(200,190,3,8);w(500)
    pg.locator('.zpz .co').tap();w(1400);pg.locator('.zpz .ma').tap();w(400);S(5);w(2300);print(pg.evaluate("document.querySelectorAll('.sl button').length"));sw(280,120);w(300);pg.locator('.sl button').first.tap();w(1500);S(6);print(ev("[CAR.stars,CAR.energy,ZSNI].join()"),e);b.close()
