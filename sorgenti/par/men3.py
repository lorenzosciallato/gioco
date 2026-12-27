from playwright.sync_api import sync_playwright
import sys
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').dispatch_event('click');pg.wait_for_timeout(9000)
    ev("CSL=1;carNew('Gianfrancesco','Leccamuffi');CAR.club='FIASTRA';carSeason();carSave();CSL=3;carNew('Mario','');CAR.club=CAR_TEAMS[5].name;carSeason();CAR.year=3;carSave();CSL=1;0")
    pg.locator('#mCar').click()
    for i in range(9):pg.wait_for_timeout(110);pg.screenshot(path=f'par/o/n{i}.png')
    pg.wait_for_timeout(1500);pg.screenshot(path=f'par/o/nf{W}.png')
    pg.locator('[data-dl="3"]').dispatch_event('click');pg.wait_for_timeout(700);pg.screenshot(path='par/o/nd.png');pg.locator('#aN').dispatch_event('click');pg.wait_for_timeout(1800);pg.screenshot(path='par/o/nb.png')
    pg.locator('#zBack').dispatch_event('click');pg.wait_for_timeout(900);pg.screenshot(path='par/o/nm.png');pg.locator('#mCar').dispatch_event('click');pg.wait_for_timeout(2000);pg.locator('[data-sl="1"]').dispatch_event('click');pg.wait_for_timeout(280);pg.screenshot(path='par/o/nx.png');pg.wait_for_timeout(1600);pg.screenshot(path='par/o/ny.png');print(er);b.close()
