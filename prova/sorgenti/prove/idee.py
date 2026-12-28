import sys;sys.path.insert(0,'par')
from vero import *
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    ev("CAR=null;0")
    pg.locator('.zmbtns button').nth(0).tap(no_wait_after=True);w(1800);pg.touchscreen.tap(60,H*.46);w(1800)
    for k,i in enumerate(pg.locator('#ui input').all()[:2]):
        try:i.fill(['Mario','Rossi'][k],timeout=1500)
        except Exception:pass
    for k in range(9):
        if pg.locator('#hPlay').count():break
        for t in('Avanti','Inizia','Conferma','Firma','Scegli','Vai','Comincia','Continua'):
            q=pg.locator('#ui button:visible',has_text=__import__('re').compile(t,2))
            if q.count():q.first.tap(no_wait_after=True);break
        else:
            q=pg.locator('#ui button:visible');q.nth(min(2,q.count()-1)).tap(no_wait_after=True)
        w(1700)
    w(900);print('casa',pg.locator('#hPlay').count())
    for k in(1,2):pg.locator('#pgR').tap(no_wait_after=True);w(1100);print(ev("ZPG"),pg.locator('#pgR').evaluate("e=>e.style.visibility"))
    pg.screenshot(path=f'cat/id_{W}_a.png')
    print(pg.evaluate("(()=>{const z=document.querySelector('.zid');return [z.style.zoom,z.scrollHeight,z.clientHeight,[...z.querySelectorAll('button')].filter(x=>x.scrollWidth>x.clientWidth).length]})()"))
    for i in range(14):
        if i==0:pg.locator('[data-ide="0"]').tap(no_wait_after=True)
        else:pg.locator('#idN').tap(no_wait_after=True)
        w(750);pg.screenshot(path=f'cat/id_{W}_{i}.png')
        r=pg.evaluate("(()=>{const z=document.querySelector('#ui .zbd');const n=document.querySelector('#idN').getBoundingClientRect();return [z?z.scrollHeight-z.clientHeight:null,Math.round(n.bottom),innerHeight]})()")
        if (r[0] or 0)>1 or r[1]>r[2]:print('scorre',i,r)
    pg.locator('#zBack').tap(no_wait_after=True);w(1200);print('torna',ev("ZPG"));pg.locator('#pgL').tap();w(900);print(ev("ZPG"));print(e);b.close()
