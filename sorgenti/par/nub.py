import sys;sys.path.insert(0,'par')
from tuo import *
W,H=map(int,sys.argv[1:3])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout;w(600);T=f'par/o/N{W}_'
    vai=lambda n:(pg.evaluate("n=>{document.querySelectorAll('.znw button')[n-1].click()}",n),w(900))
    stato=lambda:pg.evaluate("[document.querySelector('.znb').textContent,document.getElementById('sN').disabled,document.getElementById('sN').hidden,document.getElementById('sS')?.hidden,document.querySelector('.znw .on').textContent]")
    ev("localStorage.setItem('sz_sfide','{}');CSL=1;carNew('Ugo','Po');CAR.club='VISSO';carSeason();carSave();zMagV(carTeam('VISSO'),'Visso',()=>{},0);0");w(1800);print('firma',stato());vai(9);print(stato());pg.screenshot(path=T+'1.png');pg.locator('#sN').tap(force=True) if not ev("document.getElementById('sN').disabled") else 0;print('nm',ev("CAR.nm"))
    ev("CAR.nm=9;ZPG=2;carHome();0");w(2500);pg.screenshot(path=T+'2.png');pg.locator('#ctN').tap();w(1800);print('cambio',stato());pg.screenshot(path=T+'3.png')
    vai(10);print(stato());pg.screenshot(path=T+'4.png')
    print('fuori',pg.evaluate("[...document.querySelectorAll('.znw,#sN,#sS,.znb.si')].filter(x=>!x.hidden).map(x=>{const r=x.getBoundingClientRect();return [r.left|0,r.top|0,r.right|0,r.bottom|0]})"))
    pg.locator('#sS').tap();w(4600);pg.screenshot(path=T+'5.png');print('scheda',pg.locator('.zfd .sk').is_visible(),pg.locator('.zfd .sk').text_content()[:60]);print('salvato ancora',ev("CSL&&CAR?CAR.nm:0"))
    ev("localStorage.setItem('sz_sfide','{\"jvn2007\":1}');document.querySelector('.zfd').remove();CAR=null;0");ev("CSL=1;carNew('Ugo','Po');CAR.club='VISSO';CAR.nm=9;carSeason();carSave();ZPG=2;carHome();0");w(2200);pg.locator('#ctN').tap();w(1500);vai(10);print('sbloccato',stato());pg.locator('#sN').tap();w(2500);print('nm',ev("CAR.nm"),pg.locator('#ctN').count());pg.screenshot(path=T+'6.png');print(e);b.close()
