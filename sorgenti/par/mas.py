import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(300);T=f'par/o/M{W}_'
    ev("ZSFQ=1;ZSFP=1;showModePicker();setTimeout(zSfApri,90);0");w(3000);pg.screenshot(path=T+'a.png');i=ev("ZSFD[1].L.findIndex(x=>x.id==='ctn2009')");pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1500);pg.screenshot(path=T+'b.png');pg.locator('.zfd .gi').tap()
    def tiro(nome,ang,pw,v,foto=0):
        for _ in range(200):
            s=ev("st")
            if s=='scena' and foto and ev("!!M&&!!M.ms&&M.zz.t>.8") and foto==1:foto=2;pg.screenshot(path=T+'c.png')
            if s=='aim':break
            w(50)
        w(250);pg.screenshot(path=T+nome+'_d.png')
        ev(f"aim={{sx:0,sy:0,cx:0,cy:0,power:{pw},dPow:{pw},ang:-Math.PI/2+Math.atan2(GX-M.ball.x,M.ball.y)+{ang},active:false}};classify();startStrike();0");w(500)
        if foto:pg.screenshot(path=T+'s.png')
        ev(f"strike.hit={{u:0,v:{v},px:100,py:300,t:.1,mis:false}};st='hit';0")
        for k in range(9):
            w(330)
            if foto:pg.screenshot(path=T+f'f{k}.png')
        r=ev("res?JSON.stringify([res.kind,res.sub]):st");w(3500);pg.screenshot(path=T+nome+'.png');print(nome,r,pg.locator('#zZa h2').text_content() if pg.locator('#zZa').count() else 'NIENTE',ev("st"))
    tiro('fuori',.25,.8,.4);pg.locator('#zzR').tap();tiro('corto',0,.45,.3);pg.locator('#zzR').tap();tiro('gol',.02,.82,.45,1)
    pg.locator('#zzB').tap();w(2800);pg.screenshot(path=T+'e.png');print(pg.locator('.zfd .nm').text_content(),pg.evaluate("localStorage.getItem('sz_sfide')"),e)
    print(ev(r"""(()=>{const O={},G=()=>(Math.random()+Math.random()+Math.random()-1.5)*1.15;zMsVia(1);const z=ZCALM;
      for(const [nm,sa,sp,sv] of [['precisi',1.5,.05,.12],['bravi',2.5,.08,.2],['medi',4,.12,.3],['a caso',9,.25,.5]]){let g=0,N=250,R={};for(let i=0;i<N;i++){ZDC={};zMsScena();let q=0;while(st==='scena'&&q++<400)update(.02);aim={power:clamp(.82+G()*sp*2,.1,1),ang:-Math.PI/2+Math.atan2(GX+pick([-2,0])-M.ball.x,M.ball.y)+G()*sa*2/57.3,active:false};classify();strike={};doKick(clamp(G()*sv*1.4,-1,1),clamp(.45+G()*sv*2,-1,1),false);q=0;while(st==='fly'&&q++<900)update(.0167);const k=res?res.kind+'/'+(res.sub||''):st;R[k]=(R[k]||0)+1;if(res&&res.kind==='goal')g++;}O[nm]=[Math.round(100*g/N)+'%',R];}
      zZaPulisci();return JSON.stringify(O);})()"""));print(e);b.close()
