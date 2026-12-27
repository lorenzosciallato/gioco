from playwright.sync_api import sync_playwright
import sys,json
J="""(sel)=>{const R=document.getElementById('stage').getBoundingClientRect(),out=[];for(const e of document.querySelectorAll(sel)){const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(!r.width||c.visibility==='hidden')continue;if(r.left<R.left-1||r.right>R.right+1||r.bottom>R.bottom+1||r.top<R.top-1)out.push(['fuori',e.className||e.tagName,e.textContent.slice(0,20),Math.round(r.left),Math.round(r.right),Math.round(r.bottom)]);if(e.scrollWidth>e.clientWidth+1&&c.overflow!=='visible')out.push(['tronco',e.textContent.slice(0,24)]);}return out}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H,z in json.loads(sys.argv[1]):
        e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
        pg.goto('http://localhost:8133/dbg.html');w(1200);pg.locator('#zTap').click();w(6500)
        def gr():
            if z!=1:pg.evaluate("""z=>{const L=[...document.querySelectorAll('.zpz *,.zfil *')].filter(e=>e.style&&!e.dataset.zz&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())).map(e=>[e,parseFloat(getComputedStyle(e).fontSize)]);for(const[e,f]of L){e.dataset.zz=1;e.style.fontSize=f*z+'px';}}""",z);w(80)
        ev("CSL=1;carNew('Gianfrancesco','Leccamuffi');CAR.club='FIASTRA';carSeason();carSave();CSL=2;carNew('Mario','Rossi');CAR.club='PORTO RECANATI';CAR.year=12;CAR.cat='Seconda Categoria';carSave();CSL=1;0")
        pg.locator('#mCar').click();w(3400);gr();pg.screenshot(path=f'par/o/z{W}_c.png');r=[pg.evaluate(J,'.zfil .pa,.zfil #zBack,.zfil .dl')]
        ev("CSL=1;CAR=carLoad(1);zPro(zFix(CAR));CAR.stars=230;CAR.energy=34;CAR.sn={4:1};ZSNI=4;zSnack(0,()=>0);0");w(1300);gr();r.append(pg.evaluate(J,'.zpz button,.zpz h1,.zpz h2,.zpz .ef,.zpz .mo'));pg.screenshot(path=f'par/o/z{W}_s.png')
        pg.evaluate("document.querySelector('.zpz .ma').click()");w(2700);gr();pg.screenshot(path=f'par/o/z{W}_k.png');r.append(pg.evaluate(J,'.zpz button,.zpz h2,.zpz small'))
        r.append(pg.evaluate("[document.querySelector('.zpz').scrollHeight-document.querySelector('.zpz').clientHeight,document.querySelector('.zpz .pi').offsetHeight]"))
        print(W,H,z,json.dumps(r,ensure_ascii=False)[:900],e);pg.close()
    b.close()
