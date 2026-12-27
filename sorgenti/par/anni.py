from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':360,'height':635});pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(6000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0")
    # vecchio salvataggio sbagliato come il suo
    print('raddrizza',ev("(()=>{const C={hist:[[1,'FIASTRA','Seconda Categoria',20,9,3,2],[2,'SIROLO','Promozione',22,24,51,2]],year:3,club:'SIROLO',cat:'Promozione'};zAnni(C);zAnni(C);return JSON.stringify(C.hist)})()"))
    for a in range(3):
        ev(f"CAR.ss.apps={10+a};CAR.ss.gol={a+1};CAR.ss.rn=5;CAR.ss.rs=40;CAR.round=CAR.fx.length;0")
        x=ev("CAR.club+'/'+CAR.cat")
        ev("(()=>{const C=CAR;for(let r=0;r<C.fx.length;r++)for(const g of C.fx[r].games){const m=g.h===C.club||g.a===C.club;g.hg=m?(g.h===C.club?5:0):1;g.ag=m?(g.a===C.club?5:0):1;}C.round=C.fx.length-1;carSeasonEnd()})()")
        ev("CAR.endK=CAR.year;CAR.endP=1;cpMove()")
        if a==1:ev("(()=>{const k=LGO[Math.min(8,lgi(CAR.cat)+1)];cpTransfer(CAR,CAR.lg[k].find(t=>t!==CAR.club),k)})()")
        ev("cpNew(CAR)");w(300);print('giocato in',x,'->',ev("JSON.stringify(CAR.hist)"),ev("CAR.year+' '+CAR.club+'/'+CAR.cat"))
    ev("CAR.pal=[[1,'FIASTRA','Giovane dell\\'anno'],[1,'FIASTRA','Terza Categoria']];zMigra(CAR);0");print(ev("JSON.stringify(CAR.pal)"),e);b.close()
