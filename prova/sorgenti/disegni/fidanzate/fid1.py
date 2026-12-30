# le fidanzate nuove: scontorno pulito (niente rosa sui bordi), grana tolta, alte 1250
import numpy as np,cv2;from PIL import Image
D='/home/claude/sz/imp/z/fid/'
for i in range(1,5):
    a=np.array(Image.open(D+f'f{i}.png').convert('RGB'))[:,900:2500];a=cv2.bilateralFilter(a,9,16,3).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g;al=np.clip(1-(m-60)/120,0,1);al=np.where((np.abs(r-b)<95)&(m>50),al,1.);al=np.clip((al-.4)/.5,0,1).astype(np.float32)
    pulito=(al>.99)&~((m>14)&(r>b*.8)&(b>g+14));pulito=cv2.erode(pulito.astype(np.uint8),np.ones((3,3),np.uint8));zona=cv2.dilate((al<.99).astype(np.uint8),np.ones((9,9),np.uint8))>0
    rosa=((m>14)&(r>b*.8)&(b>g+14));buono=((~zona)|(pulito>0))&~rosa;_,lb=cv2.distanceTransformWithLabels((~buono).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);y,x=np.where(buono);T=np.zeros((lb.max()+1,3),np.float32);T[lb[y,x]]=a[y,x];c=np.where(buono[...,None],a,T[lb])
    ys,xs=np.where(al>.5);x0,x1,y0=xs.min(),xs.max()+1,ys.min();c=c[y0:,x0:x1];al=al[y0:,x0:x1];k=1250/c.shape[0];p=np.dstack([c*al[...,None],al*255]);q=cv2.resize(p,(round(c.shape[1]*k),1250),interpolation=cv2.INTER_AREA);A=q[...,3:]/255;q[...,:3]=np.where(A>.01,q[...,:3]/np.maximum(A,.01),0)
    Image.fromarray(q.clip(0,255).round().astype(np.uint8),'RGBA').save(D+f'g{i}.png');print(i,q.shape)
S=Image.new('RGB',(2400,2000),(110,170,120))
from PIL import ImageDraw
F=[(300,60,740,500),(230,60,670,500),(200,60,640,500),(330,40,770,480)]
for i,b in enumerate(F):
    a=Image.open(D+f'g{i+1}.png').crop(b);z=1000/440;a=a.resize((1000,1000),Image.LANCZOS);ox,oy=i%2*1200,i//2*1000;S.paste(a,(ox,oy),a);d=ImageDraw.Draw(S)
    for k in range(0,440,40):
        d.line([(ox+k*z,oy),(ox+k*z,oy+1000)],fill=(0,0,0) if k%200==0 else (150,150,150));d.line([(ox,oy+k*z),(ox+1000,oy+k*z)],fill=(150,150,150));d.text((ox+k*z+2,oy+2),str(b[0]+k),fill=(255,255,0));d.text((ox+2,oy+k*z+2),str(b[1]+k),fill=(255,255,0))
S.save('/home/claude/sz/cat/z1.png')
