import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(2500)
    G="JSON.stringify([...document.querySelectorAll('.zmb,.zmi,.zsc img,#zst .zlg')].map(x=>{const r=x.getBoundingClientRect();return [r.left|0,r.top|0,r.width|0]}))"
    r0=pg.evaluate(G)
    for salta in (0,1):
        pg.evaluate("document.querySelector('#mSfi').click()")
        if salta:w(700);pg.touchscreen.tap(W/2,H/2);w(900)
        else:w(5600)
        pg.evaluate("(()=>{const o=Element.prototype.animate;window.__o=o;window.__a=[];Element.prototype.animate=function(k,t){const a=o.call(this,k,t);window.__a.push(a);a.pause();return a};document.querySelector('.zfd .bk').click()})()");w(120)
        P=[]
        for i,t in enumerate((0,120,240,330,420,540,700,915)):
            pg.evaluate("t=>__a.forEach(a=>a.currentTime=Math.min(t,a.effect.getComputedTiming().endTime-1))",t);w(120);pg.screenshot(path=f'par/o/ri{W}_{i}.png')
            P.append(pg.evaluate("[...document.querySelectorAll('.zfd .an.s,.zfd .ar,#mCar,.zsc img:not(.nub)')].map(x=>Math.round(x.getBoundingClientRect().left))"))
        print(P);pg.evaluate("Element.prototype.animate=__o;__a.forEach(a=>a.play())");w(1500)
        print('uguale',pg.evaluate(G)==r0,'resti',pg.evaluate("[document.querySelectorAll('.zfd,.zfl').length,document.querySelector('.zmbtns').style.pointerEvents]"))
    print(e);b.close()
