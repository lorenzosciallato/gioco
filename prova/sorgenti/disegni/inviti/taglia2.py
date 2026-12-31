import re
s=open('taglia.py').read();exec(s[:s.index("G,SK,CR")])
G=(0,255,0);PUB='/home/claude/sz/pub/'
def via_ombra(A,y0=0):
    A=A.astype(int);m=(A[...,1]-np.maximum(A[...,0],A[...,2])>70)&(A[...,1]<215)&(A[...,0]<80);m=nd.binary_opening(m,iterations=5);m=nd.binary_dilation(m,iterations=9)&(A[...,1]-np.maximum(A[...,0],A[...,2])>18)
    m[:0 if y0 is True else y0]=False;A[m]=G;return A.astype(np.uint8)
def pezzo(src,box,nome,h,om=False,pad=4,tagliaverso=None):
    A=np.asarray(Image.open(src).convert('RGB').crop(box)).copy()
    if om:A=via_ombra(A,om)
    C=chiave(A,1 if 'varie' in src or 'cibi' in src or '_c' in src else 4);m=C[...,3]>30;lab,n=nd.label(m);k=nd.sum(m,lab,range(1,n+1));
    for i,v in enumerate(k):
        if v<(3500 if not om else 200):C[lab==i+1]=0
    if tagliaverso:C=tagliaverso(C)
    m=C[...,3]>8;x=np.where(m.any(0))[0];y=np.where(m.any(1))[0];C=np.pad(C[y[0]:y[-1]+1,x[0]:x[-1]+1],((pad,pad),(pad,pad),(0,0)));salva(C,nome,h);return (box[0]+x[0]-pad,box[1]+y[0]-pad,C.shape)
if __name__=='__main__':
    # speaker: tre pose sullo stesso taglio in basso (y 1303)
    def giu(C):C[-1:]=0;return C
    r=[pezzo('radio.png',(0,40,896,1302),'ra1',960),pezzo('radio.png',(890,40,1700,1302),'ra2',1010),pezzo('radio.png',(1686,480,2529,1318),'ra3',700)];print(r)
    c=[pezzo('cibi.png',(0,0,710,520),'sgb',330,True),pezzo('cibi.png',(740,0,1421,520),'sga',360,True),pezzo('cibi.png',(120,600,620,1200),'sgc',560,True),pezzo('cibi.png',(740,600,1421,1200),'sgd',480,True),pezzo('cibi.png',(0,1330,735,1660),'sge',240,True),pezzo('cibi.png',(740,1300,1421,1700),'sgf',300,True)];print(c)
    # il solo caciocavallo, da tenere in mano
    A=np.asarray(Image.open('cibi.png')).copy();A[600:1200,190:236]=G;A[600:1200,494:560]=G;A[600:706]=G;Image.fromarray(A).save('_c.png');print(pezzo('_c.png',(240,735,492,1100),'sgg',300,True))
    q=[pezzo('varie.png',(150,40,720,640),'gl1',560),pezzo('varie.png',(800,20,1400,640),'gl2',580),pezzo('varie.png',(200,690,560,1200),'mic',520,390),pezzo('varie.png',(860,670,1300,1190),'gri',420),pezzo('varie.png',(120,1290,620,1660),'fic',300,True),pezzo('varie.png',(890,1240,1260,1720),'aso',420,True)];print(q)
    mi=np.asarray(Image.open('mic.png')).copy();mi[436:,127:127+118]=mi[436:,127-118:127][:,::-1];mi[372:428,106:115]=mi[430,108:117] if 0 else [28,95,100,255];Image.fromarray(mi).save('mic.png');Image.fromarray(mi).save(PUB+'i_mic.webp',quality=93,method=6)
    for k in('sg1','sg4','sg5','sg6'):pass
    for a,b in(('stanza','ib_poker'),('studio','ib_radio'),('piazza','ib_sagra')):Image.open(a+'.png').resize((1080,1341),Image.LANCZOS).crop((0,0,1080,1341)).save(PUB+b+'.webp',quality=90,method=6)
    # il tavolo davanti ai giocatori, il bancone davanti allo speaker
    I=Image.open('stanza.png');s=3;m=Image.new('L',(1421*s,1764*s));d=ImageDraw.Draw(m);e=lambda y:d.ellipse([(56.5)*s,(1217+y)*s,(1365)*s,(1601+y)*s],fill=255)
    e(0);e(51);d.rectangle([56.5*s,1409*s,1365*s,1460*s],fill=255);d.rectangle([512*s,1500*s,909*s,1764*s],fill=255);m=m.resize(I.size,Image.LANCZOS);I=I.convert('RGBA');I.putalpha(m);B=(40,1200,1382,1764);I=I.crop(B);I=I.resize((1100,round(1100*I.height/I.width)),Image.LANCZOS);I.save(PUB+'i_pktav.webp',quality=92,method=6);print('tavolo',B,I.size)
    # le mani da sole e il corpo senza panino
    a=np.asarray(Image.open('sg1.png')).astype(float)
    for k,q in(('sg2','sg5'),('sg3','sg6')):
        b=np.asarray(Image.open(k+'.png')).astype(float).copy();h,w=b.shape[:2];X=slice(int(w*.36),int(w*.64));Y=slice(330,590);R=b[Y,X];sk=(np.abs(R[...,0]-247)<16)&(np.abs(R[...,1]-169)<20)&(np.abs(R[...,2]-126)<20);ln=(np.abs(R[...,0]-215)<22)&(np.abs(R[...,1]-122)<22)&(np.abs(R[...,2]-84)<22);
        M=nd.binary_closing(np.pad(sk|(ln&nd.binary_dilation(sk,iterations=4)),9,mode='edge'),iterations=4)[9:-9,9:-9];lab,n=nd.label(M);z=nd.sum(M,lab,range(1,n+1));M=np.isin(lab,[i+1 for i,v in enumerate(z) if v>900]);M=nd.binary_fill_holes(M);M=nd.binary_opening(np.pad(M,9,mode='edge'),iterations=6)[9:-9,9:-9];al=nd.gaussian_filter(nd.binary_erosion(M,iterations=1).astype(float),.8)
        H=np.zeros_like(R);H[...,:3]=np.where(M[...,None],R[...,:3],[247,169,126]);H[...,3]=al*255;Image.fromarray(H.round().astype(np.uint8)).save(k+'m.png');Image.fromarray(H.round().astype(np.uint8)).save(PUB+'i_'+k+'m.webp',quality=93,method=6)
        print(k,w,h,X,Y)
        N=b.copy();x0,x1=int(w*.36),int(w*.64)
        c=w//2;y1=622 if k=='sg2' else 565;N[392:y1,c-80:c+80]=a[392:y1,c-80:c+80]
        if k=='sg3':N[565:618,c-72:c+72]=[249,229,197,255]
        F=N[Y,X];F[...,:3]=F[...,:3]*(1-al[...,None])+H[...,:3]*al[...,None];N[Y,X]=F;Image.fromarray(N.round().astype(np.uint8)).save(q+'.png')
    V=Image.new('RGB',(2700,1900),(90,60,120));x=0
    for k in['ra1','ra2','ra3']:im=Image.open(k+'.png');im.thumbnail((500,640));V.paste(im,(x,0),im);x+=510
    for k in['sg5','sg6']:im=Image.open(k+'.png');im.thumbnail((640,640));V.paste(im,(x,0),im);x+=470
    x=0
    for k in['pm1','pm2','pm3']:im=Image.open(k+'.png');im.thumbnail((640,640));V.paste(im,(x,650),im);x+=580
    im=Image.open(PUB+'i_pktav.webp');im.thumbnail((900,600));V.paste(im,(1750,650),im);x=0
    for k in['sga','sgb','sgc','sgd','sge','sgf','sgg','gl1','gl2','mic','gri','fic','aso']:im=Image.open(k+'.png');im.thumbnail((240,500));V.paste(im,(x,1330),im);x+=190
    V.save('v2.png')
