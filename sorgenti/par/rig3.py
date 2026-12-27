import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(300);ev("zRgVia();0")
    def giro(tira,para,nome):
        n=0
        for k in range(900):
            if pg.locator('#zZa').count():break
            s=ev("st==='aim'?'a':st==='scena'&&M.zz.p&&M.zz.c==null&&M.zz.f<1&&M.zz.t>.5?'p':''")
            if s=='a':
                w(250)
                if n==0:pg.screenshot(path=f'par/o/Q{W}_{nome}t.png');print('pulsanti nascosti',pg.locator('#zRg .bt').is_hidden())
                n+=1;ev("st='fly';M.auto=false;M.kicked=true;"+("goal()" if tira else "fail('Fuori')")+";0");w(400)
            elif s=='p':
                if para:ev("M.zz.im=false;M.zz.fu=false;M.zz.t=Math.max(M.zz.t,M.zz.tk-.6);0")
                k_=ev("M.zz.s") if para else (1 if ev("M.zz.s")<1 else -1);pg.locator(f'#zRg [data-c="{k_}"]').tap();w(500);print('p',ev('JSON.stringify([M.zz.t,M.zz.tk,M.zz.c,M.zz.f])'),flush=True)
            w(90)
        w(1400);pg.screenshot(path=f'par/o/Q{W}_{nome}.png');print(nome,ev("JSON.stringify(ZRG)"),pg.locator('#zZa h2').text_content(),pg.locator('#zZa .ta').text_content())
    giro(0,0,'perso');pg.locator('#zzR').tap();w(1200);pg.screenshot(path=f'par/o/Q{W}_sip.png');w(3300);print('di nuovo',ev("JSON.stringify(ZRG)"),pg.locator('#zRg').count());giro(1,1,'vinto');pg.locator('#zzB').tap();w(2600)
    print(pg.locator('.zfd .nm').text_content(),pg.evaluate("localStorage.getItem('sz_sfide')"),pg.locator('#zRg').count(),ev("[ZPV,ZRG,ZOOM].join()"));pg.locator('.zfd .bk').tap();w(1800);pg.locator('#mCar').tap();w(2500);print('carriera',pg.locator('.zfil').count())
    ev("zRgVia();0");w(6000);pg.locator('#zRg .bk').tap();w(2500);print('esco a meta',pg.locator('.zfd').count(),pg.locator('#zRg').count(),e);b.close()
