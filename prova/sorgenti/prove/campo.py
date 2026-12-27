# la striscia di campo a destra del menu: stessa scala del fondale (2293 di altezza), si sovrappone agli ultimi OV punti del fondale sfumando
from PIL import Image
import numpy as np,os
from scipy import ndimage as nd
OV=570;DY=34;SC=.6
m=np.asarray(Image.open('tmp/m1.webp').convert('RGB')).astype(float)
c=np.asarray(Image.open('art/campo.png').convert('RGB').resize((1529,2293),Image.LANCZOS)).astype(float)
# abbasso di DY (linea laterale e rete alla stessa altezza), in alto ripeto il cielo
c=np.concatenate([np.repeat(c[:1],DY,0),c[:-DY]],0)
A=np.median(m[:,2330:2450],1);B=np.median(c[:,0:160],1)
# cielo: stessa sfumatura del fondale (solo righe di cielo puro, poi sfuma)
Bs=nd.gaussian_filter1d(np.median(c,1),8,axis=0);As=nd.gaussian_filter1d(A,8,axis=0);off=As-Bs;wy=np.clip((1230-np.arange(2293))/110,0,1)[:,None];off=off*wy
c=c+off[:,None,:]
# prato e colline: piccolo ritocco di colore verso il fondale
g=np.ones(3);ya,yb=1850,2293;g=np.median(m[ya:yb,2000:2450].reshape(-1,3),0)/np.median(c[ya:yb,0:500].reshape(-1,3),0);print('guadagno prato',g)
w=np.clip((np.arange(2293)-1300)/120,0,1)[:,None,None];c=c*(1-w)+c*g*w
# tela: OV punti di sovrapposizione (trasparenti a sinistra) + la striscia
Wd=OV+1529;out=np.zeros((2293,Wd,4));out[:,OV:,:3]=c
# dentro la sovrapposizione: la striscia specchiata/strisciata non serve, sfumo dal fondale: uso la colonna tipica della striscia
edge=np.median(c[:,0:40],1);out[:,:OV,:3]=edge[:,None,:]
yy=np.arange(2293)[:,None];x0=90+160*np.clip((yy-1440)/40,0,1);r=np.clip((np.arange(Wd)[None,:]-x0)/(420-x0),0,1);al=r*r*(3-2*r)
# in alto sfuma nel colore del cielo del gioco
v=np.clip((np.arange(2293)-0)/260,0,1);al*=(v*v*(3-2*v))[:,None]
out[...,3]=al*255
im=Image.fromarray(out.clip(0,255).astype(np.uint8));im=im.resize((round(Wd*SC),round(2293*SC)),Image.LANCZOS)
a=np.asarray(im).copy();a[a[...,3]==0]=0;Image.fromarray(a).save('g102/pub/campo_dx.webp','WEBP',quality=80,method=6,alpha_quality=80);print(im.size,os.path.getsize('g102/pub/campo_dx.webp'))
# prova di giunta con i tre fondali
for k in '123':
    M=Image.new('RGB',(2450-OV+Wd,2293),(155,200,229));M.paste(Image.open(f'tmp/m{k}.webp').convert('RGB'),(0,0));s=Image.fromarray(out.clip(0,255).astype(np.uint8));M.paste(s,(2450-OV,0),s)
    M.crop((1500,700,3900,2293)).resize((1200,796)).save(f'tmp/giunta{k}.jpg',quality=88)
json=__import__('json');json.dump({'ov':OV,'w':Wd,'h':2293,'sc':SC},open('tmp/campo.json','w'))
