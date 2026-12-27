import sys,json as j;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(500);T=f'par/o/K{W}_'
    ev("ZSFQ=1;ZSFP=1;showModePicker();setTimeout(zSfApri,90);0");w(3000);pg.screenshot(path=T+'a.png')
    i=ev("ZSFD[1].L.findIndex(x=>x.id==='ita2000')");pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1500);pg.screenshot(path=T+'b.png');pg.locator('.zfd .gi').tap();w(1500);pg.screenshot(path=T+'c.png')
    for k in range(60):
        if ev("st")=='aim':break
        w(100)
    w(700);pg.screenshot(path=T+'d.png');print(ev("st+PLAYER"))
    ev("st='fly';M.auto=false;M.kicked=true;goal();0")
    for k in range(80):
        if ev("st==='scena'&&!!M.zz.p"):break
        w(100)
    ev("Object.assign(M.zz,{s:1,im:false,fu:false,tx:GX+3.1,tz:1.1,ts:0});0");w(600);pg.screenshot(path=T+'e.png')
    passo=lambda a:ev(f"(()=>{{const Z=M.zz;for(let q=0;q<Math.round(({a}-Z.t)/.02);q++){{Z.ts=1;Z.sl=0;anim+=0;zRgUp(.02);}}Z.ts=0;}})();0")
    tk=ev("M.zz.tk");n=0
    for a in (tk-.6,tk-.3,tk-.06):passo(a);w(60);pg.screenshot(path=T+f'f{n}.png');n+=1
    pg.locator('#zRg [data-c="1"]').tap();
    for a in (tk+.12,tk+.3,tk+.46,tk+.54,tk+.75,tk+1.1):passo(a);w(60);pg.screenshot(path=T+f'f{n}.png');n+=1
    print('parate',ev("JSON.stringify(ZRG)"));ev("M.zz.ts=1;0");w(2500);print(ev("st"),e);b.close()
