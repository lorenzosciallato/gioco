from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import json
with sync_playwright() as p:
    b=p.chromium.launch();e=[];pg=b.new_page(viewport={'width':360,'height':635},device_scale_factor=2);pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
    pg.goto('http://localhost:8133/dbg.html');w(1500);pg.locator('#zTap').click();w(8000)
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.energy=60;ZVIS={};carHome();0");w(1200);pg.locator('#hPlay').click();w(3500)
    ev("WEATHER='sereno';MATCH.started=true;MATCH.min=44;MATCH.plan=[];MATCH.speed=1;0");w(400);ev("MATCH.min=45;MATCH.halftime=true;MATCH.energy=.45;score.h=1;score.a=2;0");w(1800)
    # tempi veri: quanto costa ogni fotogramma attorno al passaggio
    ev("window.__t=[];if(!window.__dc){window.__dc=drawComm;drawComm=()=>{const a=performance.now();__dc();__t.push([Math.round(a),+(performance.now()-a).toFixed(1),MATCH.halftime?1:0,MATCH.min,ZCS.min,ZCS.front.toFixed(3)])}}0")
    l=json.loads(ev("JSON.stringify(commLayout())"));pg.mouse.click(l['cbtn']['x']+l['cbtn']['w']/2,l['cbtn']['y']+l['cbtn']['w']/2);w(1700)
    t=pg.evaluate("__t");k=[i for i in range(1,len(t)) if t[i][2]!=t[i-1][2]]
    for i in k:
        for x in range(max(1,i-3),min(len(t),i+5)):print(t[x],'intervallo',t[x][0]-t[x-1][0])
    print('peggiore',max(x[1] for x in t),e)
    # ultimo istante contro il primo
    ev("MATCH.min=45;MATCH.halftime=true;MATCH.pending=null;MATCH.lines=[MATCH.lines[0]];ZCS.min=45;window.__rn=performance.now.bind(performance);0");w(1500)
    ev("window.__fz=__rn();performance.now=()=>__fz;ZCS.ht1=__fz;ZCS.ht0=__fz-3000;ZCS.hk=3;ZCS.hb=[];ZCS.hx=__fz-2010/1.75;0");w(150);pg.screenshot(path='par/o/sa.png');ev("ZCS.hx=__fz-2030/1.75;0");w(150);pg.screenshot(path='par/o/sb.png');print(ev("MATCH.halftime"))
    A,B=[Image.open(f'par/o/s{x}.png').convert('RGB') for x in 'ab'];D=ImageChops.difference(A,B);print('riquadro diverso',D.getbbox());D.point(lambda v:min(255,v*4)).save('par/o/sd.png');b.close()
