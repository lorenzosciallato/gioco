from playwright.sync_api import sync_playwright
import sys
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844)
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    S=lambda n:pg.screenshot(path=f'par/q{W}_{n}.png')
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(800)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=60;CAR.energy=42;CAR.ag={k:1,m:20};CAR.sk.pace=40;CAR.sp=CAR.sp||[];0")
    ev("carWeekly({played:true,goals:3,ass:1})");
    for i,t in enumerate([700,900,900,1000,350,250,900,2500]):pg.wait_for_timeout(t);S(f'r{i}')
    pg.wait_for_timeout(3000);S('rf');print(pg.evaluate("[document.querySelector('#rsT').textContent,document.querySelector('.zbd')&&document.querySelector('.zbd').scrollHeight-document.querySelector('.zbd').clientHeight]"),ev("[CAR.stars,CAR.energy].join()"))
    ev("CAR.ag=null;CAR.pr=null;CAR.energy=90;0");ev("carWeekly({played:true,goals:0,ass:0})");pg.wait_for_timeout(900);pg.mouse.click(W/2,H*.5);pg.wait_for_timeout(900);S('r0')
    ev("CAR.ss.apps=12;CAR.ss.gol=7;CAR.ss.ass=4;CAR.ss.pas=61;CAR.ss.tri=1;CAR.ss.best=3;CAR.ss.rn=12;CAR.ss.rs=86;CAR.ss.rg=23;CAR.ss.rp=41;CAR.form=[6.2,7.4,5.1,8.8,7];CAR.hist=[[1,'SARNANO','Terza Categoria',20,9,3,2]];CAR.pal=[[1,'SARNANO','Terza Categoria'],[1,'SARNANO','Coppa Marche']];CAR.pr={k:1,m:40};0")
    ev("ZPG=1;carHome()");pg.wait_for_timeout(1400);pg.locator('#pgR').click();
    for i in range(4):pg.wait_for_timeout(170);S(f'c{i}')
    pg.wait_for_timeout(1000);S('cf');pg.locator('#pgL').click();pg.wait_for_timeout(1100);pg.locator('#pgL').click();pg.wait_for_timeout(420);S('s0');pg.wait_for_timeout(1200);S('sf')
    for i in (1,3,4):pg.locator(f'[data-sv="{i}"]').click();pg.wait_for_timeout(900);S(f's{i}')
    ev("ZPG=2;carHome()");pg.wait_for_timeout(1200);pg.locator('#ctA').click();pg.wait_for_timeout(180);S('t0');pg.wait_for_timeout(900);S('tf')
    print(e);b.close()
