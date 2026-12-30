# gli occhi rifatti (30 dic): quando aspetta resta coi suoi, chiusi e offesi non escono mai dal viso, il bordo coi capelli resta pulito
from fid2 import *

BO={1:[(530,110),(545,150),(560,183),(563,200),(564,235),(566,245),(572,258),(583,280),(590,300)],2:[(430,100),(442,130),(455,148),(461,165),(463,185),(464,205),(467,225),(474,245),(478,270)],3:[(455,90),(465,120),(475,138),(483,158),(486,180),(488,215),(491,240),(498,260),(508,280)],4:[(470,80),(482,110),(497,140),(501,155),(504,185),(506,200),(515,225),(527,250)]}
xb=lambda i,y:float(np.interp(y,[p[1] for p in BO[i]],[p[0] for p in BO[i]]))
def cancella(im,i,polis,pelle,lontano):
    a=np.array(im);rgb=a[...,:3].copy();h,w=a.shape[:2];m=Image.new('L',(w,h),0);d=ImageDraw.Draw(m)
    for P in polis:d.polygon([tuple(p) for p in P],fill=255)
    m=np.array(m)>0;c=rgb.astype(int);yy,xx=np.mgrid[:h,:w];col=(c[...,0]-c[...,2]>58)&(c[...,0]>98)&(c[...,0]<205);naso=(c[...,0]>222)&(c[...,1]<152)&(xx>440);occh=((col&((xx>424)&(xx<457)&(yy>197)|(xx>509)|(xx<327)))|naso)&(i==4)
    X=np.arange(w)[None,:]+.5;E=np.array([xb(i,y+.5) for y in range(h)])[:,None] if lontano else np.full((h,1),9999.)
    sx=np.clip(E-X+.5,0,1);pe=np.abs(c-pelle).max(-1)>14;D=lambda q,k:cv2.dilate(q.astype(np.uint8),np.ones((k,k),np.uint8))>0
    ms=D(m&pe&(sx>0),5)&~occh;Y0,X0=np.where(m);y0,y1,x0,x1=max(0,Y0.min()-30),Y0.max()+30,max(0,X0.min()-30),X0.max()+30;f=np.s_[y0:y1,x0:x1]
    # pelle a sinistra del bordo, capelli a destra: si ricostruiscono separati, poi si ricompone col bordo netto
    L_=rgb.copy();L_[f]=cv2.inpaint(rgb[f].copy(),(ms|(sx<1)|(D(sx<1,5))&m)[f].astype(np.uint8),5,cv2.INPAINT_TELEA);fuori=rgb
    if i==1 and not lontano:L_[ms&(yy<250)&(xx<440)]=np.array(pelle);L_[D(m&(xx<412)&(yy<251)&(yy>205),3)]=np.array(pelle)
    if lontano:
        cap=np.median(rgb[f][(X-E>14)[f] if (X-E>14).shape==(h,w) else slice(None)].reshape(-1,3),0);R_=rgb.copy();buio=np.abs(c-cap).max(-1)>13;mr=(D(m&buio&(sx<1),5)|(sx>0)|((X-E<2.5)&m))&~occh;R_[f]=cv2.inpaint(rgb[f].copy(),(mr|(sx>0))[f].astype(np.uint8),5,cv2.INPAINT_TELEA);nuovo=L_*sx[...,None]+R_*(1-sx[...,None])
    else:nuovo=L_.astype(float)
    zz=0;peso=cv2.GaussianBlur((D(m,3)).astype(np.float32),(0,0),.8);peso[occh]=0;peso=np.where(D(m,3),np.maximum(peso,0),0);peso[(peso>0)&~occh]=1
    a[...,:3]=np.where(peso[...,None]>0,nuovo,rgb).round().astype(np.uint8);return Image.fromarray(a)
def occhio2(g,i,k,st,polis=()):
    e=g[k];a,b,t,f=[np.float64(e[x]) for x in 'abtf'];lash=g['la'];near=k=='os';sop=g['so' if near else 'sd']
    def disegna(T):
        if st=='O':
            p0,p1,p2=[np.float64(x) for x in sop]
            if near and i==4:pass
            elif near:p0=p0+(0,2);p2=p2+(0,16);p1=(p0+p2)/2+(-4,-3);T.pennello(bz(p0,p1,p2),(3,10,8),g['br'])
            else:p0=p0+(2,13);x=xb(i,p0[1]-18)-3;p2=np.array([x,p0[1]-(x-p0[0])*.42]);p1=(p0+p2)/2+(3,-3);T.pennello(bz(p0,p1,p2),(8,9,4),g['br'])
        if near:
            c=(a+b)/2
            if st=='H':T.pennello(per(a+(3,4),(c[0],t[1]-1),b+(-1,6)),(4,8,8,4),lash)
            else:T.pennello(per(a,(c[0],max(f[1]-7,c[1]+7)),b),(2.5,6,6,3),lash);T.pennello([a,a+(-7,-2)],(3,1),lash)
        else:
            a1=a+(1,2);y=a1[1]-(b[0]-a1[0])*.42;x=xb(i,y)-2.5;b1=np.array([x,a1[1]-(x-a1[0])*.42]);c=(a1+b1)/2;T.pennello(per(a1,c+((1,10) if st!='H' else (-3,-11)),b1),(3,6,6,3) if st!='H' else (4,7,7,4),lash)
    def con(T):
        disegna(T)
        if i==4:  # gli occhiali tornano sopra
            t=np.linspace(0,2*np.pi,160)
            for cx,cy,rx,ry in ((376.7,240.3,47.3,50.4),(498.8,204.8,40.2,47.9)):
                R_=np.stack([cx+rx*np.cos(t),cy+ry*np.sin(t)],1);ok=np.array([any(cv2.pointPolygonTest(np.float32(P),(float(x),float(y)),True)>-4 for P in polis) and not (x<478 and y>214 and cx>450) for x,y in R_])
                for u in range(159):
                    if ok[u] and ok[u+1]:T.pennello(R_[u:u+2],(2.8,2.8),(158,110,56))
    return con
J={};S=Image.new('RGB',(2600,2240),(200,200,200));B={1:(200,130,660,440),2:(200,110,560,420),3:(180,110,570,430),4:(240,90,580,400)}
for i in G:
    g=G[i];im=Image.open(D+f'g{i}.png');A=np.array(im);cx,cy=(np.float64(g['m'][0])+(-8,-26)).astype(int);pelle=np.median(A[cy-6:cy+6,cx-6:cx+6,:3].reshape(-1,3),0);g['pelle']=pelle;Z={}
    for k,s in(('os','so'),('od','sd')):
        e=g[k];far=k=='od';ps=np.median(A[int(e['t'][1])-22:int(e['t'][1])-14,int(e['t'][0])-8:int(e['t'][0])+2,:3].reshape(-1,3),0)
        oc=np.vstack([per(e['a'],e['t'],e['b']),per(e['b'],e['f'],e['a'])]);oc=gonfia(oc,9 if far else 11);br=gonfia(bz(*g[s]),10)
        if i==4 and not far:br=br[br[:,0]>357]
        if i==2:br=gonfia(bz(*g[s]),15)
        
        if i==4 and far:oc=oc[oc[:,0]>459]
        T=np.vstack([oc,br]);x0,y0=(T.min(0)-8).astype(int);x1,y1=(T.max(0)+(14,8)).astype(int);x0+=(x1-x0)%2;ex=[[(378,246),(383,234),(390,224),(399,212),(410,203),(424,199),(434,222),(406,236),(386,248)],[(436,192),(484,190),(484,226),(440,232)]] if (i,s)==(1,'so') else []
        Z[k]=dict(box=(x0,y0,x1,y1),st=['C','O','H'],nu={'C':[oc],'H':[oc],'O':[oc]+([] if i==4 and not far else [br])+ex},ps=ps,far=far)
    m=np.vstack([per(g['m'][0],np.float64(g['m'][2])+(0,2),g['m'][1]),[np.float64(g['m'][1])+(-24,8)]]);pol=[gonfia(m,9)];w=g['m'][1][0]-g['m'][0][0];T=np.vstack(pol);Z['b']=dict(box=(int(T[:,0].min()-6),int(T[:,1].min()-8),int(T[:,0].max()+4),int(T[:,1].max()+w*.24)),st=['P','F'],pol=pol)
    if Z['os']['box'][2]>Z['od']['box'][0]:c=(Z['os']['box'][2]+Z['od']['box'][0])//2;b=list(Z['os']['box']);b[2]=c;Z['os']['box']=tuple(b);b=list(Z['od']['box']);b[0]=c;Z['od']['box']=tuple(b)
    cel=[];X=0;z_={}
    for k,z in Z.items():
        box=z['box'];w,h=box[2]-box[0],box[3]-box[1];z_[k]={'r':[int(v) for v in box],'s':{}}
        for st in ['A' if k!='b' else '0']+z['st']:
            if st in('A','0'):c=im.crop(box)
            elif k=='b':T=Tela(togli(im,z['pol'],pelle),box);bocca(g,st)(T);c=T.fine()
            else:T=Tela(cancella(im,i,z['nu'][st],z['ps'],z['far']),box);occhio2(g,i,k,st,z['nu'][st])(T);c=T.fine()
            cel.append((X,c,k,st));z_[k]['s'][st]=[X,0];X+=w
    H=max(c.height for _,c,_,_ in cel);At=Image.new('RGBA',(X,H))
    for x,c,_,_ in cel:At.paste(c,(x,0))
    At.save(D+f'a{i}.png');J[f'fid{i}']=dict(atl=f'fidv{i}',w=X,h=H,z=z_)
    for j,(eo,bo) in enumerate((('A','0'),('C','0'),('O','P'),('H','F'))):
        q=im.copy()
        for x,c,k,st in cel:
            if st==(bo if k=='b' else eo):q.paste(c,Z[k]['box'][:2],c)
        q=q.crop({1:(320,150,620,330),2:(230,130,530,310),3:(220,130,520,310),4:(300,100,600,300)}[i]);q=q.resize((640,int(q.height*640/q.width)),Image.LANCZOS);S.paste(q,(j*650,(i-1)*560))
json.dump(J,open('fid2.json','w'),default=int);S.save(W+'cat/z3.png');print({k:(v['w'],v['h']) for k,v in J.items()})
