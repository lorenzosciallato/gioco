# colori del bacetto uguali a quelli della cena, palpebre chiuse prese dal bacetto, e tutto salvato per il gioco
import numpy as np,cv2,json;from PIL import Image
D='/home/claude/sz/imp/z/fid/';P='/home/claude/sz/pub/i_'
O={1:(396,168,650,352),2:(322,150,576,330),3:(318,166,596,362),4:(326,146,664,336)}
J={};S=Image.new('RGB',(4*900,1300),(20,42,70))
for i in range(1,5):
    c=np.array(Image.open(D+f'c{i}.png')).astype(np.float32);b=np.array(Image.open(D+f'b{i}.png').resize((c.shape[1],c.shape[0]))).astype(np.float32)
    ok=(c[...,3]>250)&(b[...,3]>250);w=ok&(np.abs(c-b)[...,:3].max(-1)<45);X=np.c_[b[w][:,:3],np.ones(w.sum())];Y=c[w][:,:3]
    for _ in range(4):
        M,*_r=np.linalg.lstsq(X[::7],Y[::7],rcond=None);e=np.abs(X@M-Y).max(1);k=e<np.percentile(e,80);X,Y=X[k],Y[k]
    n=np.clip(b[...,:3]@M[:3]+M[3],0,255);b[...,:3]=n;print(i,'scarto',np.abs(n[w]-c[w][:,:3]).mean().round(2))
    Image.fromarray(b.round().astype(np.uint8),'RGBA').save(D+f'b{i}k.png')
    x0,y0,x1,y1=O[i];m=np.zeros(c.shape[:2],np.float32);m[y0+14:y1-14,x0+14:x1-14]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None]
    chi=c*(1-m)+b*m;At=np.concatenate([c[y0:y1,x0:x1],chi[y0:y1,x0:x1]],1);W=x1-x0;Image.fromarray(At.round().clip(0,255).astype(np.uint8),'RGBA').save(P+f'fidcv{i}.webp',quality=94,alpha_quality=96,method=6)
    J[f'fidc{i}']=dict(atl=f'fidcv{i}',w=2*W,h=y1-y0,z=dict(os=dict(r=[x0,y0,x1,y1],s=dict(A=[0,0],C=[W,0]))))
    for t,a in(('c',c),('b',b)):q=Image.fromarray(a.round().astype(np.uint8),'RGBA');q.resize((round(q.width*.86),1032),Image.LANCZOS).save(P+f'fid{t}{i}.webp',quality=90,alpha_quality=95,method=6)
    q=Image.fromarray(chi.round().clip(0,255).astype(np.uint8),'RGBA').crop((0,0,900,620));S.paste(q,((i-1)*900,0),q);q=Image.fromarray(b.round().astype(np.uint8),'RGBA').crop((0,0,900,620));S.paste(q,((i-1)*900,650),q)
json.dump(J,open('cena2.json','w'));S.resize((1800,650)).save('/home/claude/sz/cat/z1.png')
# il muretto della trattoria, per metterci qualcuno dietro
t=Image.open('/home/claude/sz/pub/ib_trattoria.webp').convert('RGBA');a=np.array(t);h,w=a.shape[:2];al=np.zeros((h,w),np.uint8);al[round(h*.6235):]=255
rgb=a[...,:3].astype(int);cielo=np.abs(rgb-np.array([2,41,74])).max(-1)<26;su=~cielo&(np.arange(h)[:,None]<h*.6235)&(np.arange(h)[:,None]>h*.45);lab,_n=None,None
n,lab=cv2.connectedComponents(su.astype(np.uint8));vasi=np.isin(lab,[k for k in np.unique(lab[int(h*.615)]) if k>0]);al[vasi]=255;al=cv2.GaussianBlur(al,(3,3),0);a[...,3]=al;Image.fromarray(a).save(P+'muretto.webp',quality=90,alpha_quality=95,method=6)
