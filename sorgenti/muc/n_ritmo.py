from playwright.sync_api import sync_playwright
import numpy as np
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});pg.route('**/fonts.g*/**',lambda r:r.abort());pg.goto('http://localhost:8177/index.html');pg.wait_for_function('__g.stato=="attesa"');pg.add_script_tag(path='bot2.js')
    for i in range(5):pg.mouse.click(62,620)
    pg.evaluate("""()=>{const g=__g;g.fermo=true;window.L=[];window.tt=0;const p0=g.passo;g.passo=d=>{p0(d);tt+=d;for(const o of g.ob)if(!o.seg&&o.x+o.w/2<g.M.x+40){o.seg=1;L.push([tt,g.v,o.x]);}};}""")
    r=pg.evaluate('bot(110000)');L=np.array(pg.evaluate('L'));print(r[:4],'durata',L[-1,0])
    G=[L[0]]
    for a in L[1:]:
        if a[2]-G[-1][2]>a[1]*.45:G.append(a)
    G=np.array(G);d=np.diff(G[:,0]);t=G[1:,0]
    for a,z in((0,20),(20,50),(50,90),(90,130),(130,400)):
        q=d[(t>=a)&(t<z)]
        if len(q):print(f'{a}-{z}s','un ostacolo ogni',round(float(np.median(q)),2),'s  min',round(q.min(),2),' velocita',round(float(np.median(G[1:,1][(t>=a)&(t<z)]))))
