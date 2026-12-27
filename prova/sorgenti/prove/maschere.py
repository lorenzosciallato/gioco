# ritaglia il primo piano (tutto cio' che non e' cielo) di ogni mondo: m_<k>.webp con trasparenza, solo la fascia che serve al titolo
from PIL import Image,ImageFilter
import numpy as np,glob,os,json,sys
from scipy import ndimage as nd
THR={'highbury':9,'scilly':7,'verona':6,'tregua':6,'roma':8.5,'martin':12,'vicenza':12}
out={}
for f in sorted(glob.glob('pub/e_*.jpg')):
    k=os.path.basename(f)[2:-4]
    if k=='scilly_alto':continue
    im=Image.open(f).convert('RGB');W0,H0=im.size;w=540;h=round(H0*w/W0);sm=im.resize((w,h),Image.LANCZOS)
    a=np.asarray(sm.filter(ImageFilter.GaussianBlur(2.2))).astype(float)
    gx=np.abs(a[:,2:]-a[:,:-2]).sum(2);gx=np.pad(gx,((0,0),(1,1)));gy=np.abs(a[2:]-a[:-2]).sum(2);gy=np.pad(gy,((1,1),(0,0)));g=np.maximum(gx,gy)
    if '-v' in sys.argv:print(k,[round(float(np.percentile(g[:h//4],p)),1) for p in (50,90,99,100)],[round(float(np.percentile(g[int(h*.7):],p)),1) for p in (10,50,90)])
    liscio=g<THR.get(k,7)
    lab,n=nd.label(liscio);top=set(lab[0][lab[0]>0]);cielo=np.isin(lab,list(top))
    cielo=nd.binary_dilation(cielo,iterations=3);cielo=nd.binary_erosion(cielo,iterations=2,border_value=1)
    # il cielo non sta mai sotto il primo piano pieno: sotto la riga dove il primo piano copre tutta la larghezza e' tutto primo piano
    pieno=np.where(((~cielo).mean(1)>.985)&(np.arange(h)>h*.3))[0];y1=int(pieno[0]) if len(pieno) else h
    cielo[y1:]=False
    fg=~cielo;fg=nd.binary_opening(fg,iterations=1)
    # via le isole piccole di primo piano perse nel cielo (stelle, rumore)
    lab,n=nd.label(fg);sz=nd.sum(fg,lab,range(1,n+1));
    for i,s in enumerate(sz):
        if s<40:fg[lab==i+1]=False
    lab,n=nd.label(fg);tieni=set(lab[min(h-1,y1+1)])|set(lab[h-1]);tieni.discard(0);fg=np.isin(lab,list(tieni))
    ys=np.where(fg.any(1))[0];y0=int(ys[0])
    col=np.array([np.argmax(fg[:,x]) if fg[:,x].any() else h for x in range(w)])
    med=int(np.median(col));p80=int(np.percentile(col,80))
    tb=min(y1,int(np.percentile(col,65))+int(h*.012));y2=min(h,tb+int(h*.05));tb=int(np.percentile(col,11))
    out[k]={'y0':round(max(0,y0-2)/h,4),'tb':round(tb/h,4),'y2':round(y2/h,4),'med':round(med/h,4)}
    al=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7))
    rgba=sm.copy();rgba.putalpha(al);rgba=rgba.crop((0,max(0,y0-2),w,y2));rgba.save('pub/m_%s.webp'%k,quality=62,alpha_quality=70,method=6)
    dbg=Image.composite(sm,Image.new('RGB',(w,h),'#ff00c8'),al);dbg.save('tmp/md_%s.jpg'%k,quality=70)
json.dump(out,open('tmp/masch.json','w'));print(json.dumps(out))
