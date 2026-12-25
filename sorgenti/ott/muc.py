import cv2,numpy as np
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3);e=[];pg.on('pageerror',lambda x:e.append(str(x)));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8000);ev("zScene('m3',0);0");pg.wait_for_timeout(900)
    ev("ZMNI.m={n:4,t:performance.now()};zMini('m');0");pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.prova)')",timeout=30000);I=[]
    for t in(1200,2500,2500,1500):pg.wait_for_timeout(t);I.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
    pg.wait_for_timeout(6000);I.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));pg.locator('.zmini [data-z=es]').click(force=True);pg.wait_for_timeout(1500);I.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));print(ev('ZMAI'),ev('SND.ctx.state'),e)
cv2.imwrite('ott/m.png',np.hstack([cv2.resize(i,(300,649),interpolation=cv2.INTER_AREA) for i in I]))
