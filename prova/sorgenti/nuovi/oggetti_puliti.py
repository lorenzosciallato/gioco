# palloni di una tinta sola e maniche a vento disegnate piatte
import numpy as np,json
from PIL import Image,ImageDraw
A=json.load(open('atlante.json'));O=Image.open('/mnt/user-data/outputs/lavoro/sz/oggetti_prima.webp').convert('RGBA');a=np.array(O).astype(float)
for k in ('p1934','p1944'):
    x,y,w,h=A[k];s=a[y:y+h,x:x+w];m=s[...,3]>200;md=np.median(s[m][:,:3],0);d=s[...,:3]-md;L=np.abs(d).sum(2)
    q=(L<150)&m;s[...,:3][q]=md+d[q]*.34
O=Image.fromarray(a.clip(0,255).astype(np.uint8))
def cono(k,T,bande):
    x,y,w,h=A[k];Z=6;I=Image.new('RGBA',(w*Z,h*Z),(0,0,0,0));d=ImageDraw.Draw(I);W,H=w*Z,h*Z;r0=H*.47;x0=W*.075;x1=W*.93
    up=lambda t:H*.5-r0*(1-t*.62)+H*.10*t*t;dn=lambda t:H*.5+r0*(1-t*.62)+H*.10*t*t
    X=lambda t,v:x0+(x1-x0)*t+W*.045*(1-t*.6)*np.sin(np.pi*v)
    def fascia(t0,t1,c):
        for v0,v1,f in ((0,.62,0),(.62,1,1)):
            P=[(X(t0,v),up(t0)+(dn(t0)-up(t0))*v) for v in np.linspace(v0,v1,20)]+[(X(t1,v),up(t1)+(dn(t1)-up(t1))*v) for v in np.linspace(v1,v0,20)];d.polygon(P,fill=c[f])
    n=len(bande)
    for i,b in enumerate(bande):
        for j in range(6):fascia((i+j/6)/n,(i+(j+1)/6)/n+.002,T[b])
    d.ellipse((x0-W*.05,H*.5-r0,x0+W*.05,H*.5+r0),fill=T['b'][0]);d.ellipse((x0-W*.036,H*.5-r0*.88,x0+W*.036,H*.5+r0*.88),fill=T['b'][1])
    O.paste(Image.new('RGBA',(w,h),(0,0,0,0)),(x,y));O.paste(I.resize((w,h),Image.LANCZOS),(x,y))
cono('manica',{'r':('#d8392b','#a92a22'),'w':('#f6efe0','#d9cfbb'),'b':('#7e211b','#54140f')},'rwrwr')
cono('arancio',{'o':('#ee7a22','#c65a14'),'b':('#a2480f','#6f2f08')},'ooooo')
O.save('pub/oggetti.webp',quality=94,method=6);b=Image.new('RGB',O.size,(90,130,90));b.paste(O,(0,0),O);b.save('cat/o.jpg')
