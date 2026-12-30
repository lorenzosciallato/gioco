# le fidanzate a cena (c) e col bacetto (b): stesso ritaglio per tutte e due, cosi' si scambiano senza scatti. n = ti ha notato (solo 1 e 2)
import numpy as np,cv2;from PIL import Image
D='/home/claude/sz/imp/z/fid/'
def pulisci(im):
    a=cv2.bilateralFilter(np.array(im.convert('RGB')),9,16,3).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g;al=np.clip(1-(m-60)/120,0,1);al=np.where((np.abs(r-b)<95)&(m>50),al,1.);al=np.clip((al-.4)/.5,0,1).astype(np.float32)
    rosa=((m>14)&(r>b*.8)&(b>g+14));pulito=(al>.99)&~rosa;pulito=cv2.erode(pulito.astype(np.uint8),np.ones((3,3),np.uint8));zona=cv2.dilate((al<.99).astype(np.uint8),np.ones((9,9),np.uint8))>0
    buono=((~zona)|(pulito>0))&~rosa;_,lb=cv2.distanceTransformWithLabels((~buono).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);y,x=np.where(buono);T=np.zeros((lb.max()+1,3),np.float32);T[lb[y,x]]=a[y,x];return np.where(buono[...,None],a,T[lb]),al
def salva(c,al,box,h,out):
    x0,y0,x1,y1=box;c=c[y0:y1,x0:x1];al=al[y0:y1,x0:x1];k=h/(y1-y0);p=np.dstack([c*al[...,None],al*255]);q=cv2.resize(p,(round((x1-x0)*k),h),interpolation=cv2.INTER_AREA);A=q[...,3:]/255;q[...,:3]=np.where(A>.01,q[...,:3]/np.maximum(A,.01),0);im=Image.fromarray(q.clip(0,255).round().astype(np.uint8),'RGBA');im.save(D+out);return im
k=3400/1920;L=[(round((40+j*970)*k)+4,round((40+j*970+871.36)*k)-4) for j in(0,1)]
bb=lambda al:(lambda y,x:(x.min(),y.min(),x.max()+1,y.max()+1))(*np.where(al>.5))
S=Image.new('RGB',(4600,2600),(20,42,70));
for i in range(1,5):
    P=Image.open(D+f'cena{i}.png');A=[pulisci(P.crop((a,0,b,P.height))) for a,b in L];B=[bb(x[1]) for x in A];print(i,B)
    u=(min(B[0][0],B[1][0]),min(B[0][1],B[1][1]),max(B[0][2],B[1][2]),min(B[0][3],B[1][3]))
    for j,n in enumerate('cb'):
        q=salva(*A[j],u,1200,f'{n}{i}.png');S.paste(q,((i-1)*1150,j*1250),q)
P=Image.open(D+'cena5.png')
for j,(a,b) in enumerate(L):c,al=pulisci(P.crop((a,0,b,P.height)));salva(c,al,bb(al),1250,f'n{j+1}.png')
S.resize((2300,1300)).save('/home/claude/sz/cat/z1.png')
