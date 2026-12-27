import re,json,sys
from playwright.sync_api import sync_playwright
src=open('par/partite.py').read();JS=re.search(r'JS="""(.*?)"""',src,re.S)[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9500);pg.locator('#mCar').click();pg.wait_for_timeout(1500)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3500)
    ev("window.PZ={};{const o=newMoment;newMoment=function(t,b){if(DEAD[t])PZ[t]=(PZ[t]||0)+1;return o(t,b)}};{const o=zBatte;zBatte=function(t){PZ['comp '+t]=(PZ['comp '+t]||0)+1;return o(t)}};0")
    for t in (5,13,35,79,80,100):
        d={};tot={}
        for i in range(60):
            o=ev(JS+f"({json.dumps(dict(team=t,pot=30,tec=30,err=.05))},1)");d[int(o['occ'])]=d.get(int(o['occ']),0)+1
            for x in('occ','gol','ass','gf','ga','w','l'):tot[x]=tot.get(x,0)+o[x]/60
        print('rapporto',t,'occasioni',sorted(d.items()),{k:round(v,2) for k,v in tot.items()},pg.evaluate('JSON.stringify(PZ)'),flush=True);pg.evaluate('window.PZ={}')
    print(e);b.close()
