# fotogrammi dell'animazione (tempo fermato e spostato a mano) + stato finale; uso: vedi.py W H nome [stato]
import sys,json;sys.path.insert(0,'par')
from tuo import *
from PIL import Image
W,H=int(sys.argv[1]),int(sys.argv[2]);nome=sys.argv[3] if len(sys.argv)>3 else 'v';stato=sys.argv[4] if len(sys.argv)>4 else ''
T=[0,250,500,700,800,860,905,990,1080,1250,1370,1450,1560,1700,1900,2050,2150,2310,2460,3200]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    if stato:ev(stato);ev("showModePicker();0");w(600)
    w(2600);print('pronta',ev("!!ZBA.p"),ev("ZSCENE"))
    ev("ZSFV=0;0")
    pg.locator('#mSfi').tap(no_wait_after=True);w(60)
    ev("window.__A=document.getAnimations();__A.forEach(a=>a.pause());0")
    fs=[]
    for t in T:
        ev(f"__A.forEach(a=>{{try{{a.currentTime={t}}}catch(e){{}}}});0");w(50);f=f'tmp/{nome}_{t}.png';pg.screenshot(path=f);fs.append(f)
    k=min(1,300/W);ims=[Image.open(f).convert('RGB') for f in fs];ims=[i.resize((round(i.width*k/2),round(i.height*k/2))) for i in ims]
    n=10;M=Image.new('RGB',(ims[0].width*n,ims[0].height*((len(ims)+n-1)//n)),'#222')
    for i,im in enumerate(ims):M.paste(im,(im.width*(i%n),im.height*(i//n)))
    M.save(f'tmp/{nome}_film.jpg',quality=82)
    ev("__A.forEach(a=>{try{a.play();a.finish()}catch(e){}});0");w(900);pg.screenshot(path=f'tmp/{nome}_fine.png')
    print(ev("JSON.stringify({ok:!!document.querySelector('.zba.ok'),n:document.querySelectorAll('.zba [data-x]').length})"))
    print('err',e);b.close()
