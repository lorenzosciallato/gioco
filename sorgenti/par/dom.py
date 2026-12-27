import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSave();CSL=2;carNew('Luca','Bianchi');CAR.club='SIROLO';carSave();CSL=1;0");pg.locator('#mCar').tap();pg.wait_for_timeout(3300);pg.screenshot(path='par/o/d.png')
    print(pg.evaluate("""(()=>{const st=document.getElementById('stage')||document.getElementById('ui').parentElement,o=[];const f=(n,d)=>{if(d>2)return;for(const c of n.children){const r=c.getBoundingClientRect();o.push(' '.repeat(d*2)+c.tagName+'#'+c.id+'.'+(c.className.baseVal??c.className)+' '+[r.left,r.top,r.width,r.height].map(Math.round)+' z'+getComputedStyle(c).zIndex+' '+(c.style.transform||''));if(c.id!=='ui')f(c,d+1);}};f(st,0);return o.slice(0,70).join('\\n')})()"""));print(e);b.close()
