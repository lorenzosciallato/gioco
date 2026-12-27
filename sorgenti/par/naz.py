from playwright.sync_api import sync_playwright
import sys,json
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.on('console',lambda m:e.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text else 0);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout;S=lambda n:pg.screenshot(path=f'par/o/z{W}_{n}.png')
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.touchscreen.tap(W/2,400);w(8500);pg.locator('#mCar').tap();w(2800)
    pg.locator('[data-sl="1"]').tap(force=True);w(1500);S('a');pg.locator('[data-nz="ro"]').tap();w(500);pg.locator('#pF').fill('Ion');pg.locator('[data-nz="+"]').tap();w(1200);S('b')
    pg.locator('#nzC').fill('cost');w(300);S('c');pg.locator('.znl [data-nz="ci"]').tap();w(900);S('d');pg.locator('#pOk').tap();w(900)
    print(ev("CAR.naz+' '+CAR.first"));ev("CAR.club='FIASTRA';carSeason();carSave();CAR.year=1;zPro(zFix(CAR));CAR.stars=50;CAR.energy=40;CAR.nz=Object.assign(ZSTAT0(),{apps:4,gol:2,ass:1});cpCups(CAR);0")
    print(ev("JSON.stringify(CAR.cups.find(c=>c.id==='n'))")[:700])
    ev("ZVIS={};ZSTV=2;ZPG=0;carHome()");w(2600);S('e')
    for k,n in (('PORTO SANT\\\'ELPIDIO','PENNA SAN GIOVANNI'),):pass
    ev("(()=>{const C=CAR;C.xm={c:'n',nm:'Coppa d\\'Africa',l:'Finale',leg:0,me:zNaz(C).N,h:zNaz(C).N,a:'REP. DEM. DEL CONGO',w:'sereno',hg:null,ag:null};cpEntra(C,C.xm,true,C.xm.a)})()");w(1050);S('f');w(3200);S('g')
    ev("st='hub';CAR.xm=null;CAR.cur=null;carHome()");w(900);ev("ZSNI=1;carNrg()");w(1700);S('h');w(900);S('i');pg.locator('.zpz .co').tap();w(1500);pg.locator('.zpz .ma').tap();w(420);S('j');print(e);b.close()
