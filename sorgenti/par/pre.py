from playwright.sync_api import sync_playwright
import sys,json
from PIL import Image
P=[('CIVITANOVESE','MACERATESE')]
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H in json.loads(sys.argv[1]):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
        pg.goto('http://localhost:8133/dbg.html');w(1200);pg.locator('#zTap').click();w(6500)
        ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0")
        N=json.loads(ev("JSON.stringify([...new Set([...Object.keys(CT_ALL),...Object.keys(XT)])])"))
        L=sorted(N,key=lambda n:-len(n))[:14]+sorted(N,key=lambda n:-max(map(len,n.split())))[:8];L=list(dict.fromkeys(L))
        if W==360:print(len(N),L)
        f=[]
        for i in range(0,len(L)-1,2):
            a,c=L[i],L[i+1]
            ev(f"(()=>{{const C=CAR,g=C.fx[C.round].games.find(g=>g.h===C.club||g.a===C.club);const o=C.club;C.club={json.dumps(a)};g.h=C.club;g.a={json.dumps(c)};C.lg=null;C.cur=null;const q=[g.h,g.a];carLg()[0]=q[0];carLg()[1]=q[1];cpEntra(C,g,true,g.a);}})()")
            w(520);s=f'par/o/pp{W}_{i}a.png';pg.screenshot(path=s);w(3400);t=f'par/o/pp{W}_{i}b.png';pg.screenshot(path=t);f+=[s,t]
            ev("st='hub';carHome()");w(500)
        I=[Image.open(x).convert('RGB').resize((W*7//10*1,H*7//10)) for x in f];n=8;w0,h0=I[0].size
        for k in range(0,len(I),n):
            c=Image.new('RGB',(w0*n+4*n,h0));[c.paste(x,(j*(w0+4),0)) for j,x in enumerate(I[k:k+n])];c.save(f'par/o/PP{W}_{k//n}.png')
        print(W,H,len(f),e);pg.close()
    b.close()
