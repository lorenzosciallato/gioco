# dai fogli generati (art/f*.png, gia' trasparenti) ai file del gioco: atlante acceso, atlante spento, atlante grande per le locandine, mappa premi.json, striscia di campo
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np,json,os,sys
from scipy import ndimage as nd
ORD={'f0002':'scl2026 frz2004 crn2017 laz1987 jvn2007 npl1962','f0003':'cls2000 zai1974 vcz1998 lei2016 cnf2018 msr2002','f0004':'ctn2009 ita2000 rig2026 rmn1984 smd1992 int2025',
     'f0005':'sma2001 udn2013 col1999 mln2005 ita1990 vrc1922','f0006':'mln1983 cgl1970 vrn1985 sas1914 ita1934 spz1944','f0008':'smr2030 cds1997 oro argento bronzo medaglia','f0009':'scl2026 laz1987 npl1962 col1999 vrc1922 lei2016','f0010':'vrn1985 sas1914 ita1934 spz1944 smd1992 cds1997'}
SP={}
for f,ids in ORD.items():
    im=Image.open(f'art/{f}.png').convert('RGBA');a=np.asarray(im)[...,3]
    lab,n=nd.label(nd.binary_dilation(a>24,iterations=14))   # pezzi vicini (palloni in volo, scie) restano con il loro oggetto
    for k,i in enumerate(ids.split()):
        cx,cy=(k%3)*1024+512,(k//3)*1024+512
        # tutte le isole che hanno il baricentro nella cella
        m=np.zeros(a.shape,bool)
        for l in range(1,n+1):
            ys,xs=np.nonzero(lab==l)
            if not len(xs):continue
            if (k%3)*1024<=xs.mean()<(k%3+1)*1024 and (k//3)*1024<=ys.mean()<(k//3+1)*1024:m|=lab==l
        ys,xs=np.nonzero(m&(a>24));b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        c=im.crop(b);ca=np.asarray(c).copy();ca[...,3]=np.where(m[b[1]:b[3],b[0]:b[2]],ca[...,3],0);SP[i]=Image.fromarray(ca)
def cella(c,N,mar):
    w,h=c.size;s=min((N-2*mar)/w,(N-2*mar)/h);c=c.resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS);o=Image.new('RGBA',(N,N),(0,0,0,0));x=(N-c.size[0])//2;y=N-mar-c.size[1];o.paste(c,(x,y));return o,[x,y,c.size[0],c.size[1]]
def spento(c):
    a=np.asarray(c).astype(float);rgb=a[...,:3];l=(rgb*[.3,.59,.11]).sum(2,keepdims=True)
    g=l*.8+rgb*.2;g=g*np.array([.46,.40,.47])+np.array([40,26,42])      # velato, polveroso, tono malva del velluto
    o=np.dstack([g.clip(0,255),a[...,3:]*1.0]).astype(np.uint8);return Image.fromarray(o)
IDS=list(SP);N=int(sys.argv[1]) if len(sys.argv)>1 else 256;G=384;C=6
A=Image.new('RGBA',(C*N,C*N),(0,0,0,0));B=A.copy();Gr=Image.new('RGBA',(C*G,C*G),(0,0,0,0));MAP={}
for k,i in enumerate(IDS):
    o,r=cella(SP[i],N,8);A.paste(o,((k%C)*N,(k//C)*N));B.paste(spento(o),((k%C)*N,(k//C)*N))
    og,rg=cella(SP[i],G,10);Gr.paste(og,((k%C)*G,(k//C)*G))
    MAP[i]={'i':k,'x':(k%C)*N,'y':(k//C)*N,'box':r,'gx':(k%C)*G,'gy':(k//C)*G,'gbox':rg}
P='g102/pub/'
def salva(im,n,q):
    a=np.asarray(im).copy();a[a[...,3]==0]=0;Image.fromarray(a).save(P+n,'WEBP',quality=q,method=6,alpha_quality=90);return os.path.getsize(P+n)
Bs=B.resize((C*192,C*192),Image.LANCZOS)
print('acceso',salva(A,'premi.webp',76),'spento',salva(Bs,'premi_s.webp',62),'grande',salva(Gr,'premi_g.webp',70))
json.dump({'_':{'cella':N,'colonne':C,'file':'premi.webp','spento':{'file':'premi_s.webp','cella':192},'grande':{'file':'premi_g.webp','cella':G},'nota':'x,y = angolo della cella nell\'atlante; box = [x,y,w,h] del disegno dentro la cella (appoggiato in basso al centro). Stesso ordine e stessa griglia in premi.webp e premi_g.webp (grande, celle da %d).'%G},'premi':MAP},open('premi.json','w'),indent=0)
json.dump(MAP,open('tmp/premi_map.json','w'))
# foglio di controllo
S=Image.new('RGB',(C*N,2*C*N),(52,14,30));S.paste(A,(0,0),A);S.paste(B,(0,C*N),B);S.save('tmp/atlante.jpg',quality=85)
