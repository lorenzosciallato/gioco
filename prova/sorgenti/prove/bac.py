import sys;sys.path.insert(0,'par')
from tuo import *
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    ev("localStorage.setItem('sz_sfide',JSON.stringify({rmn1984:1,spz1944:1,cls2000:1,scl2026:1,mln1983:2,npl1962:1,sas1914:1,zai1974:1}));0")
    if len(sys.argv)>3:cd=c.new_cdp_session(pg);cd.send('Emulation.setCPUThrottlingRate',{'rate':int(sys.argv[3])})
    ev("window.__f=[];(function g(t){__f.push(t);requestAnimationFrame(g)})(0);ZSFQ=0;ZSFP=0;showModePicker();setTimeout(zSfApri,90);0")
    for i,t in enumerate((700,900,2600)):
        w(t);pg.screenshot(path=f'par/im/bac{W}_{i}.png') if len(sys.argv)<4 else 0
    w(1500)
    print(W,H,ev("(()=>{const F=__f.slice(3),D=F.slice(1).map((v,i)=>v-F[i]).sort((a,b)=>a-b);return JSON.stringify({n:D.length,med:D[D.length>>1]|0,p95:D[D.length*.95|0]|0,max:D[D.length-1]|0})})()"),e[:2],ev("(document.querySelectorAll('.zfd *').length)"))
    for k in range(1,4):
        ev(f"(()=>{{const q=document.querySelector('.zfd');const B=[...q.querySelectorAll('button')].map(x=>x.className+'|'+(x.getAttribute('aria-label')||x.textContent).slice(0,20));window.__B=B.join(' ; ')}})();0")
    print(ev("__B")[:700]);b.close()
