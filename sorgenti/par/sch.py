import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
  for W,H in((360,635),(320,560),(412,860)):
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(600);ev("ZSFQ=1;ZSFP=1;showModePicker();setTimeout(zSfApri,90);0");w(3000)
    def a(id,n):
        g,i=ev(f"(()=>{{for(let g=0;g<4;g++){{const i=ZSFD[g].L.findIndex(x=>x.id==='{id}');if(i>=0)return [g,i]}}}})()")
        pg.evaluate(f"document.querySelector('.zfd .ps').scrollTo({{left:{g}*document.querySelector('.zfd .ps').clientWidth,behavior:'instant'}})");w(700)
        pg.locator(f'.zfd [data-x="{g}.{i}"]').tap();w(1500);pg.screenshot(path=f'par/o/S{W}_{n}.png')
        print(W,id,pg.evaluate("(()=>{const k=document.querySelector('.zfd .sk'),t=k.querySelector('.tg').getBoundingClientRect(),g=k.querySelector('.gr').getBoundingClientRect(),s=k.querySelector('.st_');return [Math.round(g.height),Math.round(t.bottom),k.scrollHeight-k.clientHeight,s&&s.style.getPropertyValue('--f'),[...k.querySelectorAll('.tg *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).map(e=>e.className||e.tagName)]})()"))
        pg.locator('.zfd .sk .x').tap();w(500)
    a('zai1974','z');a('lei2016','l');a('jvn2007','j');a('gnv1904','g')
    ev("(()=>{CAR=zLgNuova();CAR.round=12;carSave();CAR=null;ZSFQ=1;ZSFP=1;document.querySelector('.zfd')&&0;})();0");a('lei2016','c');print(e);b.close()
