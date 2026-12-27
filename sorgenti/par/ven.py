import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(3500)
    G="JSON.stringify([...document.querySelectorAll('.zmb,.zmi,.zsc img')].map(x=>{const r=x.getBoundingClientRect();return [r.left|0,r.top|0,r.width|0,getComputedStyle(x).opacity]}))"
    r0=pg.evaluate(G);pg.screenshot(path=f'par/o/w{W}_m.png')
    # rallento le animazioni per fotografarle
    pg.evaluate("(()=>{const o=Element.prototype.animate;window.__a=[];Element.prototype.animate=function(k,t){const a=o.call(this,k,t);window.__a.push(a);return a}})()")
    pg.locator('#mSfi').tap();w(30);pg.evaluate("__a.forEach(a=>a.pause())")
    for i,t in enumerate((180,360,560,760,900)):
        pg.evaluate("t=>__a.forEach(a=>a.currentTime=t)",t);w(260);pg.screenshot(path=f'par/o/w{W}_{i}.png')
    pg.evaluate("__a.forEach(a=>a.play())");w(5500);pg.touchscreen.tap(W/2,5);w(900);pg.screenshot(path=f'par/o/w{W}_z.png')
    pg.locator('.zfd .bk').tap();w(2600);print('ritorno uguale',pg.evaluate(G)==r0);pg.screenshot(path=f'par/o/w{W}_r.png')
    if pg.evaluate(G)!=r0:print(r0,pg.evaluate(G))
    pg.locator('#mSingle').tap();w(900);print('imp',pg.locator('.zimp').count(),pg.evaluate("getComputedStyle(document.querySelector('.zmi')).opacity"));pg.screenshot(path=f'par/o/w{W}_i.png');pg.locator('#ziBack').tap();w(1100)
    pg.locator('#mSfi').tap();w(4000);print('seconda',pg.evaluate("document.querySelector('.zfd').className"));pg.locator('.zfd .bk').tap();w(2200)
    pg.locator('#mCar').tap();w(3300);print('carriera',pg.evaluate("[document.querySelectorAll('.zfil .zfr').length,getComputedStyle(document.querySelector('.zmi')).opacity]"));pg.screenshot(path=f'par/o/w{W}_c.png');pg.locator('.zfil #zBack').tap();w(1300)
    pg.locator('#mNew').tap();w(3500);print('locura',pg.locator('#zLo').count());pg.screenshot(path=f'par/o/w{W}_l.png');print('errori',e);b.close()
