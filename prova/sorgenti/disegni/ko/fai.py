import glob,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
D='/tmp/claude-chrome-screenshots-lKpsYR/';P='/home/claude/sz/pub/'
g=lambda n:np.asarray(Image.open(glob.glob(D+'*-%d.png'%n)[0]).convert('RGB'))
tt=lambda n:np.concatenate([g(n),g(n+1)]).astype(np.float32)
M=np.array([255,0,255],np.float32);PEL=np.array([255,174,145.])
Y,X=np.mgrid[:1434,:1434]
def pelle(A,box):   # il viso esce rosato: lo riporto alla pelle delle mani
    x0,x1,y0,y1=box;m=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);r,gg,b=A[...,0],A[...,1],A[...,2];s=m&(r>235)&(gg>128)&(gg<186)&(b>112)&(b<176);med=np.median(A[s],0);A[s]=np.clip(A[s]+(PEL-med)*np.clip(1-np.abs(A[s]-med).max(1)/60,0,1)[:,None],0,255);print('pelle',med,s.sum());return A
B=tt(75);W=tt(80);DO=tt(82);AG=tt(84)
# nuca pulita: la riga che sembrava una bocca
q=(X>715)&(X<822)&(Y>428)&(Y<472);B[q]=np.median(B[(X>650)&(X<700)&(Y>400)&(Y<440)],0)
def mus(A):return (A[...,0]-A[...,2]>85)&(A[...,1]>85)&(A[...,1]<190)&(A[...,0]<235)
# e' pelato: via i capelli dietro l'orecchio nella testa girata, resta pelle liscia; la ciocca sulla spalla torna casacca
navy=lambda A:(A[...,2]>A[...,0]+25)&(A[...,0]<70)
hx=nd.binary_dilation(mus(W)&(X>778)&(X<935)&(Y>262)&(Y<575),iterations=5)&(X>776)&(X<935)&~navy(W)
ore=nd.binary_erosion((W[...,0]>225)&(W[...,1]>120)&(X>800)&(X<868)&(Y>355)&(Y<446)&~mus(W),iterations=3);ore=nd.binary_dilation(ore,iterations=2);hx&=~ore
cr=((X-742)/132.)**2+((Y-372)/150.)**2<1      # il cranio
med=np.median(W[(X>720)&(X<780)&(Y>400)&(Y<440)&(W[...,0]>235)],0)
b_teal=(DO[...,1]>DO[...,0]+20)&(DO[...,1]>90)
W[hx&cr&~b_teal]=med;W[hx&b_teal]=DO[hx&b_teal];W[hx&~cr&~b_teal]=M
ci=(X>800)&(X<940)&(Y>470)&(Y<566)&b_teal;W[ci]=DO[ci]
fu=(X>868)&(X<940)&(Y>262)&(Y<520)&~cr&~b_teal&~navy(W);W[fu]=M
# il dischetto sulla fronte spunta anche mentre sale
k=(X>638)&(X<742)&(Y>205)&(Y<262)&(np.abs(B-DO).max(2)>30)&(DO[...,1]<60);DO[k]=B[k]
# camminando: lo stesso identico disegno dell'occhiolino, con la nuca al posto del viso
B=W.copy();te=(X>550)&(X<940)&(Y<507)&~((X<566)&(Y>498));te&=(Y<470)|(X>565);B[te]=DO[te]
# il gradino grigio se ne va: sale sul paraurti del furgone
r,gg,b=DO[...,0],DO[...,1],DO[...,2];gr=(np.abs(r-gg)<14)&(np.abs(gg-b)<16)&(r>55)&(r<150)&(Y>1150)&(X<730);DO[nd.binary_dilation(gr,iterations=2)&(Y>1150)&(X<730)&~((r<45)&(gg<55))]=M
box=(560,930,215,520)
for A in (B,W,DO):pelle(A,box)
def taglia(A,n,bx,h,E=2,q=92):
    r,gg,b=A[...,0],A[...,1],A[...,2]
    omb=(gg<48)&(np.abs(r-b)<45)&(r>95);A=A.copy();A[omb]=M
    mg=np.minimum(A[...,0],A[...,2])-A[...,1];bg=mg>200;fg=mg<60
    core=nd.binary_erosion(fg,iterations=E,border_value=1)&~nd.binary_dilation(bg,iterations=E+1);ix=nd.distance_transform_edt(~core,return_indices=True)[1];F=A[ix[0],ix[1]];v=F-M;al=np.clip(((A-M)*v).sum(2)/np.maximum((v*v).sum(2),1),0,1);al=np.clip((al-.1)/.8,0,1);al[core]=1;al[bg&~nd.binary_dilation(fg,iterations=2)]=0
    lb,m=nd.label(al>.3);gz=np.bincount(lb.ravel());al[(gz<500)[lb]&(lb>0)]=0
    C=np.where((core&~nd.binary_dilation(bg,iterations=E+3))[...,None],A,F);x0,x1,y0,y1=bx;R=np.dstack([C,al*255])[y0:y1,x0:x1];pm=R.copy();pm[...,:3]*=pm[...,3:]/255;w=round((x1-x0)*h/(y1-y0));ch=np.dstack([np.asarray(Image.fromarray(pm[...,i].astype(np.float32),'F').resize((w,h),Image.LANCZOS)) for i in range(4)]);a=np.clip(ch[...,3:],0,255);o=np.dstack([np.clip(ch[...,:3]/np.maximum(a/255,1e-3),0,255),a]).round().astype(np.uint8);o[o[...,3]==0]=0;im=Image.fromarray(o,'RGBA');im.save(n+'.png');im.save(P+'i_%s.webp'%n,quality=q,method=6);print(n,im.size)
# stessa cornice per tutti: si scambiano senza saltare. Piedi a 1270
bx=(36,1406,140,1276);H=900
for A,n in ((B,'ks1'),(W,'ks2'),(DO,'ks3'),(AG,'ks4')):taglia(A,n,bx,H)
# ---------- il furgone: uno solo, con le sue porte
V=tt(69);corpo=V[320,720].copy() if 0 else np.median(V[305:340,500:900].reshape(-1,3),0)
F=V.copy();F[(X<322)&(Y<1010)]=M;F[(X>1112)&(Y<1010)]=M
for a,c in ((322,389),(1045,1113)):
    m=(X>=a)&(X<c)&(Y>=344)&(Y<1033);F[m]=corpo
taglia(F,'kv',(280,1154,180,1250),900,3)
S=V.copy();S[(X>372)|(Y>1002)]=M;taglia(S,'kvl',(80,372,320,1004),560,3)
S=V.copy();S[(X<1062)|(Y>1002)]=M;taglia(S,'kvr',(1062,1354,320,1004),560,3)
# le ante chiuse, prese dall'altro disegno: vetro bucato, sbarre davanti
def anta(n,sp):
    w,h,q=328,645,4;im=Image.new('RGBA',(w*q,h*q),(44,80,120,255));d=ImageDraw.Draw(im);R=lambda a,c,r=0:d.rounded_rectangle([v*q for v in a],radius=r*q,fill=c)
    R((0,345,w,435),(171,217,241,255));x0=46;R((x0-9,45,x0+236+9,45+226+9),(28,60,88,255),24);R((x0,54,x0+236,271),(0,0,0,0),16)
    for i in range(3):R((x0+42+i*64,50,x0+42+i*64+24,275),(169,181,184,255))
    R((w-5,0,w,h) if sp<0 else (0,0,5,h),(23,45,72,255));R((w-34,455,w-20,515) if sp<0 else (20,455,34,515),(23,45,72,255),7)
    a=np.asarray(im).astype(np.float32);pm=a.copy();pm[...,:3]*=pm[...,3:]/255;z=np.dstack([np.asarray(Image.fromarray(pm[...,i]).resize((w,h),Image.BOX)) for i in range(4)]);z[...,:3]/=np.maximum(z[...,3:]/255,1e-3);i=Image.fromarray(z.round().clip(0,255).astype(np.uint8),'RGBA');i.save(n+'.png');i.save(P+'i_%s.webp'%n,quality=94,method=6)
anta('kal',-1);anta('kar',1)
# ---------- la strada: va dritta in fondo, tutto sulla stessa prospettiva (orizzonte 697)
Q=1.62;s=2;im=Image.new('RGB',(round(1000*Q*s),round(1250*Q*s)),'#163a66');d=ImageDraw.Draw(im);p=lambda L:[(x*Q*s,y*Q*s) for x,y in L];pol=lambda L,c:d.polygon(p(L),fill=c)
cielo=Image.fromarray(np.concatenate([g(77),g(78)])).crop((0,0,1434,772));cn=np.asarray(cielo).astype(int);sf=tuple(int(v) for v in np.median(cn[:60].reshape(-1,3),0));d.rectangle([0,0,im.width,im.height],fill=sf)
ca=np.asarray(cielo).copy();ca[400:]=np.where((np.arange(1434)[None,:,None]>1120)&(np.arange(1434)[None,:,None]<1280),ca[400:],np.array(sf));ca[715:,:]=sf;cc=Image.fromarray(ca.astype(np.uint8)).resize((im.width,round(772/1434*im.width)),Image.LANCZOS);im.paste(cc,(0,0));d=ImageDraw.Draw(im)
scu='#11223a';d.rectangle(p([(837,380),(845,700)]),fill=scu);cc=cc.crop((round(770*Q*s),round(290*Q*s),round(900*Q*s),round(376*Q*s)));im.paste(cc,(round(770*Q*s),round(290*Q*s)))
# case basse e alberi lontani, in fondo
pol([(0,700),(0,592),(120,592),(120,570),(230,570),(230,604),(330,604),(330,622),(470,622),(470,634),(560,634),(560,616),(680,616),(680,596),(800,596),(800,574),(910,574),(910,600),(1000,600),(1000,700)],scu)
d.rectangle(p([(0,697),(1000,1250)]),fill='#8a9fb4')                       # marciapiede
b=lambda y,k:(500-k*(y-697)-18,y);bb=lambda y,k:(500+k*(y-697)+18,y)
pol([b(700,1.12),bb(700,1.12),bb(1250,1.12),b(1250,1.12)],'#5f7a92');pol([b(700,1.05),bb(700,1.05),bb(1250,1.05),b(1250,1.05)],'#a2b3c4')
yy=712.
while yy<1250:
    y2=697+(yy-697)*1.42;w1,w2=.028*(yy-697),.028*(y2-697);pol([(500-w1,yy),(500+w1,yy),(500+w2,y2),(500-w2,y2)],'#efe4c4');yy=697+(y2-697)*1.42
# i due muretti, alti poco piu' di una persona
def muro(f):
    m=lambda x:500+f*(x-500);base=lambda x:697+(470-x)*.62+14;alto=lambda x:base(x)-1.72*(base(x)-697)
    pol([(m(-20),alto(-20)),(m(440),alto(440)),(m(440),base(440)),(m(-20),base(-20))],'#efe2be');k=lambda x:(base(x)-697)*.13
    pol([(m(-20),alto(-20)-k(-20)),(m(440),alto(440)-k(440)),(m(440),alto(440)),(m(-20),alto(-20))],'#d8c596')
    return m,base,alto
muro(1);m,base,alto=muro(-1)
pol([(m(150),alto(150)+8),(m(262),alto(262)+5),(m(262),base(262)),(m(150),base(150))],'#3f9a99');pol([(m(203),alto(203)+6),(m(209),alto(209)+6),(m(209),base(209)),(m(203),base(203))],'#2a7675')
# il lampione, sul marciapiede a sinistra
c1,c2='#c0952c','#ffcb57';x,y=196,905;d.rounded_rectangle(p([(x-9,350),(x+9,y)]),radius=9*Q*s,fill=c1);d.rounded_rectangle(p([(x-17,y-120),(x+17,y)]),radius=12*Q*s,fill=c1);d.rounded_rectangle(p([(x-9,342),(x+118,364)]),radius=11*Q*s,fill=c1);d.pieslice(p([(x+52,344),(x+112,386)]),0,180,fill=c2)
im=im.resize((1620,2025),Image.LANCZOS);im.save(P+'ib_strada.webp',quality=92,method=6);im.save('strada.png')
