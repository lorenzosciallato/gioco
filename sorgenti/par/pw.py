from playwright.sync_api import sync_playwright
import sys
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:400]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.add_init_script("""window.LOG=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(t){LOG.push([+(this.buffer.duration).toFixed(1),+(t-this.context.currentTime).toFixed(2)]);return o.apply(this,arguments)};""")
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500)
    ev("""(()=>{const C=SND.ctx,a=C.createAnalyser();a.fftSize=2048;a.smoothingTimeConstant=0;SND.efx.connect(a);const d=new Float32Array(2048);window.RG=[];setInterval(()=>{a.getFloatTimeDomainData(d);let e=0;for(const x of d)e+=x*x;RG.push([C.currentTime,10*Math.log10(e/2048+1e-9)])},40);return 0})()""")
    pg.locator('#mSingle').click();pg.wait_for_timeout(1200);pg.locator('#ziPv').click();pg.wait_for_timeout(900)
    for c,Q in(('Terza Categoria',('gol','app','no','palo')),('Serie A',('gol','app','no','palo'))):
        pg.locator(f'[data-c="{c}"]').click()
        for q in Q:
            pg.evaluate('RG.length=0');pg.locator(f'[data-q="{q}"]').click();pg.wait_for_timeout(5600);R=pg.evaluate('RG');t0=next((r[0] for r in R if r[1]>-45),0);f=lambda a,z:[r[1] for r in R if t0+a<r[0]<t0+z];av=lambda L:round(sum(L)/max(1,len(L)),1);print(c,q,'prima',av(f(.6,1.4)),'reazione',av(f(2.8,4)))
    pg.screenshot(path=f'par/w{W}.png');pg.locator('#zpGo').click();pg.wait_for_timeout(4500);ev("MATCH.started=true;MATCH.plan=[];0")
    def L(n,js,w=350):
        pg.evaluate('LOG.length=0');ev(js+';0');pg.wait_for_timeout(w);print('  ',n,pg.evaluate('JSON.stringify(LOG)'),ev("ZTIFO.stato.te"))
    ev("MATCH.hold=99;0")
    L('attacco nostro',"sfx('attacco','h')",900);pg.wait_for_timeout(1500);L('sfumato',"sfx('sfuma','h')");pg.wait_for_timeout(2500);L('loro sbagliano',"sfx('sfuma','a')");pg.wait_for_timeout(2500)
    ev("MATCH.hold=99;0")
    L('gol nostro in telecronaca',"score.h++;addLine('GOL!','h',null,true)");pg.wait_for_timeout(1500);ev("MATCH.min=20;MATCH.hold=99;0");L('gol loro in telecronaca',"score.a++;addLine('GOL!','a',null,true)");pg.wait_for_timeout(2600)
    L('passaggio',"newMoment('A',false);st='fly';M.kicked=true;M.dist=22;passOK(M.mates[0])");print(e);b.close()
