# gli altri oggetti della fidanzata, stessa mano di oggetti3.py: forme piene, una luce da sinistra, un'ombra a destra
from playwright.sync_api import sync_playwright;from PIL import Image;import io,math,itertools;import numpy as np
W='/home/claude/sz/'
R=lambda x,y,w,h,r,c,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
P=lambda d,c,e='':f'<path d="{d}" fill="{c}" {e}/>'
L=lambda d,c,w,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
N='#17355f'
def aspirapolvere():
    h='M640 455C745 455 700 130 800 130C880 130 872 235 872 320'
    o=L(h,'#0f2747',58)+f'<path d="{h}" fill="none" stroke="#35608f" stroke-width="46" stroke-dasharray="15 11"/>'
    o+=L('M872 320V640','#cfd8df',30)+L('M864 330V630','#f3f6f8',8)+R(846,300,52,96,14,N)+P('M790 700C790 660 816 640 846 640H898C930 640 956 660 956 700Z','#d9533c')+R(784,690,178,26,10,N)
    B='M80 590C60 400 180 270 380 270C560 270 660 370 672 520V590C672 612 660 620 640 620H110C92 620 82 610 80 590Z'
    o+=P(B,'#d9533c')+f'<clipPath id="a"><path d="{B}"/></clipPath><g clip-path="url(#a)">'+P('M470 250C590 330 610 480 590 640H720V250Z','#b23f2d')+R(40,470,680,34,0,'#f3ead3')+R(40,575,680,60,0,N)+'</g>'
    o+=L('M150 450C168 382 226 330 300 314','#fff',20,'stroke-opacity=".5"')+R(610,418,56,76,16,N)
    o+=R(270,246,230,44,20,N)+C(470,392,34,'#f3ead3')+C(470,392,18,'#7fc07a')
    o+=C(215,600,108,N)+C(215,600,66,'#6f9fd0')+C(215,600,24,'#f3ead3')+C(560,646,58,N)+C(560,646,28,'#6f9fd0')
    return 980,724,o
def palla():
    o=P('M206 172L222 78C222 60 378 60 378 78L394 172Z','#d9a437')+P('M300 66C350 66 378 70 378 78L394 172H300Z','#b98325')+'<ellipse cx="300" cy="76" rx="78" ry="16" fill="#f3cd72"/>'
    for x in(236,268,300,332,364):o+=L(f'M{x} 104V164','#a87420',7)
    o+=C(300,440,280,'#d33f35')+'<clipPath id="p"><circle cx="300" cy="440" r="280"/></clipPath><g clip-path="url(#p)">'+P('M400 120C560 240 560 640 330 760H640V120Z','#a92c2c')
    o+=P('M0 372C180 448 420 448 600 372V512C420 588 180 588 0 512Z','#f6ead0')+P('M455 420C510 406 560 390 600 372V512C540 538 480 552 420 560C446 516 456 470 455 420Z','#ddcba6')
    for i in range(8):
        x=22+i*78;y=478+34*(1-((x-300)/300)**2);o+=P(f'M{x} {y-36}L{x+30} {y}L{x} {y+36}L{x-30} {y}Z','#3f8f4f')+C(x+39,y+4,8,'#d9a437')
    for i in range(6):
        x=60+i*96;d=52*(1-((x-300)/300)**2);o+=C(x,326+d,9,'#f3cd72')+C(x,600+d,9,'#f3cd72')
    return 600,730,o+'</g>'+L('M84 372C104 304 146 254 200 226','#fff',24,'stroke-opacity=".7"')+C(80,424,13,'#fff','opacity=".7"')
def bruco():
    K=[(100,566,78),(212,546,88),(334,532,94),(460,530,96),(582,516,96),(682,446,94),(728,336,92),(730,222,88),(722,120,80)];o=''
    for i,x in((0,78),(2,318),(2,372),(3,452),(3,506)):o+=R(x-22,590 if i else 604,48,72,22,'#2f7342')
    for i,(x,y) in enumerate(((800,440),(812,338),(806,236))):o+=L(f'M{x-26} {y}C{x+10} {y+4} {x+34} {y+18} {x+44} {y+40}','#d9633f',20)
    for i,(x,y,r) in enumerate(K):
        a,b=(('#86bf5a','#63a048'),('#6fae4e','#4f8f40'))[i%2];o+=f'<clipPath id="b{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'+C(x,y,r,b)+f'<g clip-path="url(#b{i})">'+C(x-14,y-20,r,a)+'</g>'
        if i<8:o+=C(x-6 if i<5 else x+18,y+18 if i<5 else y,17,'#f2c94c')+C(x-6 if i<5 else x+18,y+18 if i<5 else y,7,'#d9633f')
        n=(0,-1) if i<5 else (-.94,-.34)
        if i<8:
            u,v=x+n[0]*r*.97,y+n[1]*r*.97;q=(-n[1],n[0])
            for k in(-13,0,13):o+=L(f'M{u+q[0]*k:.0f} {v+q[1]*k:.0f}L{u+n[0]*30+q[0]*k*1.7:.0f} {v+n[1]*30+q[1]*k*1.7:.0f}','#2f7342',6)
    return 880,672,o
def lumaca():
    F='M20 640C70 610 150 590 230 575C400 545 560 560 620 470C660 410 640 270 660 150C666 96 794 96 800 150C818 330 826 470 790 560C764 622 720 640 660 640Z'
    o=P(F,'#e0b98a')+f'<clipPath id="l"><path d="{F}"/></clipPath><g clip-path="url(#l)">'+P('M0 612C300 606 560 624 700 588C770 520 770 300 750 90H900V700H0Z','#c4966a')+'</g>'
    for x,y in((690,250),(700,330),(690,410),(664,490),(610,560),(520,590)):o+=L(f'M{x} {y}l34 8','#b5835a',8)
    cx,cy=346,336;o+=C(cx,cy,246,'#c9683b')+f'<clipPath id="s"><circle cx="{cx}" cy="{cy}" r="246"/></clipPath><g clip-path="url(#s)">'+C(cx-46,cy-44,236,'#e08a4a')
    S=lambda k,w:' '.join(f'{"L" if i else "M"}{cx+ (240-k*t)*math.cos(t*1.0+.9):.1f} {cy+(240-k*t)*math.sin(t*1.0+.9):.1f}' for i,t in ((i,i*.06) for i in range(int(16.4/.06))))
    o+='</g>'
    # le strisce della chiocciola vera: vanno di traverso alla spira
    for i in range(46):
        t=.15+i*.27;r1=(240-14.2*t);r0=(240-14.2*(t+2*math.pi)) if t+2*math.pi<16.4 else 8;a=t+.9;rr=r1-(r1-max(r0,8))*.2;rq=r1-(r1-max(r0,8))*.55;w=max(3,11*(r1/240))
        o+=L(f'M{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}L{cx+rq*math.cos(a+.05):.1f} {cy+rq*math.sin(a+.05):.1f}','#f3cf8e' if i%2 else '#a84f2b',w,'opacity=".75"')
    o+=L(S(14.2,0),'#7d3a22',20)+L('M150 236C184 172 240 132 306 120','#fff',18,'stroke-opacity=".5"')
    return 840,660,o
def cactus():
    G,H,I='#4b9a5a','#2f7342','#8ccb7c'
    o=L('M330 560H190C140 560 128 530 128 490V400',H,112)+L('M330 460H470C520 460 532 430 532 390V310',H,104)
    o+=L('M318 548H190C140 548 120 520 120 482V396',G,92)+L('M330 448H466C512 448 522 420 522 382V306',G,84)
    B='M210 760V150C210 60 260 20 326 20S442 60 442 150V760Z';o+=P(B,G)+P('M372 32C420 52 442 90 442 150V760H372Z',H)
    for x in(256,308):o+=L(f'M{x} {120 if x<300 else 80}V740',I,9,'opacity=".7"')
    for x,y in((232,200),(282,160),(340,220),(282,300),(410,180),(232,380),(340,370),(400,320),(282,470),(400,520),(232,620),(340,590),(120,430),(108,520),(524,350),(500,430)):o+=L(f'M{x-13} {y-9}L{x+13} {y+9}M{x+13} {y-9}L{x-13} {y+9}','#f6ead0',6)
    for a in range(5):o+=f'<ellipse cx="120" cy="326" rx="20" ry="34" fill="#e8657a" transform="rotate({a*36-72} 120 362)"/>'
    o+=C(120,350,13,'#f2c94c')
    o+=P('M130 760H526L486 950C484 964 474 970 460 970H196C182 970 172 964 170 950Z','#d9633f')+P('M400 760H526L486 950C484 964 474 970 460 970H376Z','#b54a2d')+R(104,716,448,76,14,'#e8805a')+P('M420 716H538C546 716 552 722 552 730V778C552 786 546 792 538 792H420Z','#c9583a')
    return 640,980,o
def frigorifero():
    o=P('M40 60L100 16H560L500 84H40Z','#a9cfe0')+P('M480 74L560 16V920L500 966H480Z','#5f93b4')+R(40,60,460,906,18,'#8cbcd6')+P('M40 372H500V388H40Z','#4f7f9f')+L('M66 96V340','#fff',12,'stroke-opacity=".5"')+L('M66 420V640','#fff',12,'stroke-opacity=".5"')
    o+=R(424,180,28,150,14,'#f3ead3')+R(424,430,28,220,14,'#f3ead3')+R(436,180,16,150,8,'#d3c4a0')+R(436,430,16,220,8,'#d3c4a0')
    o+=R(130,460,130,160,6,'#fff6df','transform="rotate(-5 195 540)"')+L('M158 512l72 -6M160 544l72 -6M163 576l44 -4','#b9a98a',8)+C(192,464,16,'#d9533c')+P('M300 520c-30-26-10-54 12-38c22-16 42 12 12 38l-12 12Z','#d9533c')+R(110,170,84,60,8,'#f2c94c')+C(152,200,14,'#d9633f')+R(70,966,70,18,6,N)+R(400,966,70,18,6,N)
    return 576,986,o
def banana():
    B='M300 24L372 14C384 60 384 100 396 140C452 330 470 560 356 740C280 860 150 930 60 936C34 936 22 916 38 900C170 800 250 640 262 420C268 300 262 190 296 120C304 90 304 60 300 24Z'
    o=P(B,'#f2c94c')+f'<clipPath id="k"><path d="{B}"/></clipPath><g clip-path="url(#k)">'+P('M352 0C400 300 420 600 250 780C180 860 90 910 20 950H500V0Z','#dba632')+P('M280 0H400V70C370 84 330 88 290 82Z','#8a6a2c')+P('M0 860L84 888L70 960H0Z','#6d4f24')+'</g>'+L('M300 190C318 420 296 640 176 800','#fbe391',14)+L('M372 200C420 420 416 580 330 712','#b98325',8,'opacity=".7"')
    for x,y in((338,330),(350,470),(320,610),(290,540)):o+=f'<ellipse cx="{x}" cy="{y}" rx="7" ry="13" fill="#a87420" opacity=".7"/>'
    return 480,950,o
def water():
    o=R(60,56,200,380,18,'#dbe7ee')+P('M196 56H242C252 56 260 64 260 74V436H196Z','#aec4d1')+R(42,34,236,52,16,'#eef5f8')+R(200,34,78,52,16,'#bfd1db')+R(104,18,70,22,10,'#7d98a9')
    B='M196 420H716C722 540 660 620 560 664L584 776H262L276 670C214 620 196 540 196 420Z'
    o+=P(B,'#dbe7ee')+f'<clipPath id="w"><path d="{B}"/></clipPath><g clip-path="url(#w)">'+P('M620 400C620 540 560 620 470 660L486 790H760V400Z','#aec4d1')+R(180,420,560,26,0,'#9db5c4')+'</g>'
    o+=R(188,374,548,56,26,'#6f9fd0')+R(188,374,548,24,12,'#9cc3e6')+P('M206 380L150 90C146 66 176 58 188 80L262 380Z','#5a8abb')+R(236,764,372,30,12,'#bfd1db')+L('M250 480C256 540 280 590 316 620','#fff',16,'stroke-opacity=".8"')
    return 760,800,o
def pallone():
    f=(1+5**.5)/2;V=np.array([p for s in itertools.product((1,-1),repeat=2) for p in((0,s[0],s[1]*f),(s[0],s[1]*f,0),(s[1]*f,0,s[0]))],float);V/=np.linalg.norm(V[0]);V=np.unique(V.round(9),axis=0)
    def rot(a,b,c):
        X=lambda t:np.array([[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]]);Y=lambda t:np.array([[math.cos(t),0,math.sin(t)],[0,1,0],[-math.sin(t),0,math.cos(t)]]);Z=lambda t:np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]]);return Z(c)@Y(b)@X(a)
    V=V@rot(.35,.5,.2).T;c,r=300,288;E=min(np.linalg.norm(V[0]-v) for v in V[1:]);o=C(c,c,r,'#fffaf0')+f'<clipPath id="o"><circle cx="{c}" cy="{c}" r="{r}"/></clipPath><g clip-path="url(#o)">';S='';Q=''
    def arco(a,b,n=14):
        for t in np.linspace(0,1,n):p=a*(1-t)+b*t;yield p/np.linalg.norm(p)
    for v in V:
        W_=[u for u in V if abs(np.linalg.norm(u-v)-E)<1e-6];K=[(v*2+u)/3 for u in W_];e1=np.cross(v,[.3,.5,.81]);e1/=np.linalg.norm(e1);e2=np.cross(v,e1);K.sort(key=lambda p:math.atan2(p@e2,p@e1))
        pts=[p for i in range(5) for p in arco(K[i],K[(i+1)%5])]
        if v[2]>-.35:
            z=[p if p[2]>0 else np.r_[p[:2]/np.linalg.norm(p[:2])*1.01,0] for p in pts];Q+=P('M'+'L'.join(f'{c+p[0]*r:.1f} {c-p[1]*r:.1f}' for p in z)+'Z',N)
        for u in W_:
            if tuple(u)<tuple(v):continue
            A=[p for p in arco((v*2+u)/3,(u*2+v)/3) if p[2]>-.02]
            if len(A)>1:S+=L('M'+'L'.join(f'{c+p[0]*r:.1f} {c-p[1]*r:.1f}' for p in A),'#b9ab8c',8)
    o+=S+Q+f'<path d="M430 -20C560 140 560 460 330 600H640V-20Z" fill="{N}" opacity=".17"/></g>'+L('M70 230C92 160 140 104 200 78','#fff',22,'stroke-opacity=".9"')
    return 600,600,o+C(300,300,287,'none','stroke="#c9bb98" stroke-width="9"')
def cono():
    o=P('M40 700L110 640H600L672 700V730C672 744 664 750 650 750H62C48 750 40 744 40 730Z','#b8452a')+P('M40 700L110 640H600L672 700Z','#e8703f')
    B='M296 40C300 18 412 18 416 40L560 664C500 700 212 700 152 664Z';o+=P(B,'#e8703f')+f'<clipPath id="c"><path d="{B}"/></clipPath><g clip-path="url(#c)">'+P('M100 236C250 276 460 276 620 236V356C460 396 250 396 100 356Z','#fff8e8')+P('M100 460C250 506 460 506 620 460V572C460 618 250 618 100 572Z','#fff8e8')+f'<path d="M388 0L480 720H640V0Z" fill="#7a2a1c" opacity=".26"/></g>'+'<ellipse cx="356" cy="38" rx="60" ry="15" fill="#8f3420"/>'+L('M296 120L190 620','#fff',14,'stroke-opacity=".35"')
    return 712,756,o
def tostapane():
    o=R(110,560,90,44,12,N)+R(620,560,90,44,12,N)+R(60,90,700,490,96,'#5fa8a0')+P('M600 90H664C717 90 760 133 760 186V484C760 537 717 580 664 580H600C650 480 650 200 600 90Z','#42827c')
    o+='<ellipse cx="410" cy="112" rx="270" ry="42" fill="#cfd8df"/><ellipse cx="410" cy="110" rx="236" ry="26" fill="#17355f"/>'
    o+=R(60,440,700,30,0,'#f3ead3')+R(752,220,18,190,9,N)+R(748,250,64,44,16,'#d9533c')+C(250,330,62,'#f3ead3')+C(250,330,44,'#d9533c')+L('M250 330L276 300','#f3ead3',11)
    for i in range(5):o+=R(392+i*44,284,20,92,10,'#f3ead3','opacity=".85"')
    return 822,610,o+L('M104 400V210C104 170 130 140 166 136','#fff',18,'stroke-opacity=".45"')
def melanzana():
    B='M250 110C330 110 372 170 388 270C400 350 480 440 490 610C500 790 400 900 260 900S20 790 30 610C40 440 116 350 124 270C134 170 170 110 250 110Z'
    o=P(B,'#6b3a7d')+f'<clipPath id="m"><path d="{B}"/></clipPath><g clip-path="url(#m)">'+P('M330 90C370 330 430 460 420 640C410 780 340 870 250 910H540V90Z','#4d2660')+'</g>'+L('M116 480C76 570 78 670 116 750','#c79ad6',24,'opacity=".8"')+L('M142 420l12-24','#c79ad6',20,'opacity=".8"')
    o+=P('M206 14C230 4 280 4 304 14L312 96C372 104 410 140 424 210C388 190 356 196 336 256C312 206 280 204 254 262C230 204 196 206 172 256C154 196 122 190 88 210C102 140 142 104 198 96Z','#4b9a5a')+P('M262 8C280 8 294 10 304 14L312 96C372 104 410 140 424 210C388 190 356 196 336 256C330 236 316 224 300 222C300 150 290 70 262 8Z','#2f7342')
    return 520,910,o
def termosifone():
    o=L('M760 600H850V680','#b98325',26)+C(842,596,36,'#d9533c')+C(842,596,15,'#a83a28')
    o+=R(60,120,720,52,12,'#d3c4a0')+R(60,520,720,52,12,'#d3c4a0')
    for i in range(7):
        x=50+i*106;o+=R(x,60,94,560,46,'#f6ecd4')+f'<path d="M{x+56} 60h-8C{x+80} 66 {x+76} 610 {x+48} 620C{x+76} 620 {x+94} 600 {x+94} 574V106C{x+94} 80 {x+80} 62 {x+56} 60Z" fill="#d9caa6"/>'+R(x+38,150,16,380,8,'#cbb98f')+L(f'M{x+18} 120V540','#fff',9)
    for x in(76,712):o+=R(x,612,44,68,10,'#d9caa6')
    return 890,690,o
def carota():
    o=''
    for a,h,c in((-46,150,'#2f7342'),(46,150,'#2f7342'),(-26,190,'#4b9a5a'),(26,190,'#4b9a5a')):
        g=L(f'M0 0V{-h}',c,16)
        for k in range(4):y=-h*.35-k*h*.2;g+=f'<ellipse cx="-20" cy="{y}" rx="26" ry="13" transform="rotate(32 -20 {y})" fill="{c}"/><ellipse cx="20" cy="{y}" rx="26" ry="13" transform="rotate(-32 20 {y})" fill="{c}"/>'
        o+=f'<g transform="translate(230 214) rotate({a})">{g}</g>'
    B='M230 176C330 166 396 200 392 280C380 500 300 780 240 930C234 946 222 946 216 930C156 780 80 500 68 280C64 200 130 166 230 176Z'
    o+=P(B,'#e8803a')+f'<clipPath id="r"><path d="{B}"/></clipPath><g clip-path="url(#r)">'+P('M300 150C330 420 290 720 224 950H440V150Z','#c9612a')
    for x,y,w in((60,300,90),(300,370,100),(80,440,80),(270,520,80),(120,600,70),(230,690,70),(170,770,50)):o+=L(f'M{x} {y}q{w/2} 16 {w} 0','#a84f22',9,'opacity=".7"')
    return 460,944,o+'</g>'+L('M116 280C122 420 146 540 178 650','#fbb878',18,'opacity=".85"')
D={k:globals()[k]() for k in 'aspirapolvere palla bruco lumaca cactus frigorifero banana water pallone cono tostapane melanzana termosifone carota'.split()}
with sync_playwright() as p:
    b=p.chromium.launch();S=Image.new('RGB',(3000,2020),(255,250,240));x=y=0
    for n,(w,h,o) in D.items():
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>');im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(W+f'pub/i_{n}.webp',quality=92,alpha_quality=96,method=6)
        k=620/h;q=im.resize((int(w*k),620),Image.LANCZOS)
        if x+q.width>3000:x=0;y+=670
        S.paste(q,(x,y),q);x+=q.width+24
    b.close()
S.save(W+'cat/z2.png')
