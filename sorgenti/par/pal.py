import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(300);T=f'par/o/X{W}_'
    ev("ZSFQ=1;ZSFP=2;showModePicker();setTimeout(zSfApri,90);0");w(3000);pg.screenshot(path=T+'a.png');i=ev("ZSFD[2].L.findIndex(x=>x.id==='col1999')");pg.locator(f'.zfd [data-x="2.{i}"]').tap();w(1500);pg.screenshot(path=T+'b.png');pg.locator('.zfd .gi').tap();w(5000)
    def giro(piano,nome):
        n=0;righe=[];shot=0
        for k in range(1500):
            if pg.locator('#zZa').count():break
            ev("MATCH&&(MATCH.speed=3);0")
            if ev("!!(MATCH&&MATCH.halftime)"):
                w(500);import json as j;q=j.loads(ev("JSON.stringify(commLayout().cbtn)"));s=W/ev("W")
                if nome=='vinto':pg.screenshot(path=T+'ht.png')
                pg.touchscreen.tap((q['x']+q['w']/2)*s,(q['y']+q['h']/2)*s);w(2200)
            if ev("st==='scena'&&!!M&&!!M.zz.p&&M.zz.c==null&&M.zz.f<1&&M.zz.t>.5"):
                if n==0:pg.screenshot(path=T+nome+'_p.png')
                ev("M.zz.t=Math.max(M.zz.t,M.zz.tk-.6);0");v=ev("M.zz.s");k_=v if piano[n] else (1 if v<1 else -1);n+=1;pg.locator(f'#zRg [data-c="{k_}"]').tap();w(400)
            if ev("st")=='comm':
                l=ev("MATCH.lines.slice(-3).map(x=>(x.min||'')+' '+x.text).join('|')")
                for x in l.split('|'):
                    if x not in righe:righe.append(x)
                if ev("MATCH.min")==12 and not shot:shot=1;w(100);pg.screenshot(path=T+nome+'_c.png')
            w(60)
        w(1500);pg.screenshot(path=T+nome+'.png');print(nome,n,pg.locator('#zZa h2').text_content(),pg.locator('#zZa .ta').text_content());return righe
    giro([0],'perso');pg.locator('#zzR').tap();w(4800);print('\n'.join(giro([1,1,1],'vinto')))
    pg.locator('#zzB').tap();w(2600);print(pg.locator('.zfd .nm').text_content(),pg.evaluate("localStorage.getItem('sz_sfide')"),pg.locator('#zRg').count(),e);b.close()
