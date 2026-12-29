# il fianco della mano era tagliato dritto: lo arrotondo (solo togliendo un velo, colori e resto identici)
import numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter1d as gf
P='/home/claude/sz/'
for i in range(1,6):
    a=np.array(Image.open(P+f'imp/z/x2/i_bk{i}.webp').convert('RGBA')).astype(float);H,W=a.shape[:2];al=a[...,3]/255;X=np.arange(W)
    m=al>.5;xr=np.array([X[r].max()+1 if r.any() else 0 for r in m],float);xl=np.array([X[r].min() if r.any() else 0 for r in m],float)
    # il fianco tagliato
    pi=np.where(xr>=W-1)[0];y0,y1=pi.min(),pi.max();A,B=y0-14,y1+34;c=(y0+y1)/2+4;t=np.arange(A,B+1);s=xr.copy()
    # curva a goccia: parte e arriva sui bordi veri, con la pancia al centro
    from scipy.interpolate import PchipInterpolator as PI
    s[A:B+1]=np.minimum(xr[A:B+1],PI([A,y0+3,c,y1-2,B],[xr[A],W-7.5,W-1.5,W-5.5,xr[B]])(t));s[y0+3:B+6]=np.minimum(s,gf(s,4))[y0+3:B+6]
    for y in range(A-6,B+6):al[y]*=np.clip(s[y]-X,0,1)
    if i==1:
        l=np.maximum(xl,gf(xl,11));
        for y in range(212,320):al[y]*=np.clip(X+1-l[y],0,1)
    a[...,3]=al*255;Image.fromarray(a.round().astype(np.uint8)).save(P+f'pub/i_bk{i}.webp',quality=92,alpha_quality=97,method=6)
