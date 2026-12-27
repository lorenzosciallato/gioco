from playwright.sync_api import sync_playwright
from PIL import Image
import sys
W,H=int(sys.argv[1]),int(sys.argv[2]);cats=sys.argv[3].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:400]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);n=0
    def sh():
        global n;pg.screenshot(path=f'par/p{W}_{n}.png');n+=1
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500)
    ev("""(()=>{const C=SND.ctx,a=C.createAnalyser();a.fftSize=2048;a.smoothingTimeConstant=0;SND.efx.connect(a);const d=new Float32Array(2048);window.RG=[];setInterval(()=>{a.getFloatTimeDomainData(d);let e=0;for(const x of d)e+=x*x;RG.push([C.currentTime,10*Math.log10(e/2048+1e-9)])},40);return 0})()""")
    pg.locator('#mSingle').click();pg.wait_for_timeout(1200);sh();pg.locator('#ziPv').click();pg.wait_for_timeout(900);sh()
    for c in cats:
        pg.locator(f'[data-c="{c}"]').click();pg.wait_for_timeout(300)
        for q in ('gol','no'):
            pg.evaluate('RG.length=0');pg.locator(f'[data-q="{q}"]').click();pg.wait_for_timeout(7000)
            R=pg.evaluate('RG');t0=next((r[0] for r in R if r[1]>-45),0);f=lambda a,z:[r[1] for r in R if t0+a<r[0]<t0+z];av=lambda L:round(sum(L)/max(1,len(L)),1);print(c,q,'prima',av(f(.6,1.4)),'boato',av(f(2.9,4.4)),'dopo',av(f(5.6,6.4)))
        if c==cats[0]:sh()
        pg.locator('#zpGo').click();pg.wait_for_timeout(4200);print('  partita',ev("[st,CATEGORIA,HOME.name,AWAY.name,STAT.potenza,MATCH.away,JSON.stringify(ZTIFO.stato)]"));
        if c==cats[0]:sh()
        if c==cats[-1]:
            ev("MATCH.started=true;newMoment('A',false);while(!M.mates.some(m=>{const x=wx(m.x),y=wy(m.y);return x>110&&x<280&&y>150&&y<500&&m.y>6}))newMoment('A',false);st='aim';M.presser=null;0");pg.wait_for_timeout(400)
            x,y=ev("(()=>{const m=M.mates.find(m=>{const x=wx(m.x),y=wy(m.y);return x>110&&x<280&&y>150&&y<500&&m.y>6});return [wx(m.x),wy(m.y)-S]})()");d=-1 if x>W/2 else 1
            pg.mouse.move(x,y);pg.mouse.down();pg.mouse.move(x+d*30,y-10,steps=4);pg.mouse.move(x+d*85,y-35,steps=6);pg.wait_for_timeout(150);sh();pg.mouse.up();pg.wait_for_timeout(500);sh()
            ev("MATCH.min=90;MATCH.over=true;MATCH.overT=5;st='final';0");pg.wait_for_timeout(300);pg.mouse.click(W/2,H/2);pg.wait_for_timeout(1500);print('  fine',ev("[st,ZPV,MATCH]"),pg.locator('#zpGo').count());sh()
        else:
            [pg.mouse.click(W*.16,H*.77),pg.wait_for_timeout(300),pg.mouse.click(W*.84,H*.77),pg.wait_for_timeout(300),pg.locator('#pBack').click()];pg.wait_for_timeout(1200);print('  indietro',ev("[st,ZPV]"),pg.locator('#zpGo').count())
    pg.locator('#zpBk').click();pg.wait_for_timeout(600);print('menu',pg.locator('.zmb').count(),e);b.close()
h=600;w=int(W*h/H);o=Image.new('RGB',(w*n,h));[o.paste(Image.open(f'par/p{W}_{i}.png').resize((w,h)),(i*w,0)) for i in range(n)];o.save(f'par/pv{W}.png')
