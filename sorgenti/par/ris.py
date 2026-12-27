from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H in((320,568),(431,761)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
        pg.goto('http://localhost:8133/dbg.html');w(1200);pg.locator('#zTap').click();w(6500)
        ev("CSL=1;carNew('Leccamuffi','');CAR.fem=1;CAR.club='FIASTRA';carSeason();delete CAR.naz;carSave();CAR=carLoad(1);zPro(zFix(CAR));0");print(W,ev("[CAR.naz,CAR.fem,zNaz(CAR).n].join()"))
        ev("CPF.naz='cd';carProfile()");w(1400);pg.screenshot(path=f'par/o/R{W}a.png');ev("zNzLista()");w(1200);pg.screenshot(path=f'par/o/R{W}b.png')
        ev("CAR.naz='cd';CAR.nz=Object.assign(ZSTAT0(),{apps:12,gol:5,ass:3});ZVIS={};ZSTV=2;ZPG=0;carHome()");w(2400);pg.screenshot(path=f'par/o/R{W}c.png')
        ev("zTin(3);zSuo('morso',1);0");w(200);print(ev("SND.ctx.state+' '+Object.keys(ZSUB)"),e);pg.close()
    b.close()
