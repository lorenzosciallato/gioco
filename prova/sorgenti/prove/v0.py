import sys;sys.path.insert(0,'par')
from tuo import *
W,H=390,844
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    pg.screenshot(path='tmp/v0_menu.png')
    print(ev("ZMODE+' '+ZSCENE+' '+ZMSC+' '+stage.clientWidth+'x'+stage.clientHeight+' ui '+UI.clientWidth+'x'+UI.clientHeight+' zoom '+UI.style.zoom"))
    print(ev("(function f(n,d){let s='';for(const c of n.children){const r=c.getBoundingClientRect();s+=' '.repeat(d)+c.tagName+'.'+c.className+'#'+c.id+' '+[r.left|0,r.top|0,r.width|0,r.height|0]+' '+(c.getAttribute('style')||'').replace(/url\\([^)]*\\)/g,'url()').slice(0,160)+'\\n';if(d<3)s+=f(c,d+1);}return s;})(zst,0)"))
    print(ev("Object.keys(ZURL).join(',')"));print(ev("Object.keys(ZIC).join(',')"))
    print(ev("document.getAnimations().map(a=>(a.animationName||'waapi')+':'+(a.effect.target.className||a.effect.target.tagName)).join(' | ')"))
    pg.locator('#mSfi').tap(no_wait_after=True)
    for i,t in enumerate([300,400,400,400,400,500,600,700,900,1500]):
        w(t);pg.screenshot(path=f'tmp/v0_{i}.png')
    print(e);b.close()
