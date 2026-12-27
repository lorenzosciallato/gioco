# taglia un foglio di quattro paesaggi: python3 nuovi/taglia.py tav/a.png nome1 nome2 nome3 nome4
import sys,numpy as np,cv2
from PIL import Image
a=np.array(Image.open('nuovi/'+sys.argv[1]).convert('RGB'));h,w=a.shape[:2]
B=(a.min(2)>246).mean(1)>.97;R=[];i=0
while i<h:
    if not B[i]:
        j=i
        while j<h and not B[j]:j+=1
        if j-i>h*.12:R.append((i+3,j-3))
        i=j
    i+=1
print(R)
for n,(y0,y1) in zip(sys.argv[2:],R):
    if n=='-':continue
    s=a[y0:y1,3:w-3];b=cv2.GaussianBlur(s,(0,0),1.4).astype(np.float32);H,W=s.shape[:2]
    rf=np.median(b[:int(H*.12)],axis=(0,1));sky=np.zeros((H,W),bool)
    # il cielo scende colonna per colonna finche' il colore resta quello, con la sua sfumatura
    ref=np.array([np.median(b[y],axis=0) if y<H*.2 else [0,0,0] for y in range(H)]);k=int(H*.2)-1
    for y in range(k,H):
        o=np.abs(b[y]-ref[y-1]).sum(1)<20;ref[y]=np.median(b[y][o],axis=0) if o.sum()>W*.12 else ref[y-1]
    if n in ('torino','istanbul','leicester','londra','risaie','collio','crete'):   # lontananze quasi color cielo: il cielo si prolunga dalla parte alta
        z=int(H*(.30 if n in ('torino','collio','crete') else .5));y_=np.arange(z);m_=np.array([np.median(b[y],axis=0) for y in y_]);ref=np.stack([np.polyval(np.polyfit(y_,m_[:,c_],1),np.arange(H)) for c_ in range(3)],1)
    d=np.abs(b-ref[:,None,:]).sum(2)<(9 if n in ('metropoli','citta_centro','citta_nord','istanbul','londra','torino','laguna','risaie','collio') else 12 if n=='crete' else 15);c=np.ones(W,bool);sk=np.zeros(W,int)
    n2,lb=cv2.connectedComponents(d.astype(np.uint8),connectivity=4);t=set(np.unique(lb[2]))-{0};sky=np.isin(lb,list(t))
    al=cv2.GaussianBlur((~sky).astype(np.float32),(0,0),1.1);al=np.clip((al-.42)/.4,0,1)
    nn,l2,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8));al*=(l2==1+np.argmax(st[1:,4]))|(al<=.3)
    r=np.where((al>.4).sum(1)>2)[0].min();o=np.dstack([s,(al*255).astype(np.uint8)])[max(0,r-4):]
    Image.fromarray(o).save(f'zone/t_{n}.png');im=Image.fromarray(o);im.resize((1240,int(o.shape[0]*1240/W)),Image.LANCZOS).save(f'pub/t_{n}.webp',quality=88,method=6);print(n,o.shape)
