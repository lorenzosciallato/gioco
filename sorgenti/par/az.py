# registra le nostre azioni: mira, colpo, volo. az.py tipo,tipo.. out
import sys,cv2,numpy as np
from playwright.sync_api import sync_playwright
T=sys.argv[1].split(',');out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':int(sys.argv[3]) if len(sys.argv)>3 else 390,'height':int(sys.argv[4]) if len(sys.argv)>4 else 700},device_scale_factor=1,has_touch=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1200)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(800);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3200)
    R=[];sh=lambda:cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1)
    for t in T:
        ev(f"MATCH.hold=99;newMoment('{t}');0");pg.wait_for_timeout(500);I=[sh()]
        ev("aim={sx:W/2,sy:H*.6,cx:0,cy:0,power:.8,ang:Math.atan2(-M.ball.y,GX+2.5-M.ball.x)+camRot,dPow:.8,dAng:null,maxed:false,active:true};M.pressing=true;0");pg.wait_for_timeout(700);I.append(sh())
        ev("aim.active=false;classify();startStrike();0");pg.wait_for_timeout(900);I.append(sh());ev("strike.hit={u:.25,v:.3,px:strike.x,py:strike.y,t:.4,mis:false};st='hit';0")
        pg.wait_for_timeout(430)
        for _ in range(9):I.append(sh());pg.wait_for_timeout(110)
        print(t,ev("st+' '+(res&&(res.sub||res.text))"));ev("st='comm';0");R.append(np.hstack([cv2.resize(i,(215,386),interpolation=cv2.INTER_AREA) for i in I]))
    cv2.imwrite(out,np.vstack(R));print(e)
