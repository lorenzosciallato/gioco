from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import json,io
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':360,'height':635},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(8000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.energy=60;ZVIS={};carHome();0");w(1200);pg.locator('#hPlay').click();w(3500)
    ev("WEATHER='sereno';MATCH.started=true;MATCH.min=44;MATCH.plan=[];MATCH.speed=1;MATCH.energy=.45;score.h=1;score.a=2;0");w(900);ev("ZCS.ev=[{m:9,k:HOME},{m:21,k:AWAY},{m:33,k:AWAY}];ZCS.min=45;MATCH.min=45;0");w(300)
    # orologio a mano: un fotogramma ogni 20 ms
    ev("(()=>{const r=requestAnimationFrame;window.__q=[];window.__pn=performance.now();window.requestAnimationFrame=f=>(__q.push(f),1);performance.now=()=>__pn;window.__st=d=>{__pn+=d;const q=__q;__q=[];q.forEach(f=>f(__pn))};})()");w(200)
    def fr(n,nome,d=20):
        o=[]
        for i in range(n):
            pg.evaluate("d=>__st(d)",d);im=Image.open(io.BytesIO(pg.screenshot(clip={'x':0,'y':0,'width':360,'height':520}))).convert('RGB');o.append(im)
        v=[ImageStat.Stat(ImageChops.difference(o[i-1],o[i]).convert('L')).mean[0] for i in range(1,n)];print(nome,[round(x,1) for x in v]);return o
    a=fr(3,'prima');ev("MATCH.halftime=true;0");A=fr(24,'inizio');A=a+A
    fr(30,'fermo');l=json.loads(ev("JSON.stringify(commLayout())"));pg.mouse.click(l['cbtn']['x']+l['cbtn']['w']/2,l['cbtn']['y']+l['cbtn']['w']/2);B=[];B=fr(82,'fine')
    def st(o,ix,f):
        W=Image.new('RGB',(len(ix)*250,360))
        for k,i in enumerate(ix):W.paste(o[i].resize((246,355)),(k*250,0))
        W.save(f)
    st(A,[2,3,5,8,11,15,20],'par/o/m.png');st(B,[24,32,38,44,50,55,60,63,68],'par/o/m2.png');print(e);b.close()
