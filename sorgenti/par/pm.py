from playwright.sync_api import sync_playwright
import sys
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (390,844)
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    S=lambda n:pg.screenshot(path=f'par/p{W}_{n}.png')
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mCar').click();pg.wait_for_timeout(800)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=60;CAR.energy=62;0");ev("carHome()");pg.wait_for_timeout(1200);pg.locator('#hPlay').click();pg.wait_for_timeout(900);S('sip');pg.wait_for_timeout(2600)
    S(0);k0=ev("JSON.stringify([HOME.shirt,AWAY.shirt])");x=ev("JSON.stringify(cpPreBox(commLayout()))");import json;x=json.loads(x)
    pg.mouse.click(x['L']['x']+x['L']['s']/2,x['L']['y']+20);pg.wait_for_timeout(200);k1=ev("JSON.stringify([HOME.shirt,AWAY.shirt])");print('maglie',k0,k1)
    ev("WEATHER='nuvoloso';MATCH.bench=1;AWAY.name='SAN SEVERINO MARCHE';HOME.name='MONTEFORTINO CALCIO 1957';AWAY.shirt='#f2c230';AWAY.shorts='#1b3d9e';0");pg.wait_for_timeout(400);S(1)
    for w in ('estate','fango','neve','pioggia'):
        ev(f"WEATHER='{w}';MATCH.bench=0;MATCH.focus=0;0");pg.wait_for_timeout(300);S(w)
    ev("CAR.sn={0:2};MATCH.started=true;MATCH.min=45;MATCH.halftime=true;MATCH.energy=.45;score.h=1;score.a=2;MATCH.focus=2;WEATHER='sereno';0");pg.wait_for_timeout(1300);S('ht1');pg.wait_for_timeout(1300);S('ht2')
    ev("CAR.sn={};0");pg.wait_for_timeout(200);S('ht3');l=json.loads(ev("JSON.stringify(commLayout())"))
    pg.mouse.click(l['snk']['x']+l['snk']['w']/2,l['snk']['y']+l['snk']['w']/2);pg.wait_for_timeout(300);print(ev("JSON.stringify([MATCH.energy,CAR.stars,MATCH.halftime])"));S('ht4')
    pg.mouse.click(l['cbtn']['x']+l['cbtn']['w']/2,l['cbtn']['y']+l['cbtn']['w']/2);pg.wait_for_timeout(700);print(ev("JSON.stringify([MATCH.halftime,MATCH.min])"));S('play')
    print(e);b.close()
