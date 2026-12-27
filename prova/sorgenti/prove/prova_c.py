import sys,base64,io;sys.path.insert(0,'par')
from tuo import *
from PIL import Image,ImageDraw,ImageFont
# argomenti: file d'uscita, poi categoria:paesaggio:tempo:etichetta
F=ImageFont.truetype('fonts/anton.ttf',22);R=[x.split(':') for x in sys.argv[2:]]
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);S=Image.new('RGB',(1650,537*((len(R)+4)//5)),(20,69,45));d=ImageDraw.Draw(S)
    for i,(cat,k,w,n) in enumerate(R):
        ev(f"ZPAE['P{i}']={k!r};CAR={{round:{i},fx:[]}};ZKS=null;CATEGORIA={cat!r};WEATHER={w!r};LHOST={{shirt:'#c8322b',shorts:'#fff',name:'P{i}'}};zCampoK();0")
        for _ in range(60):
            pg.wait_for_timeout(100)
            if ev("!!(ZKS&&ZKS.c)"):break
        u=ev("(()=>{PITCHCACHE=null;zCampoD();CAR=null;return strikeBG.toDataURL('image/jpeg',.92)})()");im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));im=im.crop((0,int(im.height*.12),im.width,int(im.height*.86)));S.paste(im.resize((326,int(326*im.height/im.width))).crop((0,20,326,520)),(i%5*330+2,i//5*537+36));d.text((i%5*330+8,i//5*537+3),n,font=F,fill=(247,243,227))
    S.save(sys.argv[1],quality=91);print(e[:3]);b.close()
