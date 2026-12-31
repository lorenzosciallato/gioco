import numpy as np,re
from PIL import Image,ImageDraw
from scipy import ndimage as nd
src=open('../nonna/ritaglia.py').read();ns={}
exec('import numpy as np\nfrom PIL import Image,ImageDraw\nfrom scipy import ndimage as nd\n'+src[src.index('def chiave'):src.index('SK,SKs')],ns);salva=ns['salva']
def chiave(A,E_=4):
    # quanto verde c'e' in ogni punto del bordo si misura rispetto al colore vero che sta dentro la figura
    C=A.astype(float);d=C[...,1]-np.maximum(C[...,0],C[...,2]);den=nd.binary_erosion(d<20,iterations=E_)
    dd,(iy,ix)=nd.distance_transform_edt(~den,return_indices=True);F=C[iy,ix];dF=d[iy,ix]
    a=1-(d-dF)/np.maximum(255-dF,60);dist=nd.distance_transform_edt(d<20);a=np.where((dist>E_+2)&(d<20),1,a);a=np.clip((a-.26)/.48,0,1);a=np.where(dd>E_+7,np.where(d>120,0,a),a)
    C=np.where((~den&((dist<=E_+2)|(d>=20)))[...,None],F,C);return np.dstack([C,a*255])
G,SK,CR=(0,255,0),(247,169,126),(249,229,197)
P=80
A=Image.new('RGB',(2529+2*P,1412),G);A.paste(Image.open('sagra.png'),(P,0))
def cu(p,n=24): # curva morbida per i punti (Catmull-Rom)
    p=np.array(p,float);q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*t**3))
    return [tuple(x) for x in o]+[tuple(p[-1])]
def dip(im,pts,c):
    s=4;x0,y0=int(min(p[0] for p in pts))-2,int(min(p[1] for p in pts))-2;x1,y1=int(max(p[0] for p in pts))+3,int(max(p[1] for p in pts))+3
    m=Image.new('L',((x1-x0)*s,(y1-y0)*s));ImageDraw.Draw(m).polygon([((x-x0)*s,(y-y0)*s) for x,y in pts],fill=255);m=m.resize((x1-x0,y1-y0),Image.BOX);im.paste(Image.new('RGB',m.size,c),(x0,y0),m)
def specchia(im,ax,da,verso): # verso=1: copia la sinistra a destra oltre 'da'; -1 il contrario
    B=np.asarray(im).copy();h,w=B.shape[:2];S=B.copy()
    for x in (range(da,w) if verso>0 else range(0,da)):
        k=int(round(2*ax-x))
        B[:,x]=S[:,k] if 0<=k<w else G
    return Image.fromarray(B)
pz={}
# 1: contento, pollici
i=A.crop((0,0,P+640+40,1412));I=Image.new('RGB',(P*2+748,1412),G);I.paste(i.crop((0,0,P+600,1412)),(0,0))
dip(I,cu([(P+3,422),(P-7,470),(P-13,550),(P-12,625),(P+3,676)]),SK);I=specchia(I,P+373.6,P+597,1);pz['sg1']=(I,P+373.6)
# 2: mangia. bordo sinistro: manica e gomito
man=cu([(787,508),(742,553),(717,583),(697,622)]);go=cu([(696,626),(681,655),(672,690),(666,735)])
bs=[(787,300)]+man+go+[(600,735),(600,300)]
i=A.crop((P+600,0,P+1400,1412));dx=-600;I=Image.new('RGB',(800,1412),G);I.paste(i,(0,0));D2=ImageDraw.Draw(I)
dip(I,[(x+dx,y) for x,y in bs],G);D2.rectangle([0,0,40,1412],fill=G);D2.rectangle([0,0,130,495],fill=G);I=specchia(I,390,600,1);pz['sg2']=(I,390)
# 3: pancia grossa: braccia identiche alla 2
i=A.crop((P+1210,0,P+2010,1412));J=Image.new('RGB',(800,1412),G);J.paste(i,(0,0));b=np.asarray(I);j=np.asarray(J).copy();j[500:760,0:190]=b[500:760,0:190];j[:500,:150]=G
K=Image.fromarray(j);dg=ImageDraw.Draw(K)
# sotto al gomito la camicia larga e' la sua: prendo l'originale dalla parte destra, specchiata
j=np.asarray(K).copy();o=np.asarray(J)
for x in range(0,190):j[760:,x]=o[760:,780-x]
K=specchia(Image.fromarray(j),390,600,1);pz['sg3']=(K,390)
# 4: saluta triste, mano sulla pancia
I=A.crop((P+1780,0,2529+2*P,1412));dx=-1780
dip(I,[(x+dx,y) for x,y in [(1780,500),(1880,545),(1925,600),(1930,704),(1960,900),(1780,1412)]],G)if 0 else None
ed=cu([(1868,528),(1860,575),(1858,625),(1874,676),(1936,702)])
n=np.asarray(I).copy();dd=Image.fromarray(n)
dip(dd,[(x+dx,y) for x,y in [(1780,300),(1835,300),(1835,528)]+ed+[(1936,1412),(1780,1412)]],G)
# dove c'era la manica dell'altro: pelle
dip(dd,[(x+dx,y) for x,y in ed+[(1950,690),(1945,560),(1890,520)]],SK)
z=2527+dx;ImageDraw.Draw(dd).rectangle([z-1,0,z+8,1412],fill=G);dip(dd,[(z-3,598),(z+3,609),(z+9,626),(z-3,641)],CR);dip(dd,[(z-3,641)]+[(z+9,627)]+cu([(z+9,627),(z+27,672),(z+33,730),(z+24,790),(z-3,836)]),SK)
pz['sg4']=(dd,2240+dx)
V=Image.new('RGB',(3300,1412),(90,60,120))
R=1100;x=0
for k,(im,ax) in pz.items():
    im.save('t_%s.png'%k);C=chiave(np.asarray(im));
    # tutti sullo stesso riquadro: asse al centro, mezza larghezza 400, dalla testa ai piedi
    F=np.zeros((1240,840,4));F[...,:3]=128
    W0=int(round(ax))-420;ys=slice(120-0,1212)
    s0,s1=max(0,W0),min(C.shape[1],W0+840);F[:,s0-W0:s1-W0]=C[76:1316,s0:s1]
    salva(F,k,1100);q=Image.open(k+'.png');V.paste(q,(x,150),q);x+=800
V.crop((0,130,3200,1270)).save('v.png')
