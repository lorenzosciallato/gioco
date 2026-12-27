import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;T=f'par/o/O{W}_';sh=lambda n:pg.screenshot(path=T+n+'.png')
    # stagione vecchia con le date sbagliate
    ev("(()=>{const C=zLgNuova('mln1983');for(const f of C.fx){const d=new Date(f.date);d.setFullYear(d.getFullYear()+100);f.date=d.getTime();}for(let i=0;i<20;i++){for(const g of C.fx[i].games){if(g.r){g.hg=g.r[0];g.ag=g.r[1];}else{g.hg=1;g.ag=1;}}}C.round=20;localStorage.setItem('sz_l_mln1983',JSON.stringify(C));zLgApri('mln1983');})();0");w(2200);sh('a')
    print([ev(f"chDateStr(CAR.fx[{i}].date)") for i in (0,1,20,37)],pg.locator('.lgk small').text_content())
    for k,n in enumerate('bcd'):
        if k==0:pg.locator('#hTab').tap()
        else:pg.locator(f'[data-t="{k}"]').tap()
        w(900);sh(n)
    pg.locator('[data-t="0"]').tap();w(300);pg.locator('#zBack').tap();w(1300);pg.locator('#hPlay').tap();w(5200);sh('e');print('tv',ev("!!document.getElementById('zTv')"),ev("cpLab()"))
    ev("MATCH.started=true;newMoment('A');st='aim';0");w(500);sh('f');ev("WEATHER='sereno';buildTexts();buildGrass();buildWeatherMap();buildPitchTex();buildPitchCache();buildStrikeBG();newMoment('A');st='aim';0");w(700);sh('m');ev("aim={sx:0,sy:0,cx:0,cy:0,power:.8,dPow:.8,ang:-1.5,active:false};classify();startStrike();strike.vx*=.25;strike.vy=0;strike.ay=0;0");w(500);sh('n');ev("st='aim';0")
    ev("CAR.cur={home:carMyGame().h===CAR.club,passes:1,fails:1,chances:4};M=null;st='comm';score={h:2,a:1};gol=1;zLgFine();0");w(1200);sh('g');print('tv dopo',ev("!!document.getElementById('zTv')"));pg.locator('#bk').tap();w(1500);pg.locator('#lgB').tap();w(2500);print('tv bacheca',ev("!!document.getElementById('zTv')"))
    ev("document.querySelector('.zfd').remove();zLgApri('lei2016',1);0");w(1500);sh('h');print(pg.locator('.lgk small').text_content(),e);b.close()
