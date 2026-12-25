from playwright.sync_api import sync_playwright
import collections
with sync_playwright() as p:
    b=p.chromium.launch();C=collections.Counter();ok=0;N=12
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:200]));pg.route('**/fonts.g*/**',lambda r:r.abort());pg.goto('http://localhost:8177/index.html');pg.wait_for_function('__g.stato=="attesa"');pg.add_script_tag(path='bot2.js')
    for i in range(5):pg.mouse.click(62,620)
    R=[];pg.evaluate('__g.fermo=true')
    for t in range(N):
        r=pg.evaluate('bot(90000)');R.append(r)
        if r[0]=='ko':print(r)
        else:ok+=1
        if t==0:print('ms',pg.evaluate('(()=>{const a=performance.now();for(let i=0;i<40;i++)__g.disegna();__g.X.getImageData(0,0,1,1);return (performance.now()-a)/40})()'),pg.evaluate('[__g.sce.length,__g.ob.length]'))
        pg.evaluate('document.getElementById("ri").click()')
    print('max',sorted(x[2] for x in R),ok,'su',N,e)
