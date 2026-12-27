from playwright.sync_api import sync_playwright
import sys,json
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    S=lambda n:pg.screenshot(path=f'par/o/v{W}_{n}.png');w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=23;CAR.energy=34;ZVIS={};carHome();0");w(1200)
    ev("carNrg()");w(1300);S('s0');pg.locator('[data-sn="4"]').click();w(200);S('s1');w(600);S('s2');pg.locator('[data-sn="1"]').click();w(600)
    pg.locator('.co').click();w(330);S('s3');w(900);S('s4');pg.locator('.ma').click();w(330);S('s5');w(160);S('s6');w(1500);S('s7')
    pg.locator('.sl button').nth(1).click();w(1500);S('s8');print('dopo',ev("JSON.stringify([CAR.energy,CAR.stars,CAR.sn,CAR.sk])"))
    pg.locator('.zpz .bk').click();w(1300);S('s9')
    pg.locator('#hPlay').click();w(3500);ev("WEATHER='pioggia';0");w(500);S('pre')
    ev("CAR.stars=9;MATCH.started=true;MATCH.min=45;MATCH.halftime=true;MATCH.energy=.45;score.h=1;score.a=2;WEATHER='neve';0");w(1500);S('h0')
    l=json.loads(ev("JSON.stringify(commLayout())"));c=lambda k:pg.mouse.click(l[k]['x']+l[k]['w']/2,l[k]['y']+l[k]['w']/2)
    c('snk');w(1200);S('h1');pg.locator('[data-sn="0"]').click();w(500) if ev('ZSNI')!=0 else 0;pg.locator('.co').click();w(1200);pg.locator('.ma').click();w(2600);S('h2');print(ev("JSON.stringify([MATCH.energy,CAR.stars,MATCH.halftime,!!stage.querySelector('.zpz')])"))
    c('cbtn')
    for i in range(9):w(75);S(f'k{i}')
    w(700);S('k9');print(ev("JSON.stringify([MATCH.halftime,MATCH.min])"));print(e);b.close()
