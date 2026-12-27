from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as p:
    b=p.chromium.launch();e=[]
    for W,H in json.loads(sys.argv[1]):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=720/W);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
        pg.goto('http://localhost:8133/dbg.html');w(1200);pg.locator('#zTap').click();w(6500)
        ev("CSL=1;carNew('Massimiliano Alessandr','Quattrocchi-Della Rove');CAR.club='SAN SEVERINO MARCHE';CAR.cat='Seconda Categoria';CAR.year=12;carSave();CSL=2;carNew('Mario','Rossi');CAR.club='FIASTRA';carSave();CSL=3;carNew('WWWWWWWWWWWWWWWWWW','WWWWWWWWWWWWWWWWWW');CAR.club=\"PORTO SANT'ELPIDIO\";carSave();CSL=1;0")
        pg.locator('#mCar').click();w(3300);pg.screenshot(path=f'par/o/fi{W}.png')
        print(W,pg.evaluate("(()=>{const s=document.querySelector('.fu'),r=s.getBoundingClientRect(),c=getComputedStyle(s);return [r.left,r.width,r.height,c.width,c.height]})()"));pg.close()
    print(e);b.close()
