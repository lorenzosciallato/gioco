from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.goto('http://localhost:8181/');pg.wait_for_timeout(1200);pg.evaluate("__g.ferma();0")
    for n in(69,35,10,5,3,1):
        pg.evaluate("__g.parti();for(let i=0;i<330;i++)__g.muovi(1/60);__g.mette({uccidi:%d});0"%n)
        r=pg.evaluate("""()=>{let d=0,x=null,P=0;for(let i=0;i<120;i++){__g.N.inv=9;__g.muovi(1/60);const h=__g.E.find(h=>h.v);if(!h)break;if(x!==null)d+=Math.abs(h.x-x);x=h.x;P=Math.max(P,__g.P);}return [__g.vive,Math.round(d/2),__g.P]}""");print('vive',r[0],'velocita',r[1],'schermi/s',round(r[1]/1290,2),'piume dopo 2s',r[2])
    print(e)
