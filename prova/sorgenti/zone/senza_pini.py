# lo stadio di Serie B e C senza pini ne' cielo rimasto: solo tribuna e fari
from PIL import Image,ImageDraw
import numpy as np
a=Image.open('zone/f4.png').convert('RGBA') if not __import__('os').path.exists('zone/f4_pini.png') else Image.open('zone/f4_pini.png');a.save('zone/f4_pini.png')
w,h=a.size;k=3;m=Image.new('L',(w*k,h*k),0);d=ImageDraw.Draw(m);P=lambda L:[(x*k,y*k) for x,y in L]
d.polygon(P([(41,449),(1582,449),(1582,468),(1552,478),(1450,584),(1450,588),(1620,588),(1620,h),(0,h),(0,588),(176,588),(176,584),(70,478),(41,468)]),fill=255)
m=m.resize((w,h),Image.LANCZOS);r=np.array(a);r[...,3]=np.array(m)
# i fari: la testa resta la sua, il traliccio si ridisegna pulito
T=Image.new('RGBA',(w*k,h*k),(0,0,0,0));d=ImageDraw.Draw(T);c=(122,146,146,255)
for x0,x1,xt0,xt1 in ((101,130,108,125),(1497,1526,1502,1519)):
    L=lambda x,y,X,Y,s:d.line((x*k,y*k,X*k,Y*k),fill=c,width=int(s*k))
    L(xt0,203,x0,588,4);L(xt1,203,x1,588,4);n=13
    for i in range(n):
        f=lambda t,A,B:A+(B-A)*t
        t,u=i/n,(i+1)/n;y,Y=203+385*t,203+385*u;l,r_,l2,r2=f(t,xt0,x0),f(t,xt1,x1),f(u,xt0,x0),f(u,xt1,x1);L(l,y,r2,Y,2);L(r_,y,l2,Y,2);L(l2,Y,r2,Y,2)
T=T.resize((w,h),Image.LANCZOS);base=Image.alpha_composite(T,Image.fromarray(r))
o=np.array(a)
for x0,x1 in ((84,156),(1472,1546)):
    q=o[116:205,x0:x1].copy();b=np.array(base);b[116:205,x0:x1]=np.where(q[...,3:]>120,q,b[116:205,x0:x1]);base=Image.fromarray(b)
base.save('zone/f4.png');base.save('pub/f4.webp',quality=88,method=6)
S=Image.new('RGB',(1620,700),(140,196,228));S.paste(base,(0,0),base);S.resize((1080,467)).save('cat/o.png')
