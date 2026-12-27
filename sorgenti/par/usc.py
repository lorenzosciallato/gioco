from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1);e=[];pg.on('pageerror',lambda x:e.append(str(x)))
    pg.add_init_script("""const oc=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(d===this.context.destination&&!window.AN){const n=window.AN=this.context.createAnalyser();n.fftSize=2048;oc.call(this,n);window.PK=0;const f=new Float32Array(2048);setInterval(()=>{n.getFloatTimeDomainData(f);for(const x of f)PK=Math.max(PK,Math.abs(x))},30)}return oc.call(this,d,...a)}""")
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mSingle').click();pg.wait_for_timeout(1200);pg.locator('#ziPv').click();pg.wait_for_timeout(900)
    for c in('Terza Categoria','Promozione','Serie C','Serie A'):
        pg.locator(f'[data-c="{c}"]').click()
        for q in('gol','no','palo'):
            pg.evaluate('PK=0');pg.locator(f'[data-q="{q}"]').click();pg.wait_for_timeout(300);print(c,q,'picco in uscita',round(pg.evaluate('PK'),2))
    pg.screenshot(path='par/usc.png');print(e);b.close()
