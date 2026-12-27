# dai cinque sfondi approvati resta solo il primo piano: tribune, alberi, panchine, gente
from PIL import Image,ImageDraw
import numpy as np,cv2
def carica(i):return np.array(Image.open(f'pub/sfondo{i}.jpg').convert('RGB'))
OUT={}
def poly(sh,P):
    m=Image.new('L',(sh[1],sh[0]),0);ImageDraw.Draw(m).polygon([(x/100*sh[1],y/100*sh[0]) for x,y in P],fill=255);return np.array(m)
# certo = sicuramente davanti, forse = da decidere guardando i colori
def grab(i,certo,forse,y0):
    a=carica(i);h,w=a.shape[:2];Y=int(h*y0);s=.5
    M=np.full((h,w),0,np.uint8)
    for p in forse:M[poly(a.shape,p)>0]=3
    for p in certo:M[poly(a.shape,p)>0]=1
    b=cv2.resize(a[Y:],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);m=cv2.resize(M[Y:],(b.shape[1],b.shape[0]),interpolation=cv2.INTER_NEAREST)
    cv2.grabCut(cv2.cvtColor(b,cv2.COLOR_RGB2BGR),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=((m==1)|(m==3)).astype(np.uint8)*255
    f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((2,2)));f=cv2.resize(f,(w,h-Y),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur(f,(0,0),1.3)
    r=np.dstack([a[Y:],np.clip((f.astype(float)-90)*255/110,0,255).astype(np.uint8)]);Image.fromarray(r).save(f'zone/f{i}.png');return r
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
grab(1,[R(0,91,100,100),R(26,86,76,92),R(6.1,64.5,6.8,92),R(93.4,64.5,94,92),R(4.3,63.8,9,64.4),R(91.6,63.8,96.5,64.4),R(9,82,19,90),R(79,82,89,90),R(0,88,100,92)],
 [[(0,77),(8,76),(13,75.5),(18,78),(20,81),(25,80),(35,79),(40,82),(50,81),(58,83),(65,80),(70,82),(76,79),(82,75.5),(88,76),(92,80),(97,78),(100,79),(100,92),(0,92)],R(3,63,10,65),R(90.5,63,97.5,65),R(5.8,63,7.2,92),R(93,63,94.5,92)],.60)
grab(2,[R(0,95,100,100),R(22,88,78,96),[(14,79.6),(87,82.4),(87,83),(76,86.5),(23,85),(14,80.5)],R(7,62,7.8,90),R(4.6,59.5,10.5,61),R(94,78,96,80),R(91,82,97,88),R(2,80,9,88)],
 [R(4,58.8,11,61.6),R(6.6,59,8.3,91),[(0,78),(5,75.5),(10,76),(13,78),(13,96),(0,96)],[(13.4,78.8),(88.5,81.3),(88.5,96),(13,96)],[(87,83),(90,81),(93.5,79),(95,74.2),(97,79),(100,82),(100,96),(87,96)],R(0,90,100,96)],.56)
S=Image.new('RGB',(1640,1100),(255,0,255))
for n,i in enumerate((1,2)):
    q=Image.open(f'zone/f{i}.png');q=q.resize((810,int(q.height*810/q.width)));S.paste(q,(n*820,0),q)
S.save('cat/o.png')
a=carica(3);h,w=a.shape[:2];Y=int(h*.58)
m=Image.new('L',(w*2,(h-Y)*2),0);d=ImageDraw.Draw(m);P=lambda L:[(x/100*w*2,(y/100*h-Y)*2) for x,y in L]
# solo le gradinate, la rete e i due fari: forme nette
d.polygon(P([(9.6,86.55),(90.8,86.55),(98.6,95.4),(100,95.4),(100,100),(0,100),(0,95.4),(1.2,95.4)]),fill=255)
G=Image.open('zone/f3.png') if False else None
b=cv2.cvtColor(a[Y:],cv2.COLOR_RGB2BGR);M=np.full(b.shape[:2],0,np.uint8)
for r_ in (R(2.8,61.3,9.4,63.6),R(91.2,62.9,97.8,65.3)):M[poly(a.shape,r_)[Y:]>0]=3
for r_ in (R(3.4,61.9,8.8,63),R(91.9,63.6,97,64.7)):M[poly(a.shape,r_)[Y:]>0]=1
s=cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);n=cv2.resize(M,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST);cv2.grabCut(s,n,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
f=cv2.resize((((n==1)|(n==3))*255).astype(np.uint8),(w,h-Y),interpolation=cv2.INTER_CUBIC)
g=np.array(m.resize((w,h-Y),Image.LANCZOS));r=np.dstack([a[Y:],np.maximum(g,f)])
for x0,y0 in ((6.05,63.2),(94.35,64.9)):   # i pali ridisegnati dritti
    X=int(x0/100*w);k=5;y1=int(y0/100*h)-Y;y2=int(.90*h)-Y;c=np.array([92,104,100]);r[y1:y2,X-k:X+k,:3]=c;r[y1:y2,X-k:X-k+3,:3]=c+26;r[y1:y2,X-k:X+k,3]=np.maximum(r[y1:y2,X-k:X+k,3],255)
Image.fromarray(r).save('zone/f3.png')
grab(4,[R(0,86,100,100),R(12,76.5,88,86),R(6.4,66,7.6,80),R(92.6,66,93.6,80),R(5.5,64.4,9.2,66.2),R(91.2,64.4,95,66.2)],
 [R(5,63.8,9.8,67),R(90.8,63.8,95.5,67),R(5.2,66,9.6,82),R(91,66,95.4,82),[(0,74),(8,73),(14,71),(28,71),(34,73.5),(38,73.5),(38,76),(62,76),(64,73.5),(78,73.5),(84,73),(92,73),(97,73.5),(100,74),(100,87),(0,87)]],.60)
S=Image.new('RGB',(1640,700),(255,0,255))
for n,i in enumerate((3,4)):
    q=Image.open(f'zone/f{i}.png');q=q.resize((810,int(q.height*810/q.width)));S.paste(q,(n*820,0),q)
S.save('cat/o.png')