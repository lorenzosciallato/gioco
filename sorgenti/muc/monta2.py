import cv2,base64,json,re,numpy as np,os
F=.36808
# altezza a schermo di ogni disegno (unita' di gioco)
ALT=dict(borracce=34,coni=30,panca=44,sedia=46,segna=52,carriola=48,guarda=52,sagome=62,balla=50,cassette=46,ape=60,porchetta=48,gal1=42,gal2=35,aquilone=58,pic1=30,pic2=24.5,panni=52,
 edicola=150,vigna=88)
# via le righe bianche dalle scarpe del guardalinee
g=cv2.imread('p/guarda.png',-1);h,w=g.shape[:2];r=g[int(h*.72):,:int(w*.65)];lum=r[...,:3].astype(int).sum(2);sat=r[...,:3].max(2).astype(int)-r[...,:3].min(2);m=((lum>330)&(sat<45)&(r[...,3]>100)).astype(np.uint8);m=cv2.dilate(m,np.ones((5,5)));r[...,:3][m>0]=(38,34,32)
cv2.imwrite('p/guarda2.png',g)
A={}
def b64(im,q=90):
    _,e=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]);return 'data:image/webp;base64,'+base64.b64encode(e).decode()
def rid(im,h):
    k=h/im.shape[0]
    if k>=1:return im
    p=im.astype(np.float32);a=p[...,3:]/255;p=np.dstack([p[...,:3]*a,p[...,3]]);p=cv2.resize(p,(round(im.shape[1]*k),round(h)),interpolation=cv2.INTER_AREA);a=np.maximum(p[...,3:]/255,1e-3);return np.dstack([np.clip(p[...,:3]/a,0,255),p[...,3]]).astype(np.uint8)
S={}
for n,h in ALT.items():
    im=cv2.imread(f'p/{"guarda2" if n=="guarda" else n}.png',-1);S[n]=dict(h=h,w=round(h*im.shape[1]/im.shape[0],1));A[n]=b64(rid(im,h*(2.4 if h>150 else 3.2)))
M=json.load(open('mucca.json'))
for n in M:A['mu_'+n]=b64(cv2.imread(f'p/mu_{n}.png',-1),94)
P=json.load(open('paes.json'))
mm=cv2.imread('p/mm.png',-1);A['mm']=b64(cv2.resize(mm,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),94);P['mmw'],P['mmh']=mm.shape[1],mm.shape[0]
for n in('monti','colli','bosco','davanti','campo','strada','selciato'):A[n]='data:image/webp;base64,'+base64.b64encode(open(f'p/{n}.webp','rb').read()).decode()
b=cv2.resize(cv2.imread('s3.png')[1890:1976,598:694],None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4);yy,xx=np.mgrid[:b.shape[0],:b.shape[1]];cx,cy,R=194,155,106;al=np.clip(R-np.hypot(xx-cx,yy-cy)+.5,0,1)*255
NU=json.load(open('nuovi.json'))
for n in ('edicola','vigna'):NU['O'][n]=S[n]
for f in os.listdir('q'):A[f[:-5]]='data:image/webp;base64,'+base64.b64encode(open('q/'+f,'rb').read()).decode()
for n in ('strada','selciato'):A.pop(n,None)
for n in('aquilone','guarda','porchetta','panni'):A.pop(n);S.pop(n)
A['palla']=b64(cv2.resize(np.dstack([b,al]).astype(np.uint8)[cy-108:cy+108,cx-108:cx+108],(120,120),interpolation=cv2.INTER_AREA),94)
A['nuvola']=open('../sch/nuvola.txt').read().strip()
t=open('../sch/a3/index.html').read();i=t.index('RAW={"d1"');RAW=json.JSONDecoder().raw_decode(t[i+4:])[0]
snd={k:RAW[k] for k in('m1','m2','m3','m4','g1','g2','z')};snd.update(json.load(open('zocc.json')));snd['campane']='data:audio/mpeg;base64,'+base64.b64encode(open('../camp/campane.mp3','rb').read()).decode();print({k:(len(v),v[:30]) for k,v in snd.items()});print(A['nuvola'][:40])
h=open('gioco2.html').read().replace('/*ARTE*/',json.dumps(A)).replace('/*MIS*/',json.dumps(S)).replace('/*MUC*/',json.dumps(M)).replace('/*PAE*/',json.dumps(P)).replace('/*NUO*/',json.dumps(NU)).replace('/*SUONI*/',json.dumps(snd))
os.makedirs('pub',exist_ok=True);open('pub/index.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}</style></head><body>'+h+'</body></html>');open('minigioco_mucca.html','w').write(h);print(len(h))
