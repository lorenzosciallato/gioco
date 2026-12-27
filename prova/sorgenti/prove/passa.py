# riprende i passaggi di una sfida, fotogramma per fotogramma
import sys;sys.path.insert(0,'par')
from tuo import *
W,H,i=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;N=[0]
    def film(nome,n,passo=0):
        for k in range(n):
            pg.screenshot(path=f'par/tq/{i}_{nome}{k:02d}.png');passo and w(passo)
    tap=lambda s:pg.locator(s).first.tap(no_wait_after=True)
    ev(f"localStorage.removeItem('sz_l_{i}');0");g=ev(f"ZSFD.findIndex(g=>g.L.some(x=>x.id==='{i}'))");k=ev(f"ZSFD[{g}].L.findIndex(x=>x.id==='{i}')")
    ev(f"ZSFQ=1;ZSFP={g};showModePicker();setTimeout(zSfApri,90);0");w(2800);tap(f'.zfd [data-x="{g}.{k}"]');w(1300)
    tap('.zfd .gi');film('a_apre',9);w(1800);casa=pg.locator('#hPlay').count()>0
    if casa:
        tap('#hTab');film('b_tab',4);w(800);film('b_tabferma',1);tap('#zBack');film('b_torna',4);w(900)
        tap('#hPlay');film('c_gioca',12);w(1500);pg.touchscreen.tap(W/2,H*.47);film('d_inizio',6)
    w(700)
    ev("MATCH.hold=0;MATCH.queued=[];MATCH.pending={type:'A'};MATCH.pendingT=.1;0");film('e_campo',7)
    for _ in range(60):
        if ev("st")=='aim':break
        w(80)
    w(300);ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();strike.vx*=.2;0");film('f_tiro',5);ev("strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");film('f_volo',5)
    ev("if(M&&st!=='comm'){st='fly';M.auto=false;M.kicked=true;goal();}0");film('g_gol',8,120)
    for _ in range(20):
        if ev("st")=='comm':break
        pg.touchscreen.tap(W/2,H*.5);w(250)
    film('g_ritorno',7,60)
    if ev("!!MATCH&&!(ZDR&&ZDR.Y.fin)&&MATCH.min<45"):
        ev("M=null;res=null;aim=null;st='comm';MATCH.queued=[];MATCH.pending=null;MATCH.chainMin=0;MATCH.plan=[70];MATCH.min=44;MATCH.hold=0;0")
        for _ in range(60):
            if ev("MATCH.halftime"):break
            w(80)
        film('h_pausa',8,70);w(900);film('h_pausaferma',1)
    fin=ev("ZDR&&ZDR.Y.fin||90")
    ev(f"M=null;res=null;aim=null;st='comm';score={{h:3,a:2}};MATCH.pending=null;MATCH.queued=[];MATCH.plan=[];MATCH.chainMin=0;MATCH.halftime=false;MATCH.min={fin-1};if(ZDR){{ZDR.gs=[99];ZDR.rip=0;}}MATCH.hold=0;0")
    for _ in range(80):
        if ev("st")=='final':break
        w(80)
    film('i_fine',4,100);w(1500)
    if casa:
        film('i_fineferma',1);pg.touchscreen.tap(W/2,H*.47);film('l_voto',8);w(1000);film('l_votoferma',1);tap('#bk');film('m_casa',7);w(900)
        ev("CAR.cur=null;zLgFinale(true);0");film('n_finale',5,90);w(1500);film('n_finaleferma',1)
    else:film('n_finale',8,120);w(2500);film('n_finaleferma',1)
    print(i,casa,e[:2]);b.close()
