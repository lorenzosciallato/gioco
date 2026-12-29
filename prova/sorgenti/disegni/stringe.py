# il disegno finito al doppio: ingrandito liscio, poi ogni bordo viene stretto su se stesso (stesse forme, stessi colori, niente tavolozza). Legge soltanto, scrive dove gli si dice
import numpy as np,cv2,sys;from PIL import Image
def doppio(im,su=2,giri=3,forza=1.15,pieno=False):
    a=np.array(im.convert('RGBA')).astype(np.float32);
    n=cv2.bilateralFilter(a[...,:3],5,14,1.6);al=a[...,3:]/255;p=np.dstack([n*al,a[...,3]]);h,w=p.shape[:2];H,W=h*su,w*su;bt=cv2.BORDER_REPLICATE if pieno else cv2.BORDER_CONSTANT
    P=8;p=cv2.copyMakeBorder(p,P,P,P,P,bt);q=cv2.resize(p,None,fx=su,fy=su,interpolation=cv2.INTER_CUBIC);q=cv2.GaussianBlur(q,(0,0),.8)
    q=np.clip(q,0,255);yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32)
    for g in range(giri):
        s=cv2.GaussianBlur(q,(0,0),.9);gx=cv2.Scharr(s,cv2.CV_32F,1,0)/32;gy=cv2.Scharr(s,cv2.CV_32F,0,1)/32;e=np.sqrt((gx*gx+gy*gy).sum(-1));e=e/(e+5)
        e=cv2.GaussianBlur(e,(0,0),1.0);ex=cv2.Scharr(e,cv2.CV_32F,1,0)/32;ey=cv2.Scharr(e,cv2.CV_32F,0,1)/32
        k=forza*3.2;dx,dy=-ex*k,-ey*k;m=np.sqrt(dx*dx+dy*dy)+1e-6;c=np.minimum(1,.75/m);q=cv2.remap(q,xx+dx*c,yy+dy*c,cv2.INTER_CUBIC if g<giri-1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=np.clip(q,0,255)
    q=q[P*su:P*su+H,P*su:P*su+W];A=q[...,3:];r=np.where(A>1,q[...,:3]/np.maximum(A,1)*255,0)
    si=(A[...,0]>150).astype(np.uint8);_,lb=cv2.distanceTransformWithLabels(1-si,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);y,x=np.where(si>0);T=np.zeros((lb.max()+1,3),np.float32);T[lb[y,x]]=r[y,x];r=np.where(A>60,r,T[lb])
    return Image.fromarray(np.dstack([np.clip(r,0,255),np.clip(A,0,255)]).round().astype(np.uint8),'RGBA')
if __name__=='__main__':
    V='/home/claude/sz/imp/z/cal/vecchi/pub/i_%s.webp';L=sys.argv[1:];S=Image.new('RGB',(2000,900*len(L)),(124,196,232))
    for i,n in enumerate(L):
        a=Image.open(V%n).convert('RGBA');b=doppio(a)
        for j,q in enumerate((a.resize(b.size,Image.BICUBIC),b)):c=q.crop((int(b.width*.28),int(b.height*.03),int(b.width*.28)+500,int(b.height*.03)+450)).resize((1000,900),Image.BICUBIC);S.paste(c,(j*1000,i*900),c)
    S.save('/home/claude/sz/cat/z1.png')
