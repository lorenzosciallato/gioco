import sys,re;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;T=f'par/o/J{W}_';sh=lambda n:pg.screenshot(path=T+n+'.png')
    fuori=lambda:pg.evaluate("""()=>{const r=[];const S=document.querySelector('#stage').getBoundingClientRect();for(const e of document.querySelectorAll('#ui .zcol *, #zZa *, .zfd .sk *')){if(!e.offsetParent||e.closest('.hxtk')||e.closest('svg')||e.classList.contains('co')||e.closest('.zghost')||e.className==='hal')continue;const q=e.getBoundingClientRect();if(q.width&&(q.left<S.left-1||q.right>S.right+1||q.bottom>S.bottom+1||q.top<S.top-1))r.push((e.className||e.tagName)+':'+(e.textContent||'').slice(0,14));}return r}""")
    def bac():
        ev("ZSFQ=1;ZSFP=0;showModePicker();setTimeout(zSfApri,90);0");w(3000)
    i=ev("ZSFD[0].L.findIndex(x=>x.id==='jvn2007')");bac();sh('a');pg.locator(f'.zfd [data-x="0.{i}"]').tap();w(1500);sh('b');print('scheda',fuori());pg.locator('.zfd .gi').tap();w(2600);sh('c');print('casa',fuori())
    pg.locator('#hTab').tap();w(1200);sh('d');pg.locator('#zBack').tap();w(1300)
    def salta(a,g1,g2,p1=0):
        ev(f"(()=>{{const C=CAR;while(C.round<{a}){{const f=C.fx[C.round];for(const g of f.games){{if(g.r){{g.hg=g.r[0];g.ag=g.r[1];}}else{{const pa=C.round<{p1},m=pa?1:{g1},o=pa?1:{g2};if(g.h===C.club){{g.hg=m;g.ag=o}}else{{g.hg=o;g.ag=m}}}}}}C.round++;}}carSave();carHome();}})();0");w(1800)
    def finta(a,b_,foto=None):
        ev(f"(()=>{{const C=CAR,g=carMyGame();C.cur={{home:g.h===C.club,passes:1,fails:1,chances:4}};newMatch();score={{h:{a},a:{b_}}};gol={a};MATCH.energy=.5;zLgFine();}})();0");w(1300)
        if foto:sh(foto)
        pg.locator('#bk').tap();w(1700)
    fine=lambda:pg.locator('#zZa').count()
    # diretta
    salta(38,3,0);k=0
    while not fine() and k<6:finta(3,0);k+=1
    w(1500);sh('e');print('diretta',ev("CAR.round"),pg.locator('#zZa h2').text_content(),pg.evaluate("localStorage.getItem('sz_sfide')"),fuori())
    pg.locator('#zzB').tap();w(2800);pg.evaluate("document.querySelector('.zfd .ps').scrollTo(0,0)");w(600);sh('f');pg.locator(f'.zfd [data-x="0.{i}"]').tap();w(1500);sh('g');pg.locator('.zfd .sk .x').tap();w(500)
    # play-off
    for esito in ('vinti','persi'):
        ev("document.querySelector('.zfd')&&document.querySelector('.zfd').remove();localStorage.removeItem('sz_sfide');zLgApri('jvn2007',1);0");w(1200);salta(41,2,0,12);print('prima dell ultima',ev("chPosCar()"),ev("carTableRows().find(t=>t.name==='JVN').pt"));finta(2,0)
        print(esito,'playoff',ev("JSON.stringify(CAR.po&&[CAR.po.g,CAR.po.alto,CAR.po.pos,CAR.po.al])"),fuori())
        if esito=='vinti':
            sh('h');pg.locator('#hTab').tap();w(900);sh('i');pg.locator('#zBack').tap();w(1200);pg.locator('#hPlay').tap();w(4800);sh('l');print('in campo',ev("cpLab()+HOME.name+AWAY.name"));pg.locator('#pBack').tap();w(1500)
            k=0
            while not fine() and k<5:finta(2,1,'m' if k==1 else None);k+=1
        else:finta(0,1);finta(0,1)
        w(1500);sh('n'+esito);print(esito,k,pg.locator('#zZa h2').text_content(),pg.evaluate("localStorage.getItem('sz_sfide')"),fuori());pg.locator('#zzB').tap();w(2500)
    # troppo in basso
    ev("document.querySelector('.zfd')&&document.querySelector('.zfd').remove();zLgApri('jvn2007',1);0");w(1200);salta(30,0,2);k=0
    while not fine() and k<13:finta(0,2);k+=1
    print('fuori',ev("CAR.round"),pg.locator('#zZa h2').text_content());pg.locator('#zzR').tap();w(1500);print('riprova',ev("CAR.sfl+CAR.round"),e);b.close()
