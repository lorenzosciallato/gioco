import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(2000)
    # carriera vecchia, senza numero
    ev("CSL=1;carNew('Lorenzo','Sciallato');CAR.club='PIEVEBOVIGLIANA';carSeason();carSave();0")
    pg.locator('#mCar').tap();w(3200);pg.evaluate("document.querySelector('[data-sl=\"2\"]').click()");w(2000)
    pg.fill('#pF','Giovanbattista');pg.fill('#pL','Degli Esposti D’Àngelo');pg.locator('#pOk').tap();w(1200);pg.locator('.zchip').nth(6).tap();w(2400)
    print('sta tutto',pg.evaluate("[...document.querySelectorAll('.zmv canvas,.znw,#sN')].map(x=>{const r=x.getBoundingClientRect();return [r.left|0,r.top|0,r.right|0,r.bottom|0]})"))
    # trascino col dito
    cd=c.new_cdp_session(pg);y=pg.evaluate("(()=>{const r=document.querySelector('.znw').getBoundingClientRect();return r.top+r.height/2})()")
    cd.send('Input.synthesizeScrollGesture',{'x':W/2,'y':y,'xDistance':-190,'yDistance':0,'speed':900,'gestureSourceType':'touch'});w(900)
    n=pg.evaluate("document.querySelector('.znw .on').textContent");pg.screenshot(path=f'par/o/nu{W}_1.png')
    pg.locator('.znw button').nth(int(n)).tap();w(900);n2=pg.evaluate("document.querySelector('.znw .on').textContent")
    pg.evaluate("document.querySelector('.znw>div').scrollLeft=99999");w(700);n3=pg.evaluate("document.querySelector('.znw .on').textContent");pg.screenshot(path=f'par/o/nu{W}_2.png')
    print('scorro',n,'tocco',n2,'fondo',n3);pg.locator('.znw>div').press('ArrowLeft');w(500)
    pg.locator('#sN').tap();w(900);print('salvato',ev("CAR.nm"),'notizie',pg.locator('#nOk').count(),'resti',pg.locator('.zmv').count());pg.locator('#nOk').tap();w(1500)
    ev("CSL=3;carNew('Ugo','Po');CAR.club='VISSO';CAR.nm=7;carSeason();carSave();showCareerMenu();0");w(4200);pg.screenshot(path=f'par/o/nu{W}_3.png');print(e)
    if W==360:
        ev("""(()=>{const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99999;background:#a3cbe6;display:flex;flex-wrap:wrap;align-content:flex-start';for(const t of CAR_TEAMS){const c=document.createElement('canvas');c.width=c.height=260;c.style.width='88px';const g=c.getContext('2d');zDivisa(g,8,8,244,kitOf(t,null));zNumM(g,8,8,244,kitOf(t,null),23,'Rossi');d.append(c);}document.body.append(d);return 0})()""");w(300);pg.screenshot(path='par/o/nuT.png')
    b.close()
