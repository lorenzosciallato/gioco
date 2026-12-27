import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(1500)
    pg.locator('#mSfi').tap();w(700);pg.touchscreen.tap(W/2,H/2);w(900)
    for g in range(4):
        pg.evaluate("g=>{const p=document.querySelector('.zfd .ps');p.style.scrollBehavior='auto';p.scrollLeft=g*p.clientWidth}",g);w(800);pg.screenshot(path=f'par/o/za{W}_g{g}.png')
    pg.evaluate("document.querySelector('.zfd .ps').scrollLeft=document.querySelector('.zfd .ps').clientWidth");w(700)
    pg.locator('.zfd [data-x="1.0"]').tap();w(1100);pg.screenshot(path=f'par/o/za{W}_1.png')
    pg.locator('.gi').tap();w(1100);ts=[];k=0;prima=1
    for i in range(70):
        s=ev("st+'|'+(M&&M.zz?M.zz.f+'|'+M.zz.t.toFixed(1):'')")
        if s.startswith('scena'):pg.screenshot(path=f'par/o/zs{W}_{k:02d}.png');ts.append(s);k+=1
        elif k:break
        elif s.startswith('comm') and pg.locator('#zcur').count()==0 and prima:w(500);pg.screenshot(path=f'par/o/za{W}_p.png');prima=0
        w(280)
    print(ts);w(900);pg.screenshot(path=f'par/o/za{W}_4.png');print(ev("JSON.stringify([MATCH.plan,score,MATCH.min])"),e);b.close()
