import sys;sys.path.insert(0,'par')
from audio import *
with sync_playwright() as p:
    for i,prep in (('vrn1985',"neve"),('laz1987','estate')):
        b,pg,e,ev=apri2(p);ev(f"CAR=null;localStorage.removeItem('sz_l_{i}');ZGIO['{i}']();0");pg.wait_for_timeout(2500)
        if i=='vrn1985':ev("carMyGame().w='neve';0")
        else:ev("(()=>{const k=CAR.fx.findIndex(f=>new Date(f.date).getMonth()===5);if(k>=0)CAR.round=k;carMyGame().w='sereno';})();0")
        pg.locator('#hPlay').first.tap(no_wait_after=True);pg.wait_for_timeout(9000);print(i,ev("JSON.stringify(ZTIFO.stato)"),ev(NOMI)[-160:],e);b.close()
    b,pg,e,ev=apri2(p);pg.route('**/suoni*.js',lambda r:r.abort());ev("CAR=null;ZPVC='Serie A';zPvGioca();0");pg.wait_for_timeout(8000);pg.touchscreen.tap(180,298);pg.wait_for_timeout(4000);print('senza file',ev("JSON.stringify([MATCH.started,MATCH.min,st,ZTIFO.stato.lv])"),e);b.close()
