# la collina col paese dei suoi due sfondi, senza cielo, e il catino di Serie A senza cielo
exec(open('zone/taglia.py').read().split("R=lambda")[0])
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def cielo(i,y0,y1,nome,soglia):
    a=carica(i);h,w=a.shape[:2];Y,Z=int(h*y0),int(h*y1);b=cv2.GaussianBlur(a[Y:Z],(0,0),2.2).astype(np.float32)
    # il cielo e' cio' che, colonna per colonna, cambia piano partendo dall'alto
    ref=np.median(b[:, :],axis=1);sk=np.zeros(w,int)
    for x in range(w):
        c=b[:,x];y=4
        while y<len(c)-8 and np.abs(c[y+6]-c[y-4]).sum()<soglia:y+=1
        sk[x]=y+2
    return a,h,w,Y,Z,sk
a,h,w,Y,Z,sk=cielo(2,.60,.79,'colle',15)
sk=np.array([np.median(sk[max(0,x-3):x+4]) for x in range(w)]).astype(int)
# il faro a sinistra non e' paesaggio
X0,X1=int(w*.035),int(w*.115);sk[X0:X1]=np.interp(np.arange(X0,X1),[X0-4,X1+4],[sk[X0-6],sk[X1+6]]).astype(int)
g=np.zeros((h,w),np.uint8);g[int(h*.58):int(h*.80),int(w*.068):int(w*.083)]=255;g[int(h*.585):int(h*.62),int(w*.035):int(w*.112)]=255
q=cv2.inpaint(cv2.cvtColor(a[Y:Z],cv2.COLOR_RGB2BGR),g[Y:Z],5,cv2.INPAINT_TELEA)[...,::-1]
al=np.zeros(q.shape[:2],np.float32)
for x in range(w):al[sk[x]:,x]=255
al=cv2.GaussianBlur(al,(0,0),1.1);t=sk.min()-4;r=np.dstack([q,al.astype(np.uint8)])[max(0,t):int(h*.785)-Y]
Image.fromarray(r).resize((1440,int(r.shape[0]*1440/w)),Image.LANCZOS).save('zone/t_colle.png');print(r.shape,sk[::200])
a=carica(5);h,w=a.shape[:2];G=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),(0,0),3).astype(np.float32);xs=np.linspace(20,w-20,60).astype(int);ys=[]
for x in xs:
    c=G[int(h*.45):int(h*.62),x];d=c[12:]-c[:-12];ys.append(int(h*.45)+6+np.argmax(-d))
p=np.polyfit(xs,ys,4);print([int(v/h*1000) for v in ys[::6]])
al=np.zeros((h,w),np.uint8);yy=np.polyval(p,np.arange(w))
import statistics
res=np.abs(np.polyval(p,xs)-np.array(ys));ok=res<14;p=np.polyfit(xs[ok],np.array(ys)[ok],4);yy=np.polyval(p,np.arange(w));print(res.max(),ok.sum())
Yt=int(yy.min())-40
for x in range(w):al[int(yy[x])-14:,x]=255
al=cv2.GaussianBlur(al,(0,0),1.2);Image.fromarray(np.dstack([a,al])[max(0,Yt):]).save('zone/f5.png')
