import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3]);T=f'par/o/L{W}_'
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(1200);sh=lambda n:pg.screenshot(path=T+n+'.png')
    pg.locator('#mSfi').tap();w(6500);pg.evaluate("document.querySelector('.zfd .ps').scrollTo(document.querySelector('.zfd .ps').clientWidth,0)");w(900)
    i=ev("ZSFD[1].L.findIndex(x=>x.id==='lei2016')");pg.locator(f'.zfd [data-x="1.{i}"]').tap();w(1500);sh('1scheda')
    pg.locator('.zfd .gi').tap();w(2600);sh('2casa');print('casa',pg.locator('.lgh').count(),ev("CAR.fx.length"))
    fuori=lambda:pg.evaluate("""()=>{const r=[];const S=document.querySelector('#stage').getBoundingClientRect();for(const e of document.querySelectorAll('#ui .zcol *, #zZa *')){if(!e.offsetParent||e.closest('.hxtk')||e.closest('svg')||e.classList.contains('co')||e.closest('.zghost')||e.className==='hal')continue;const q=e.getBoundingClientRect();if(q.width&&(q.left<S.left-1||q.right>S.right+1||q.bottom>S.bottom+1||q.top<S.top-1))r.push((e.className||e.tagName)+':'+(e.textContent||'').slice(0,14)+' '+[q.left,q.top,q.right,q.bottom].map(Math.round));else if(e.scrollWidth>e.clientWidth+1&&e.clientWidth&&getComputedStyle(e).overflow==='hidden')r.push('TAGLIO '+(e.textContent||'').slice(0,20));}return r}""")
    print('fuori',fuori())
    pg.locator('#hTab').tap();w(1200);sh('3classifica');pg.locator('#zBack').tap();w(1500)
    pg.locator('#hPlay').tap();w(900);sh('4sipario');w(2600);sh('5prima');print('campo',ev("st+' '+HOME.name+AWAY.name+' '+STAT.velocita+' '+CAR.rel.team"))
    pg.touchscreen.tap(W/2,H*.45);w(700);ev("MATCH.speed=3;0");n=0;ht=0
    for k in range(400):
        s=ev("st")
        if s.startswith(('aim','drib')):
            n+=1
            if n==1:w(600);sh('6azione')
            ev("st='fly';M.auto=false;M.kicked=true;"+("goal();" if n%2 else "fail('Fuori');")+"0")
        if ev("MATCH&&MATCH.halftime") and not ht:
            ht=1;w(900);sh('7intervallo');print('freccia',ev("zPB.hidden"));pg.locator('#pBack').tap();w(2200);sh('8ripresa');print('esce',ev("JSON.stringify([CAR.live&&CAR.live.m,CAR.live&&CAR.live.s])"),fuori());
            ev("CAR=null;showModePicker();0");w(1000);ev("zLgApri('lei2016');0");w(1500);pg.locator('#hPlay').tap();w(3800);print('ripreso',ev("JSON.stringify([MATCH.min,score,MATCH.halftime,st])"));sh('9ripreso')
            x=ev("JSON.stringify(commLayout().cbtn)");import json as j;x=j.loads(x);ev("MATCH.halftime=false;MATCH.speed=3;0")
        if s=='final':break
        w(130)
    w(2500);sh('Afinale');x=ev("JSON.stringify(score)");pg.touchscreen.tap(W/2,H*.88);w(1500);pg.touchscreen.tap(W/2,H*.88);w(1200)
    print('fine',x,pg.locator('.lgr').count(),n,fuori());sh('Bvoto')
    if pg.locator('#bk').count():pg.locator('#bk').tap();w(2200)
    sh('Ccasa');print(ev("JSON.stringify([CAR.round,CAR.energy,CAR.ma,CAR.apps])"),fuori())
    # avanti veloce: metà stagione
    def salta(a,g1,g2):
        ev(f"(()=>{{const C=CAR;while(C.round<{a}){{const f=C.fx[C.round];for(const g of f.games){{if(g.r){{g.hg=g.r[0];g.ag=g.r[1];}}else{{const m=C.round%5==3?1:{g1},o={g2};if(g.h==='LEI'){{g.hg=m;g.ag=o}}else{{g.hg=o;g.ag=m}}}}}}C.round++;}}carSave();carHome();}})();0")
    salta(20,2,1);w(2200);sh('Dmeta');print('meta',fuori());pg.locator('#hTab').tap();w(900);pg.locator('[data-t="2"]').tap();w(900);sh('Ecalendario');pg.locator('#zBack').tap();w(900)
    salta(33,2,0);w(1500)
    def finta(a,b_):
        ev(f"(()=>{{const C=CAR,g=carMyGame();C.cur={{home:g.h==='LEI',passes:1,fails:1,chances:4}};newMatch();score={{h:{a},a:{b_}}};gol={a};MATCH.energy=.4;zLgFine();}})();0");w(1200);pg.locator('#bk').tap();w(1500)
    k=0
    while not pg.locator('#zZa').count() and k<6:finta(2,0);k+=1
    w(700);sh('Fvinto');w(1500);sh('Gvinto2');print('vinto dopo',ev("CAR.round"),pg.locator('#zZa h2').text_content(),pg.evaluate("[localStorage.getItem('sz_sfide'),localStorage.getItem('sz_l_lei2016')]"),fuori())
    pg.locator('#zzR').tap();w(2000);salta(25,0,2);k=0;w(800)
    while not pg.locator('#zZa').count() and k<14:finta(0,2);k+=1
    w(1300);sh('Hperso');print('perso',ev("CAR.round"),pg.locator('#zZa h2').text_content())
    pg.locator('#zzB').tap();w(2500);sh('Ibacheca');print(ev("CAR===null"),pg.locator('.zfd .nm').text_content())
    pg.locator('.zfd .bk').tap();w(1800);pg.locator('#mCar').tap();w(2500);print('carriera',pg.locator('.zfil').count(),e);b.close()
