from playwright.sync_api import sync_playwright
import sys,json
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    S=lambda n:pg.screenshot(path=f'par/o/r{W}_{n}.png');w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=23;carSimRound(null);CAR.round=1;carSimRound(null);0")
    ev("cpRisultati(1,()=>0)");w(1500);S('a');pg.locator('[data-rc="1"]').click();w(130);S('b');w(900);S('c')
    ev("CAR.energy=30;CAR.pr={k:0,m:20};CAR.own={cantina:90,cascina:90};carWeekly({played:true,goals:0,ass:0})");
    print(ev("CAR.energy"));pg.wait_for_function("document.querySelector('.br .n').style.opacity=='1'",timeout=20000)
    for i in range(14):w(260);S(f'e{i}')
    ev("ZVIS={};ZPG=1;carHome()");w(1300);pg.locator('#pgR').click()
    for i in range(8):w(170);S(f'p{i}')
    w(1600);S('pf');pg.locator('#pgL').click();w(900);pg.locator('#pgR').click();w(330);S('pz');w(700);pg.locator('#ctA').click()
    for i in range(7):w(150);S(f'q{i}');print(pg.evaluate("[document.querySelector('.zsq.tre').offsetHeight,getComputedStyle(document.querySelector('.zsq.tre .on .lu')).transform]"))
    w(900);print(pg.evaluate("[document.querySelector('.zsq.tre').offsetHeight,document.querySelector('.zbd')?document.querySelector('.zbd').scrollHeight-document.querySelector('.zbd').clientHeight:0]"));S('qf')
    pg.locator('#zBack').click();w(1200);pg.locator('#pgL').click();w(900);pg.locator('#pgL').click();w(250);S('t0');w(300);S('t1');w(1500);S('t2');pg.locator('[data-sv="1"]').click();w(120);S('t3');w(1200);pg.locator('[data-sv="0"]').click();w(60);S('t4')
    print(e);b.close()
