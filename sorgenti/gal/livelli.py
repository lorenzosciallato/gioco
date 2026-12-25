# un giocatore discreto (non perfetto) arriva a che livello? e quanto dura?
import re
from playwright.sync_api import sync_playwright
BOT=re.search(r'BOT="""(.*?)"""',open('lotta.py').read(),re.S)[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.goto('http://localhost:8181/');pg.wait_for_timeout(1200);pg.evaluate("__g.ferma();0");pg.evaluate(BOT+";0")
    for g in range(4):
        pg.evaluate("__g.parti()");L={};t=0;v=3
        while pg.evaluate("__g.stato")=='gioco' and t<900:
            pg.evaluate("bot(30)");t+=.5;o,w,h,lo=pg.evaluate("[__g.onda,__g.vite,__g.guano.length,Math.max(...__g.E.filter(h=>h.v).map(h=>h.y),0)]");q=L.setdefault(o,[t,0,0,round(lo)]);q[1]=round(t-q[0],1);q[2]=max(q[2],h)
        print('partita',g,'livello',o,'punti',pg.evaluate("__g.punti"),'sec',t,{k:v[1:] for k,v in L.items()})
    print(e)
