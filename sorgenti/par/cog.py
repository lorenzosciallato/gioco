from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':647});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1200);pg.locator('#zTap').click();w(6500)
    for f,l in(('Mario','Rossi'),('Leccamuffi',''),('Gian Marco',"dell'Acqua Santa")):
        ev(f'CSL=1;carNew({f!r},{l!r});CAR.club="FIASTRA";carSeason();carSave();zPro(zFix(CAR));CAR.energy=100;carHome();0');w(900);pg.locator('#hPlay').click();w(3300)
        ev("window.__T=[];if(!window.__al){window.__al=addLine;addLine=(t,...a)=>{__T.push(t);return __al(t,...a)}}MATCH.started=true;MATCH.speed=3;0");w(3500)
        print(ev("PLAYER"),'|',[t for t in ev("__T.join('~')").split('~') if (ev('PLAYER') in t or f.split()[0] in t)][:4],'|',ev("Object.values(INTRO).flat().filter(t=>t.includes(PLAYER)).length+' frasi, nome solo: '+(CAR.last?Object.values(INTRO).flat().filter(t=>t.includes(CAR.first.split(' ')[0])).length:0)"))
        ev("st='hub';CAR.cur=null;CAR.live=null;carSave();0")
    print(e);b.close()
