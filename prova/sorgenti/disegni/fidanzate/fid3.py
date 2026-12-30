# la sola testa di ogni fidanzata (capelli compresi), da attaccare agli oggetti
import numpy as np,cv2,json;from PIL import Image,ImageDraw
D='/home/claude/sz/imp/z/fid/';J=json.load(open('fid2.json'))
# collo: (x sinistra, x destra, y taglio); capelli: tinte e fin dove arrivano
C={1:dict(col=(325,505,505),cap=[(80,42,32),(95,50,38)],y=720,x=(0,835)),2:dict(col=(258,410,500),cap=[(152,88,50),(122,68,38),(140,80,46)],y=640,x=(0,724)),3:dict(col=(258,402,482),cap=[(140,58,36),(150,64,42)],y=476,x=(0,731)),4:dict(col=(290,425,472),cap=[(62,34,32),(72,42,38)],y=470,x=(0,807))}
S=Image.new('RGB',(2400,900),(110,170,120));JJ={}
for i,c in C.items():
    a=np.array(Image.open(D+f'g{i}.png'));H,W=a.shape[:2];f=a[...,:3].astype(int);yy,xx=np.mgrid[0:H,0:W];hair=np.min([np.abs(f-np.array(t)).max(-1) for t in c['cap']],0)<26;hair&=yy<c['y'];hair=cv2.morphologyEx(hair.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(hair);k=1+st[1:,4].argmax();hair=np.isin(lb,[j for j in range(1,n) if st[j,4]>1500])
    x0,x1,y1=c['col'];m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);chin={1:457,2:417,3:452,4:419}[i];d.rectangle((0,0,W,chin-6),fill=255);d.rectangle((x0,chin-20,x1,y1),fill=255);d.ellipse((x0,y1-26,x1,y1+26),fill=255);faccia=np.array(m)>0
    # sotto il mento, fuori dal collo, restano solo i capelli
    M=(faccia|hair).astype(np.float32)
    ore=((np.abs(f-np.array((236,170,48))).max(-1)<40)|(f.min(-1)>185))&(yy<520)&(yy>300)&((i==1)|(i==2));ore=cv2.dilate(cv2.morphologyEx(ore.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((5,5),np.uint8));M=np.maximum(M,ore)
    if i==1:
        p=np.array([(0,0),(835,0),(835,700),(700,640),(420,680),(330,680),(160,640),(110,690),(0,600)],np.int32);q=np.zeros((H,W),np.uint8);cv2.fillPoly(q,[p],1);M*=cv2.GaussianBlur(q.astype(np.float32),(0,0),12)>.5
    if i==2:  # i capelli lunghi finiscono a punta, non a coltello
        p=np.array([(0,0),(724,0),(724,500),(640,655),(585,560),(500,548),(410,540),(258,540),(200,555),(90,610),(0,560)],np.int32);q=np.zeros((H,W),np.uint8);cv2.fillPoly(q,[p],1);q=cv2.GaussianBlur(q.astype(np.float32),(0,0),14)>.5;M*=q
    M=cv2.GaussianBlur(M,(0,0),1.1);M=np.clip((M-.3)/.4,0,1);b=a.copy();b[...,3]=(a[...,3]*M).astype(np.uint8)
    im=Image.fromarray(b);bb=im.getbbox();bb=(bb[0],bb[1],bb[2],min(bb[3],780));im=im.crop(bb);im.save(D+f'h{i}.png');z=json.loads(json.dumps(J[f'fid{i}']))
    for q in z['z'].values():q['r']=[q['r'][0]-bb[0],q['r'][1]-bb[1],q['r'][2]-bb[0],q['r'][3]-bb[1]]
    JJ[f'fidt{i}']=dict(z,H=im.height,collo=[round(((x0+x1)/2-bb[0])/im.width,4),round((y1+4-bb[1])/im.height,4)],faccia=round((chin-60)/im.height,3));print(i,im.size,JJ[f'fidt{i}']['collo']);S.paste(im,((i-1)*600,0),im)
json.dump(JJ,open('fid3.json','w'));S.save('/home/claude/sz/cat/z1.png')
O=Image.new('RGB',(2400,700),(110,170,120))
for j,n in enumerate(('lombrico','scatola','lavatrice','cetriolo','piccione')):
    q=Image.open(f'/home/claude/sz/pub/i_{n}.webp').convert('RGBA');print(n,q.size);q.thumbnail((470,680));q=q.resize((q.width*470//max(q.width,1) if q.width<470 and q.height<300 else q.width,q.height));O.paste(q,(j*480,0),q)
O.save('/home/claude/sz/cat/z2.png')
