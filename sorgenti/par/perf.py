from playwright.sync_api import sync_playwright
import sys,json,re
src=open('par/partite.py').read();JS=re.search(r'JS="""(.*?)"""',src,re.S)[1]
J2=open('par/esiti.py').read();J2=re.search(r'JS="""(.*?)"""',J2,re.S)[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9500);pg.locator('#mCar').click();pg.wait_for_timeout(1500)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3500)
    c=dict(team=35,pot=30,tec=30,err=.05)
    d={}
    for i in range(150):
        o=ev(JS+f"({json.dumps(c)},1)");k=int(o['occ']);d[k]=d.get(k,0)+1
        tot=locals().setdefault('tot',{});[tot.__setitem__(x,tot.get(x,0)+o[x]/150) for x in ('occ','own','gol','ass','gf','ga','w','l')]
    print('occasioni per partita',sorted(d.items()),{k:round(v,2) for k,v in tot.items()},flush=True)
    for E,mi in((.05,.7),):
        for k,v in sorted(ev(JS and J2+f"('Terza Categoria',1200,{E},30,{mi})").items()):print(E,mi,k,v)
    b.close()
