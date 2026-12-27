import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;S=lambda n:pg.screenshot(path=f'par/o/R{n}.png')
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();zPro(zFix(CAR));CAR.stars=40;CAR.energy=90;0")
    print(ev("""(()=>{const C=CAR;C.pal=[[0,'FIASTRA','Terza Categoria']];C.hist=[[0,'FIASTRA','Terza Categoria',22,14,6,3]];
      const G=(k,n)=>{for(let i=0;i<n;i++)zStatAdd(C,Math.random()*3|0,Math.random()*2|0,4,6+Math.random()*3,k);};
      const vinci=id=>{const c=C.cups.find(q=>q.id===id);c.al=1;let g=0;while(c.al&&g++<12){C.xm=null;C.round=c.r[c.k][1];for(const o of C.cups)if(o!==c){o._=o.al;o.al=0;}if(id==='n')c.ok=1;cpNext(C);for(const o of C.cups)if(o!==c)o.al=o._;if(!C.xm)break;const l=C.xm.leg===1;cpXmEnd(l?1:2,l?1:C.xm.l==='Finale'?2:0,C.xm.l==='Finale'?1:0);G(id,1);}return c.win;};
      const o=[vinci('c'),vinci('n')];for(let r=0;r<C.fx.length;r++){C.round=r;for(const g of C.fx[r].games)if(g.h===C.club||g.a===C.club){if(g.h===C.club){g.hg=3;g.ag=r%3;}else{g.hg=r%4===0?3:0;g.ag=2;}}carSimRound(null);G('l',1);}C.xm=null;C.round=5;cpTro(C,C.cat);carSave();return o.join()+' peso '+JSON.stringify(C.pal).length+' '+C.pal.map(p=>p[2]+':'+(p[3]?p[3].cal.length+'/'+(p[3].s?p[3].s.apps:'-'):'-')).join();})()"""))
    ev("CSL=1;CAR=carLoad(1);ZVIS={};ZSTV=4;ZPG=0;carHome()");w(1800);S('0')
    q=lambda i:pg.locator('[data-tro]').nth(i).tap()
    chk=lambda t:print(t,pg.evaluate("[...document.querySelectorAll('.zsheet *')].filter(x=>{const r=x.getBoundingClientRect();return r.width&&(r.left<-1||r.right>innerWidth+1)}).length+' scorre '+(()=>{const z=document.querySelector('.zbd');return z&&z.scrollHeight-z.clientHeight})()"))
    q(0);w(1900);S('1');chk('lega');pg.locator('[data-tt="1"]').tap();w(900);S('2');pg.locator('[data-tt="2"]').tap();w(1300);S('3');chk('num')
    pg.locator('#zBack').tap();w(1200);q(2);w(520);S('4a');w(1700);S('4');chk('coppa');print(pg.evaluate("(()=>{const B=document.querySelector('.ztab'),m=B.querySelectorAll('.tbm');return [B.offsetHeight,B.style.cssText,m[0].offsetHeight,m[1].offsetTop-m[0].offsetTop,m[0].firstChild.offsetHeight]})()"));pg.locator('[data-tt="1"]').tap();w(900);S('5');pg.locator('[data-tt="2"]').tap();w(1300);S('5b');pg.locator('#zBack').tap();w(1200)
    q(1);w(2200);S('6');chk('naz');pg.locator('#zBack').tap();w(1200);q(3);w(1500);S('7');print(e);b.close()
