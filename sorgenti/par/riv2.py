import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(300);T=f'par/o/R{W}_'
    ev("ZSFQ=1;ZSFP=2;showModePicker();setTimeout(zSfApri,90);0");w(3000);pg.screenshot(path=T+'a.png');i=ev("ZSFD[2].L.findIndex(x=>x.id==='int2025')");pg.locator(f'.zfd [data-x="2.{i}"]').tap();w(1500);pg.screenshot(path=T+'b.png');pg.locator('.zfd .gi').tap();w(1200);pg.screenshot(path=T+'c.png');w(4500);pg.screenshot(path=T+'d.png')
    print('piano',ev("JSON.stringify(MATCH.plan)"),ev("st"),ev("MATCH.min"))
    ev("MATCH.min=MATCH.plan[0]-1;0")
    for _ in range(120):
        if ev("st")=='aim':break
        w(100)
    w(300);pg.screenshot(path=T+'e.png');print('azione',ev("st"),ev("M&&M.type"))
    def fine(h,a):
        ev(f"M=null;res=null;aim=null;st='comm';score={{h:{h},a:{a}}};MATCH.pending=null;MATCH.chainMin=0;MATCH.queued=[];MATCH.halftime=false;MATCH.plan=[];MATCH.min=89;MATCH.hold=0;0")
        pg.wait_for_selector('#zZa',timeout=20000);w(1500);print(h,a,pg.locator('#zZa h2').text_content(),ev("score.h+'-'+score.a"))
    fine(5,1);pg.locator('#zzR').tap();w(1500);print('riparte',ev("MATCH.min+' '+score.h+' '+st"));fine(6,0);pg.screenshot(path=T+'f.png');pg.locator('#zzB').tap();w(2800);pg.screenshot(path=T+'g.png');print(pg.evaluate("localStorage.getItem('sz_sfide')"),e);b.close()
