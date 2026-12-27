# gli stadi delle locandine di oggi: la stessa tribuna e lo stesso paesaggio che si vedono al tiro
from PIL import Image
import numpy as np,re
FR={1:(.846,.665),2:(.905,.635),3:(.962,.66),4:(.812,.66),5:(1,1)}
S=dict(mln2005=(4,'istanbul'),ita2000=(5,''),ita1990=(4,'vesuvio'),int2025=(5,''),lei2016=(4,'leicester'),jvn2007=(4,'torino'),frz2004=(4,'toscana'),crn2017=(4,'calabria'),ctn2009=(4,'etna'),cnf2018=(2,'londra'),rig2026=(5,''),sma2001=(2,'coffs'),udn2013=(4,'dolomiti'),smr2030=(3,'sanmarino'))
out={}
for k,(f,l) in S.items():
    F=Image.open(f'zone/f{f}.png').convert('RGBA');W,A=1620,2800;C=Image.new('RGBA',(W,1900),(0,0,0,0));Y=lambda v:1900-A*(1-v)
    if l:
        P=Image.open(f'zone/t_{l}.png').convert('RGBA');w=int(W*1.04);P=P.resize((w,round(P.height*w/P.width)),Image.LANCZOS);y=round(Y(FR[f][1]));C.paste(P,(-(w-W)//2,y),P)
        b=y+P.height;fb=round(Y(FR[f][0]))
        if b<fb:
            c=tuple(int(v) for v in np.array(P)[-12:,:,:3].reshape(-1,3).mean(0));
            if c[2]>c[1]-12:c=(143,184,102)
            C.paste(Image.new('RGBA',(W,fb-b+3),c+(255,)),(0,b-2))
    C.alpha_composite(F,(0,1900-F.height));a=np.array(C)[...,3]>60
    r=np.where(a.mean(1)>.02)[0][0];C=C.crop((0,max(0,r-6),W,1900));a=np.array(C)[...,3]>60;col=np.array([np.argmax(a[:,x]) for x in range(0,W,6)])
    C=C.resize((1240,round(C.height*1240/W)),Image.LANCZOS);C.save(f'pub/c_{k}.webp',quality=84,method=6);out[k]=[round(1240/C.height*800),round(float(np.percentile(col,30))/a.shape[0],3)]
print(out)
f=open('sor/locandine.js').read();i=f.index(' ZLOS={');j=f.index('},',i);f=f[:i]+' ZLOS={'+','.join(f"{k}:[{v[0]},{v[1]}]" for k,v in out.items())+f[j:]
for k in S:f=re.sub(r"(\b"+k+r":\['s:)[a-z0-9]+:",lambda m:m[1]+k+':',f)
open('sor/locandine.js','w').write(f)
