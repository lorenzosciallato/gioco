import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    for i,(W,H) in enumerate(((320,560),(360,635),(412,800))):
        b,c,pg,e,ev=apri(p,W,H);ev("CSL=1;carNew('WWWWWWWWWWWWWWWWWW','Quattrocchi-Della Rove');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=40;CAR.energy=40;ZSNI=4;ZVIS={};carHome()");pg.wait_for_timeout(1500);pg.screenshot(path=f'par/o/Vh{i}.png');ev("carNrg()");pg.wait_for_timeout(2000);pg.screenshot(path=f'par/o/V{i}.png')
        print(W,pg.evaluate("[...document.querySelectorAll('.zpz .ef,.zpz h2,.zpz .bk,.zpz .co')].map(x=>x.getBoundingClientRect()).filter(r=>r.width&&(r.left<2||r.right>innerWidth-2||r.bottom>innerHeight)).length"),e);b.close()
