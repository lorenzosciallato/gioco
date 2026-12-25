import sys,time
from playwright.sync_api import sync_playwright
from PIL import Image
INI="""(()=>{window.__s=[];window.__g=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){__s.push(+this.buffer.duration.toFixed(1));return o.apply(this,a);};const g=AudioParam.prototype.setTargetAtTime;AudioParam.prototype.setTargetAtTime=function(v,...a){__g.push(+v.toFixed(2));return g.call(this,v,...a);};})()"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((390,844),(360,645)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);pg=c.new_page();e=[];fs=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.add_init_script(INI)
        ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        def S(n,t=900):pg.wait_for_timeout(t);f=f'g102/s_{w}_{n}.png';pg.screenshot(path=f);fs.append(f)
        pg.goto('http://localhost:8133/dbg.html');S('0',2500);pg.locator('#zTap').tap();S('1',2600);S('2',7600)
        t=pg.locator('#ui').inner_text();pass
        pg.locator('#mSingle').tap();pg.wait_for_timeout(900);pg.locator('.zi-d button').nth(2).tap();S('3',500);pg.locator('#ziBack').tap();pg.wait_for_timeout(900)
        pg.locator('#mCar').tap();S('4',1500)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");S('5',1300)
        print('musica prima',pg.evaluate('__g.slice(-2)'));R=[]
        for d in(0,1,2):
            ev(f"ZIMP.dif={d};0");ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';cpEntra(CAR,g,home,home?g.a:g.h);return 0})()")
            pg.wait_for_timeout(3200);R.append([d,round(ev('STRDIFF'),3),round(ev("ROLL[CATEGORIA]*zDif(1.18,.85)"),2)])
            if d==1:S('6',600)
        print('difficolta',R,'st',ev('st'),'musica in partita',pg.evaluate('__g.slice(-2)'))
        pg.wait_for_timeout(2500);S('7',10);ev("MATCH.over=true;MATCH.started=false;st='hub';showModePicker()");S('8',3000);print('musica al menu',pg.evaluate('__g.slice(-2)'),ev('ZMODE'),pg.locator('.zmb').all_text_contents());S('9',2500)
        ev("ZIMP.dif=1;0");pg.locator('#mCar').tap();pg.wait_for_timeout(900);print(w,'errori',e)
        n=5;W=300;H=int(W*h/w);C=Image.new('RGB',((W+6)*n,(H+6)*2))
        for i,f in enumerate(fs):C.paste(Image.open(f).resize((W,H)),(i%n*(W+6),i//n*(H+6)))
        C.save(f'g102/w{w}.png');c.close()
