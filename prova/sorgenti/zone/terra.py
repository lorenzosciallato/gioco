# il paesaggio di ogni zona rifatto a campiture piatte, nella tavolozza dei cinque sfondi
from PIL import Image
import numpy as np,cv2,re,sys
t=open('base.html').read();DY={m[1]:(int(m[2]),int(m[3])) for m in re.finditer(r'(\w+):\{y:(\d+),c:(\d+),s:"#',t)}
REF=[]
for i,(x0,y0,x1,y1) in ((1,(0,.70,1,.84)),(2,(0,.645,1,.80)),(3,(0,.62,1,.84)),(4,(0,.68,1,.76))):
    a=cv2.imread(f'pub/sfondo{i}.jpg');h,w=a.shape[:2];REF.append(cv2.resize(a[int(h*y0):int(h*y1)],(200,120)).reshape(-1,3))
REF=cv2.cvtColor(np.concatenate(REF)[None],cv2.COLOR_BGR2LAB)[0].astype(np.float32)
_,_,P=cv2.kmeans(REF,40,None,(3,40,.2),2,cv2.KMEANS_PP_CENTERS)
def fai(n,K=22,forza=.62):
    a=cv2.imread(f'zone/{n}_i.png');m=cv2.imread(f'zone/{n}_m.png');h,w=a.shape[:2];m=cv2.resize(m,(w,h))
    cielo=(m[...,2]>110)|(m[...,1]>110);y,c=DY[n];F=int(h*(y/c)-h*.092)   # fino alla rete
    # via il lampione: e' l'unica cosa sottile che sale nel cielo a destra
    sk=np.array([np.argmax(~cielo[int(h*.3):,x])+int(h*.3) for x in range(w)]);x0=int(w*.78)
    G=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);bs=None
    for x in range(int(w*.85),int(w*.955)):
        q=G[F-130:F-8];d=(np.minimum(q[:,x-13],q[:,x+13])-q[:,x-1:x+2].mean(1)).mean()
        if bs is None or d>bs[0]:bs=(d,x)
    cx=bs[1];top=F-20
    while top>int(h*.25) and min(G[top,cx-13],G[top,cx+13])-G[top,cx-2:cx+3].min()>7:top-=1
    top=min(top,F-120)
    hd=top-34 if top>int(h*.25)+40 else top
    g=np.zeros((h,w),np.uint8);g[hd:F+6,cx-7:cx+8]=255;g[hd-8:top+16,cx-32:cx+33]=255
    a=cv2.inpaint(a,g,4,cv2.INPAINT_TELEA)
    l=np.interp(np.arange(cx-34,cx+35),[cx-36,cx-34,cx+34,cx+36],[np.median(sk[cx-62:cx-36])]*2+[np.median(sk[min(w-14,cx+37):min(w,cx+60)])]*2)
    for x,q in zip(range(cx-34,cx+35),l):
        if x<w:cielo[:int(q),x]=True;cielo[int(q):,x]=False
    for y_ in range(int(h*.3),F):
        o_=cielo[y_].copy();o_[cx-70:cx+70]=False
        if o_.sum()<40:continue
        rf=np.median(a[y_][o_],axis=0);z_=slice(cx-60,min(w,cx+61));cielo[y_,z_]|=np.abs(a[y_,z_].astype(int)-rf).sum(-1)<26
    s2=np.array([np.argmax(~cielo[int(h*.3):,x])+int(h*.3) for x in range(w)]);sk=np.minimum(s2,F)
    x=cv2.resize(a,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);x=cv2.bilateralFilter(x,7,26,7);x=cv2.pyrMeanShiftFiltering(x,6,15);x=cv2.medianBlur(x,3)
    L=cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32);C=cv2.resize(cielo.astype(np.float32),(x.shape[1],x.shape[0]))
    v=L[C<.3];_,lb,Q=cv2.kmeans(v[::7],K,None,(3,30,.3),2,cv2.KMEANS_PP_CENTERS)
    N=Q.copy()
    for i,q in enumerate(Q):
        d=np.sqrt(((P-q)*np.array([.45,1.15,1.15]))**2).sum(1);j=np.argsort(d)[:3];z=P[j].mean(0);chr=min(1,30/(d[j[0]]+6));N[i,1:]=q[1:]*(1-forza*chr)+z[1:]*forza*chr;N[i,0]=q[0]*(1-.35*chr)+z[0]*.35*chr
    O=np.empty_like(L)
    for s in range(0,L.shape[0],40):
        l=L[s:s+40];D=((l[...,None,:]-Q)**2).sum(-1);W=np.exp(-(D-D.min(-1,keepdims=True))/60);W/=W.sum(-1,keepdims=True);b_=W@Q;O[s:s+40]=(W@N)+(l-b_)*.2
    o=cv2.cvtColor(O.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    H=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32);hh,ss,vv=H[...,0],H[...,1],H[...,2]
    p=np.clip((ss-52)/26,0,1)*np.clip((hh-60)/8,0,1)*np.clip(((84 if n in('lago','liguria','adriatico','conero','calabria') else 97)-hh)/6,0,1)*np.clip((205-vv)/25,0,1)*(n!='metropoli');ss=ss*(1-.26*p);H[...,0]=hh+(53-hh)*p*.86   # il petrolio diventa il verde del prato
    v_=np.clip((ss-22)/30,0,1)*np.clip((hh-34)/8,0,1)*np.clip((85-H[...,0])/7,0,1);H[...,1]=np.clip(ss*(1.1+.1*v_),0,190);H[...,2]=np.clip(vv*(1.03+.09*v_),0,250)
    o=cv2.cvtColor(H.astype(np.uint8),cv2.COLOR_HSV2BGR);al=cv2.GaussianBlur((1-C),(0,0),1.0);al=np.clip((al-.35)/.4,0,1)
    nn,lb2,stt,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8));al=al*(cv2.dilate((lb2==1+np.argmax(stt[1:,4])).astype(np.uint8),np.ones((5,5))));rr=np.where(al.max(1)>.4)[0]
    top=int(rr.min()-3);b=int(F*1.6);r=np.dstack([o[...,::-1],(al*255).astype(np.uint8)])[max(0,top):b]
    Image.fromarray(r).save(f'zone/t_{n}.png');return r.shape
if __name__=='__main__':
    for n in sys.argv[1:]:print(n,fai(n))