import cv2,numpy as np
from playwright.sync_api import sync_playwright
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':844},has_touch=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+(x.stack or '')[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600)
    for k in ('pace','power','tech','vision','fk'):
        try:
            ev("carSkills()");pg.wait_for_timeout(700);pg.locator('#tk_'+k).click();pg.wait_for_timeout(900);pg.locator('.zlvg button').first.click();pg.wait_for_timeout(1800);I.append(cv2.resize(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1),(300,649)));print(k,ev("st+' '+(TRIAL&&TRIAL.k)+' '+S.toFixed(2)"));ev("TRIAL=null;CAR.energy=100;0")
        except Exception as x:print(k,str(x)[:160])
    # schedina e rigori finali
    ev("CAR.stars=50;0");print(e)
cv2.imwrite('par/allen.png',np.hstack(I))
