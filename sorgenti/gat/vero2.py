from playwright.sync_api import sync_playwright
import cv2,numpy as np
fs=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((390,844),(1084,788)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<500,is_mobile=w<500,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]))
        ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);R=ev("(()=>{const q=stage.getBoundingClientRect();return[q.left,q.width]})()")
        def foto():pg.screenshot(path='gat/t.png');i=cv2.imread('gat/t.png')[:,int(R[0]*2):int((R[0]+R[1])*2)];fs.append(cv2.resize(i,(300,int(300*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA))
        def cinque():
            P=ev("(()=>{const q=stage.getBoundingClientRect(),W=stage.clientWidth,H=stage.clientHeight,k=Math.max(W/1290,H/2293)*2.15*ZQ.s;return [q.left+W/2+(290-300)*k,q.top+H+ZQ.d+(895-2293/2.15)*k]})()")
            for i in range(5):pg.mouse.click(*P);pg.wait_for_timeout(230)
        ev("zScene('m1',0);0");pg.wait_for_timeout(1300);foto();cinque();pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.G)')")
        pg.evaluate("window.__d=[];(function f(t){if(window.__p)__d.push(t-__p);window.__p=t;requestAnimationFrame(f)})()")
        pg.wait_for_timeout(8300);foto();pg.wait_for_function("window.__ev('ZMAI===null')",timeout=60000);pg.wait_for_timeout(300);d=pg.evaluate("__d");print(w,'fotogrammi ms medio',round(float(np.mean(d)),1),'95%',round(float(np.percentile(d,95)),1),'max',round(max(d),1));foto()
        print('costume resta',ev("!!ZCOST"),'tele rimaste',ev("zSc.querySelectorAll('canvas').length"));cinque();pg.wait_for_timeout(300);print('ritocco: niente',ev("ZMAI"))
        pg.locator('#mNew').click();pg.wait_for_timeout(500);foto();pg.wait_for_timeout(2300);pg.locator('.zlc [data-z=in]:not([hidden])').click();pg.wait_for_timeout(2600);foto()
        ev("zScene('m2',0);0");pg.wait_for_timeout(500);ev("zScene('m1',0);0");pg.wait_for_timeout(900);foto();print('cane tornato',not ev("!!ZCOST"))
        # disturbo: Locura e Carriera a meta' scena
        cinque();pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.G)')");pg.wait_for_timeout(3000);pg.locator('#mNew').click();pg.wait_for_timeout(2600);foto();print('Locura a meta',ev("ZMAI"));pg.locator('.zlc [data-z=in]:not([hidden])').click();pg.wait_for_timeout(2600);foto()
        cinque();pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.G)')",timeout=8000);pg.wait_for_timeout(3000);pg.locator('#mCar').click();pg.wait_for_timeout(1500);foto();print('Carriera a meta',ev("ZMAI"),ev("ZMODE"),e);c.close()
H=max(f.shape[0] for f in fs);fs=[cv2.copyMakeBorder(f,0,H-f.shape[0],0,3,cv2.BORDER_CONSTANT) for f in fs];n=5;fs+=[fs[0]*0]*((-len(fs))%n);cv2.imwrite('gat/V.png',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)]))
