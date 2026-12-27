import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(1500)
    ev("zZaVia(1);0");w(1500);
    for i in range(40):
        if ev('st')=='scena':break
        w(200)
    w(900);pg.touchscreen.tap(W/2,H/2);w(700);print('salto scena',ev("st"),pg.locator('#zTab').count())
    ev("MATCH.speed=3;0")
    def giro(voto,nome):
        tipi=[];n=0
        for i in range(400):
            s=ev("st+'|'+(MATCH?MATCH.min:'')+'|'+(M&&M.type||'')")
            if pg.locator('#zZa').count():break
            if s.startswith(('aim','drib')):
                if n==0:pg.screenshot(path=f'par/o/zg{W}_{nome}.png')
                tipi.append(s);v=voto[n] if n<len(voto) else 0;n+=1
                ev("st='fly';M.auto=false;M.kicked=true;"+("goal();" if v==1 else "end('pass','',{chain:true});" if v==2 else "fail('Fuori');")+"0");w(300)
            w(150)
        w(1400);pg.screenshot(path=f'par/o/ze{W}_{nome}.png')
        print(nome,tipi,ev("JSON.stringify([score,MATCH.min,ZSD])"),pg.locator('#zZa h2').text_content())
    giro([0,1,0],'perso');pg.locator('#zzR').tap();w(1500);ev("MATCH.speed=3;0")
    giro([2,1,1,1],'vinto')
    pg.locator('#zzB').tap();w(2200);pg.screenshot(path=f'par/o/zb{W}.png');print(pg.evaluate("[localStorage.getItem('sz_sfide'),document.querySelector('.zfd .nm').textContent,document.querySelectorAll('.zfd .si').length,!!document.getElementById('zTv')]"))
    pg.locator('.zfd .bk').tap();w(1800);pg.locator('#mCar').tap();w(3000);print('menu e carriera ok',pg.locator('.zfil').count(),ev("ZPV"),e);b.close()
