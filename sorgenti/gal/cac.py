from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);pg.on('pageerror',lambda x:print('ERR',str(x)[:300],(x.stack or '')[:200]));pg.goto('http://localhost:8181/');pg.wait_for_timeout(1200);pg.evaluate("__g.ferma();__g.parti();0");F=[]
    pg.evaluate("__g.pas(200)")
    for n in(60,70,60,70):
        pg.evaluate("n=>{__g.mette({raz:1});for(let i=0;i<n;i++)__g.muovi(1/60);__g.pas(1)}",n);pg.wait_for_timeout(200);F.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
    cv2.imwrite('cac.png',np.hstack([cv2.resize(f,(470,1017)) for f in F]));print(pg.evaluate("[__g.vite,__g.guano.length]"))
