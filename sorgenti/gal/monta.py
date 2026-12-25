import cv2,base64,json,os,numpy as np
A={}
def b64(im,q=90):
    _,e=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]);return 'data:image/webp;base64,'+base64.b64encode(e).decode()
def rid(im,h):
    k=h/im.shape[0]
    if k>=1:return im
    if im.shape[2]==3:return cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    p=im.astype(np.float32);a=p[...,3:]/255;p=np.dstack([p[...,:3]*a,p[...,3]]);p=cv2.resize(p,(round(im.shape[1]*k),round(h)),interpolation=cv2.INTER_AREA);a=np.maximum(p[...,3:]/255,1e-3);return np.dstack([np.clip(p[...,:3]/a,0,255),p[...,3]]).astype(np.uint8)
M=json.load(open('misure.json'))
f=cv2.imread('senza.png');A['fondo']=b64(f,90);c=f[1:4].reshape(-1,3).mean(0);cielo='#%02x%02x%02x'%tuple(int(round(v)) for v in c[::-1])
A['destra']=b64(cv2.imread('destra.png'),90)
for n in ('h0','h1','h2','h3'):A[n]=b64(cv2.imread(f'q_{n}.png',-1),92)
A['lettore']=b64(cv2.imread('q_lettore.png'),94)
for n,h in dict(corpo=360,strilla=380,ala=120,tacchino=200,alat=300,fieno=300,palla=163,guida=420,colpo=420,giornale=417,volto=1500).items():A[n]=b64(rid(cv2.imread(f'q_{n}.png',-1),h),90)
for n in ('testa','torso','braccio','gamba'):A[n]=b64(cv2.imread(f'q_{n}.png',-1),88) # misure piene: servono al rig
t=open('../sch/a3/index.html').read();i=t.index('RAW={"d1"');RAW=json.JSONDecoder().raw_decode(t[i+4:])[0];snd={k:RAW[k] for k in('g1','g2')}
font='data:font/woff2;base64,'+base64.b64encode(open('../f/package/files/press-start-2p-latin-400-normal.woff2','rb').read()).decode()
h=open('gioco.html').read()
for a,b in (('/*FONT*/',font),('/*ARTE*/',json.dumps(A)),('/*MIS*/',json.dumps(M)),('/*SUONI*/',json.dumps(snd)),('/*CIELO*/',cielo)):assert h.count(a)==1,a;h=h.replace(a,b)
os.makedirs('pub',exist_ok=True);open('minigioco_galline.html','w').write(h);open('pub/index.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}</style></head><body>'+h+'</body></html>');print(len(h),cielo,{k:len(v) for k,v in A.items()})
