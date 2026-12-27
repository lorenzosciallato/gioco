from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':635});ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));carSimRound(null);0")
    J="[...document.querySelectorAll('.zt tr:nth-child(3) td')].map(e=>[e.offsetWidth,getComputedStyle(e).display,getComputedStyle(e).padding].join(' ')).join('|')+' T '+document.querySelector('.zt').offsetWidth"
    ev("ZCT=0;carTable()");pg.wait_for_timeout(1200);print(pg.evaluate(J));pg.screenshot(path='par/o/tb.png')
    ev("cpRisultati(0,()=>0,1)");pg.wait_for_timeout(1500);print(pg.evaluate(J))
    ev("CAR.stars=50;cpStaff('ag')");
    for i in range(6):pg.wait_for_timeout(60);print(pg.evaluate("document.querySelector('.zsq.tre').offsetHeight"));
    pg.screenshot(path='par/o/tc.png');pg.wait_for_timeout(1400);pg.screenshot(path='par/o/td.png');b.close()
