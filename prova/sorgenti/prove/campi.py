import sys,base64,io;sys.path.insert(0,'par')
from tuo import *
from PIL import Image,ImageDraw
T=[('Terza Categoria','PIEVEBOVIGLIANA','sereno',0,4),('Seconda Categoria','CINGOLI','sereno',1,4),('Prima Categoria','TREIA','sereno',0,4),('Promozione','SIROLO','sereno',1,4),('Eccellenza','URBINO','sereno',0,4),
('Serie D','TERAMO','sereno',0,4),('Serie C','PIANSE','nuvoloso',0,0),('Serie B','SUDTIRL','neve',0,0),('Serie B','BARY','estate',0,4),('Serie A','INTR','sereno',0,4)]
if len(sys.argv)>1:T=eval(sys.argv[1])
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844);S=Image.new('RGB',(5*330,2*570));d=ImageDraw.Draw(S)
    for i,(cat,n,w,r,m) in enumerate(T):
        ev(f"CAR=null;ZSD=null;ZRG=null;ZDR=null;ZKS=null;CATEGORIA={cat!r};WEATHER={w!r};{{const t=CT_ALL[{n!r}]||{{shirt:'#c8322b'}};LHOST={{shirt:t.shirt,shorts:t.shorts,name:{n!r}}};}}CAR={{round:{r},fx:[]}};CAR.fx[{r}]={{date:new Date(2026,{m},12).getTime()}};zCampoK();0")
        for _ in range(60):
            pg.wait_for_timeout(100)
            if ev("!!(ZKS&&ZKS.c)"):break
        u=ev("(()=>{PITCHCACHE=null;zCampoD();CAR=null;return strikeBG.toDataURL('image/jpeg',.92)})()");im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));im=im.crop((0,int(im.height*.12),im.width,int(im.height*.86)));S.paste(im.resize((326,int(326*im.height/im.width))).crop((0,0,326,566)),(i%5*330,i//5*570));d.text((i%5*330+3,i//5*570+2),cat+' '+n,fill='red')
    S.save('par/im/o.jpg',quality=90);print(e[:3]);b.close()
