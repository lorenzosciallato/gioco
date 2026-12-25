import cv2,numpy as np,json,base64
O=580;L={n:cv2.imread(f'sch/lw{n}.png') for n in(1,2,3)};C2=cv2.imread('gal/senza.png');pl=cv2.imread('muc/pl.png')
def b(im,q=92):return 'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',im,[1,q] if 0 else [cv2.IMWRITE_WEBP_QUALITY,q])[1]).decode()
def sfuma(base,new,box,f=5):   # il pezzo pulito si fonde coi bordi della scena vera
    x0,y0,x1,y1=box;h,w=y1-y0,x1-x0;m=np.zeros((h,w),np.float32);m[f:-f,f:-f]=1;m=cv2.GaussianBlur(m,(0,0),f/2)[...,None];return (base[y0:y1,x0:x1]*(1-m)+new*m).astype(np.uint8)
def ombra(p,cx,cy,rx,ry):
    q=np.zeros((p.shape[0]*4,p.shape[1]*4),np.uint8);cv2.ellipse(q,(int(cx*4),int(cy*4)),(int(rx*4),int(ry*4)),0,0,360,255,-1);q=cv2.resize(q,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255*.22;return (p*(1-q)+np.array([31,54,22])*q).astype(np.uint8)
S=json.load(open('gal/misure.json'));A={}
for i in range(4):
    x,y,w,h=S[f'h{i}'];x+=O;bx=[int(x-26),int(y-6),int(x+w+26),int(y+h+16)]
    if i==3:bx[3]=1966
    if i==3:p=sfuma(L[2],C2[bx[1]:bx[3],bx[0]:bx[2]],bx)
    else:   # solo erba: tinta presa dai due bordi, riga per riga
        z=L[2][bx[1]:bx[3],bx[0]:bx[2]].astype(np.float32);f=lambda q:np.stack([cv2.GaussianBlur(np.median(q[...,k],1)[:,None].astype(np.float32),(0,0),12)[:,0] for k in range(3)],1)
        t=np.linspace(0,1,z.shape[1])[None,:,None];n=f(z[:,:9])[:,None]*(1-t)+f(z[:,-9:])[:,None]*t+np.random.default_rng(1).normal(0,1.1,z.shape[:2]+(1,));p=sfuma(L[2],n,bx)
    if i==3:
        p=ombra(p,O+645.5-bx[0],1957-bx[1],32,5);r=cv2.imread('gal/q_palla.png',-1);r=cv2.resize(r,(57,57),interpolation=cv2.INTER_AREA);X,Y=int(O+645.5-28.5-bx[0]),int(1929.5-28.5-bx[1]);a=r[...,3:]/255.;R=p[Y:Y+57,X:X+57];R[:]=R*(1-a)+r[...,:3]*a
    else:p=ombra(p,x+w/2-bx[0],y+h-bx[1],w*.32,5)
    A[f'g{i}']=dict(b=bx,p=b(p),i=b(cv2.imread(f'gal/q_h{i}.png',-1)),r=[x,y,w,h])
# la mucca: spunta da dietro la rete
P=json.load(open('muc/paes.json'))['mm'] if 0 else None
d=json.load(open('muc/paes.json'));mx,my=d['mm'];mm=cv2.imread('muc/p/mm.png',-1);h,w=mm.shape[:2]
bx=[O+int(mx)-30,int(my)-12,O+int(mx)+w+34,int(my)+h+18];pp=np.hstack([L[3][:, :O],pl,L[3][:,O+1290:]]);p=sfuma(L[3],pp[bx[1]:bx[3],bx[0]:bx[2]],bx,4);A['m0']=dict(b=bx,p=b(p),i=b(cv2.resize(mm,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)),r=[O+mx,my,w,h],t=1722);print('mucca',bx,mx,my,w,h)
# il cane: ritagliato per differenza dalla scena vuota
bx=[1080,1838,1340,2030];pa=L[1][bx[1]:bx[3],bx[0]:bx[2]].astype(np.float32);best=None
for dx in range(-4,5):
    for dy in range(-5,6):
        c=C2[bx[1]+dy:bx[3]+dy,bx[0]+dx:bx[2]+dx].astype(np.float32);e=np.abs(np.r_[pa[:28].reshape(-1),pa[:,:10].reshape(-1),pa[:,-10:].reshape(-1)]-np.r_[c[:28].reshape(-1),c[:,:10].reshape(-1),c[:,-10:].reshape(-1)]).mean()
        if best is None or e<best[0]:best=(e,dx,dy,c)
e,dx,dy,c=best;print('cane',e,dx,dy);D=np.abs(cv2.GaussianBlur(pa,(0,0),.6)-cv2.GaussianBlur(c,(0,0),.6)).max(2);m=(D>26).astype(np.uint8);v=(pa[...,1]>pa[...,2]+4)&(pa[...,1]>pa[...,0]);m[v]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));n,l,s,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
for i in range(1,n):
    if s[i,4]>400:k[l==i]=1
ct,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(k,ct,-1,1,-1);k=cv2.erode(k,np.ones((3,3)));cv2.circle(k,(195,72),30,0,-1);k[60:66,186:193]=0
q=np.zeros((k.shape[0]*2,k.shape[1]*2),np.uint8);cv2.circle(q,(391,145),55,255,-1)
al=cv2.GaussianBlur(np.maximum(cv2.resize(k*255,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),q),(0,0),1.4).astype(np.float32);al=np.clip((al-100)*3,0,255);ys,xs=np.where(al>30);X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
im=np.dstack([cv2.resize(pa.astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),al]).astype(np.uint8)[Y0:Y1,X0:X1];r=[bx[0]+X0/2,bx[1]+Y0/2,(X1-X0)/2,(Y1-Y0)/2]
p=sfuma(L[1],c,bx);p=ombra(p,115,163,106,6);A['d0']=dict(b=bx,p=b(p),i=b(im),r=[float(z) for z in r]);print(r)
A.pop('d0');json.dump(A,open('g102/animali.json','w'));print(sum(len(z['p'])+len(z['i']) for z in A.values()))
cv2.imwrite('g102/v.jpg',np.vstack([cv2.resize(np.hstack([pa.astype(np.uint8),p]),None,fx=2,fy=2),cv2.resize(cv2.cvtColor((lambda i:(np.full(i.shape[:2]+(3,),(220,90,220),float)*(1-i[...,3:]/255.)+i[...,:3]*(i[...,3:]/255.)).astype(np.uint8))(im),cv2.COLOR_BGR2BGRA)[...,:3],(1040,int(1040*im.shape[0]/im.shape[1])))]))
