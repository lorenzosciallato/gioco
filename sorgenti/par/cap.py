from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in ['vecchio','dbg']:
        pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto(f'http://localhost:8133/{f}.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';CAR.cap=1;cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
        ev("MATCH.started=true;newMoment('A',false);st='aim';0");pg.wait_for_timeout(600)
        q=ev("(()=>{const m=M.mates.find(m=>{const x=wx(m.x),y=wy(m.y);return x>60&&x<330&&y>150&&y<700&&m.y>6});return m?[wx(m.x),wy(m.y)-S,m.x,m.y]:null})()")
        x,y=q[0],q[1];d=-1 if x>195 else 1
        pg.mouse.move(x,y);pg.mouse.down();pg.mouse.move(x+d*40,y-10,steps=4);pg.mouse.move(x+d*110,y-20,steps=6);pg.mouse.up()
        L=[]
        for i in range(5):
            L.append(ev("[+M.cmd.m.x.toFixed(2),+M.cmd.m.y.toFixed(2),+Math.hypot(M.cmd.m.vx||0,M.cmd.m.vy||0).toFixed(2)]"));pg.screenshot(path=f'par/cap_{f}_{i}.png');pg.wait_for_timeout(600)
        print(f,L,ev("[M.cmd.x,M.cmd.y].map(v=>+v.toFixed(1))"),ev("st"))
        # ora calcio altrove: il compagno continua
        print(ev("""(()=>{const c=M.cmd,m=c.m,a=[m.x,m.y];aim={sx:0,sy:0,cx:0,cy:0,power:.8,ang:Math.atan2(-M.ball.y,GX+3-M.ball.x),dPow:.8,dAng:null,maxed:false,active:false};classify();M.pressing=false;strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:false,volley:false,hit:null};st='hit';doKick(0,.1,false);let v=0;const vv=Math.hypot(M.ball.vx,M.ball.vy);for(let i=0;i<30&&st==='fly';i++)update(1/60);return [vv,Math.hypot(m.x-a[0],m.y-a[1])]})()"""))
        if f=='dbg':
            for pw in [0,20,45,62,90,100]:
                print(pw,ev("""((p)=>{STAT.potenza=p;let mx=0;for(let k=0;k<40;k++){newMoment('A',false);aim={sx:0,sy:0,cx:0,cy:0,power:1,ang:-Math.PI/2,dPow:1,dAng:null,maxed:false,active:false};classify();M.pressing=false;strike={x:W/2,y:H/2,r:50,r0:50,vx:0,vy:0,ay:0,t:0,dur:1,rot:0,head:false,volley:false,hit:null};st='hit';doKick(0,.05,false);mx=Math.max(mx,Math.hypot(M.ball.vx,M.ball.vy))}return +mx.toFixed(1)})(%d)"""%pw))
        print(e);pg.close()
