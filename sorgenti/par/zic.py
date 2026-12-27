import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,900,900);
    print(ev("Object.keys(ZIC).join(' ')"));print(ev("frame.toString().slice(0,1800)"));print(ev("zHead.toString().slice(0,1500)"));print(ev("zCogn.toString()"));print(ev("kitOf.toString().slice(0,600)"))
    ev("""(()=>{const d=document.createElement('div');d.id='XX';d.style.cssText='position:fixed;inset:0;z-index:99999;background:#0f3d25;display:flex;flex-wrap:wrap;gap:10px;align-content:flex-start;color:#fff;font:11px sans-serif';for(const k in ZIC){const q=document.createElement('div');q.style.width='76px';q.innerHTML='<img src="'+ZIC[k]+'" style="width:70px;height:64px;object-fit:contain"><br>'+k;d.append(q);}document.body.append(d);return 0})()""");pg.wait_for_timeout(800);pg.screenshot(path='par/o/zic.png')
    ev("""(()=>{const d=document.getElementById('XX');d.innerHTML='';for(const n of ['CAMERINO','VISSO','PIEVEBOVIGLIANA','FIASTRA']){const c=document.createElement('canvas');c.width=c.height=420;d.append(c);zDivisa(c.getContext('2d'),10,10,400,kitOf(carTeam(n),null));}return 0})()""");pg.wait_for_timeout(300);pg.screenshot(path='par/o/zic2.png');b.close()
