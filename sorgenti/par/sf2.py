import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    r0=pg.evaluate("JSON.stringify([...document.querySelectorAll('.zsc img')].map(x=>x.getBoundingClientRect().left|0))")
    pg.locator('#mSfi').tap();w(700);pg.touchscreen.tap(W/2,H/2);w(900);print('aperta per sbaglio',pg.evaluate("!document.querySelector('.sk').hidden"),end=' ');print('salto',pg.evaluate("document.querySelector('.zfd').className"))
    ps=pg.locator('.zfd .ps');bad=0;mx=0
    for g in range(4):
        pg.evaluate("g=>{const p=document.querySelector('.zfd .ps');p.style.scrollBehavior='auto';p.scrollLeft=g*p.clientWidth}",g);w(900)
        x=pg.evaluate("g=>{const P=document.querySelectorAll('.zfd .pg')[g],B=document.querySelector('.zfd .in').getBoundingClientRect(),o=[];for(const b of P.querySelectorAll('button')){const t=b.querySelector('b');if(t.scrollHeight>t.clientHeight+1||t.scrollWidth>t.clientWidth+1)o.push('T '+t.textContent);for(const z of b.querySelectorAll('.gg,img')){const r=z.getBoundingClientRect();if(r.left<B.left||r.right>B.right||r.top<B.top||r.height<20)o.push('F '+t.textContent+' '+(r.height|0));}}const h=P.querySelector('h2');if(h.scrollWidth>h.clientWidth)o.push('H');return o}",g)
        if x:print(g,x)
        if g in(0,1,2,3):pg.screenshot(path=f'par/o/v{W}_{g}.png')
    n=pg.locator('.zfd [data-x]').count();tot=[]
    for g in range(4):
        pg.evaluate("g=>{const p=document.querySelector('.zfd .ps');p.scrollLeft=g*p.clientWidth}",g);w(60)
        L=pg.locator(f'.zfd [data-x^="{g}."]')
        for i in range(L.count()):
            L.nth(i).evaluate("e=>e.click()");w(20)
            q=pg.evaluate("(()=>{const t=document.querySelector('.tg').getBoundingClientRect(),z=document.querySelector('.gr').getBoundingClientRect(),h=document.querySelector('.tg h3');return [t.bottom,z.top,h.scrollWidth-h.clientWidth]})()")
            if q[0]>H-4 or q[1]<0 or q[2]>0:tot.append((g,i,q))
            if (g,i)==(2,4):w(900);pg.screenshot(path=f'par/o/v{W}_d.png')
            if (g,i)==(0,5):w(900);pg.screenshot(path=f'par/o/v{W}_e.png')
            pg.evaluate("(()=>{const s=document.querySelector('.sk');s.hidden=true;delete s.dataset.v})()")
    print('sfide',n,'schede fuori',tot)
    pg.locator('.zfd .bk').tap();w(1800);print('ritorno',pg.evaluate("[document.querySelectorAll('.zfd,.zfl').length,JSON.stringify([...document.querySelectorAll('.zsc img')].map(x=>x.getBoundingClientRect().left|0))]"),r0);pg.screenshot(path=f'par/o/v{W}_r.png')
    pg.locator('#mSfi').tap();w(4200);print('seconda',pg.evaluate("document.querySelector('.zfd').className"));pg.screenshot(path=f'par/o/v{W}_s.png');pg.locator('.zfd .bk').tap();w(1800);pg.locator('#mCar').tap();w(2500);w(1800);print('carriera',pg.locator('.zfil').count(),e);b.close()
