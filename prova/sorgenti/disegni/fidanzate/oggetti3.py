# gli oggetti in cui si trasforma la fidanzata, disegnati puliti. Il collo si attacca in alto al centro (vedi ZLOMA nel gioco)
from playwright.sync_api import sync_playwright;from PIL import Image;import io,math
W='/home/claude/sz/'
def lombrico():
    # il corpo e' un tubo a esse: si segue la curva e si cambia tinta a ogni anello
    P=[];import numpy as np
    def b(a,c1,c2,d,n=60):
        for i in range(n):
            t=i/n;P.append(tuple((1-t)**3*a[k]+3*(1-t)**2*t*c1[k]+3*(1-t)*t*t*c2[k]+t**3*d[k] for k in(0,1)))
    b((330,30),(330,200),(300,270),(210,300));b((210,300),(60,350),(50,560),(230,580));b((230,580),(400,600),(560,600),(570,740));b((570,740),(580,900),(420,900),(150,900))
    P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=19;o='';r=62
    w=lambda s:r*(1-.0*s)
    q=np.linspace(0,d[-1],400);X=np.interp(q,d,P[:,0]);Y=np.interp(q,d,P[:,1])
    pts=' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(X,Y));o+=f'<polyline points="{pts}" fill="none" stroke="#d9633f" stroke-width="{2*r}" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=f'<g clip-path="none"><polyline points="{pts}" fill="none" stroke="#ea8259" stroke-width="{2*r}" stroke-linecap="butt" stroke-linejoin="round" stroke-dasharray="46 40"/></g>'
    k=6;c1=(X[0],Y[0]);
    # la cintura piu' chiara, come i lombrichi veri
    i0,i1=70,104;p2=' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(X[i0:i1],Y[i0:i1]));o+=f'<polyline points="{p2}" fill="none" stroke="#f4b08d" stroke-width="{2*r+16}" stroke-linecap="butt" stroke-linejoin="round"/>'
    p3=' '.join(f'{x-20:.1f},{y-16:.1f}' for x,y in zip(X[8:330],Y[8:330]));o+=f'<polyline points="{p3}" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
    return 660,980,o
def scatola():
    return 940,760,'''<path d="M170 150L470 70L770 150L470 240Z" fill="#8f5a24"/><path d="M170 150L470 240V750L170 650Z" fill="#e3a53d"/><path d="M770 150L470 240V750L770 650Z" fill="#c98a31"/>
<path d="M170 150L470 240L330 330L20 225Z" fill="#efb857"/><path d="M770 150L470 240L620 330L920 225Z" fill="#dc9c3a"/><path d="M170 150L470 240V262L170 172Z" fill="#b87a2a" opacity=".55"/>
<path d="M285 184L352 204V330L318 306L285 312Z" fill="#f6e6c2" opacity=".0"/><g transform="translate(250 520) skewY(17)"><path d="M0 0h120v78H0Z" fill="none" stroke="#a3691f" stroke-width="9"/><path d="M34 60V24M20 38l14-16 14 16M86 60V24M72 38l14-16 14 16" fill="none" stroke="#a3691f" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>'''
def lavatrice():
    return 640,820,'''<path d="M40 70L110 20H610L560 70Z" fill="#dcc39b"/><path d="M560 70L610 20V760L560 810Z" fill="#cdb087"/><rect x="40" y="70" width="520" height="740" rx="14" fill="#f3ead3"/><rect x="40" y="70" width="520" height="130" rx="14" fill="#e6d8b8"/>
<circle cx="110" cy="135" r="32" fill="#6f9fd0"/><path d="M110 135V108" stroke="#f3ead3" stroke-width="9" stroke-linecap="round"/><circle cx="198" cy="135" r="32" fill="#6f9fd0"/><path d="M198 135l20-18" stroke="#f3ead3" stroke-width="9" stroke-linecap="round"/><rect x="380" y="103" width="140" height="64" rx="8" fill="#17355f"/><path d="M402 135h50M470 135h28" stroke="#7fe08a" stroke-width="9" stroke-linecap="round"/>
<circle cx="300" cy="480" r="212" fill="#6f9fd0"/><circle cx="300" cy="480" r="160" fill="#17355f"/><path d="M140 500C190 450 240 540 300 500S410 460 460 500A160 160 0 0 1 140 500Z" fill="#4f86bd"/><path d="M150 540C210 500 250 570 310 540S400 510 450 540A160 160 0 0 1 150 540Z" fill="#8fbce4" opacity=".8"/><circle cx="240" cy="450" r="16" fill="#cfe4f6"/><circle cx="352" cy="430" r="11" fill="#cfe4f6"/><circle cx="318" cy="400" r="7" fill="#cfe4f6"/>
<path d="M176 392A150 150 0 0 1 262 334" stroke="#fff" stroke-opacity=".75" stroke-width="20" fill="none" stroke-linecap="round"/><rect x="488" y="452" width="30" height="66" rx="10" fill="#f3ead3"/><rect x="70" y="742" width="120" height="34" rx="7" fill="#dccbaa"/>'''
def cetriolo():
    o='''<path d="M60 90C60 40 110 14 180 14S300 40 300 90C318 300 320 560 296 760C284 860 240 930 180 930S76 860 64 760C40 560 42 300 60 90Z" fill="#3f8f4f"/><path d="M212 16C290 26 300 60 300 90C318 300 320 560 296 760C284 860 240 930 180 930C236 800 262 620 262 420C262 250 246 110 212 16Z" fill="#2f7342"/><path d="M112 120C100 320 104 560 124 760" stroke="#7bbf6a" stroke-width="16" fill="none" stroke-linecap="round" opacity=".75"/><path d="M182 110C178 330 180 600 184 830" stroke="#5aa85c" stroke-width="13" fill="none" stroke-linecap="round" opacity=".7"/>'''
    for x,y in((92,210),(150,300),(222,240),(80,430),(206,410),(142,520),(232,580),(92,640),(170,700),(238,740),(124,830),(200,860),(266,350),(262,480)):o+=f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#a9d68a"/><ellipse cx="{x}" cy="{y+3}" rx="11" ry="6" fill="#2a6a3c" opacity=".45"/>'
    return 360,944,o
def nuvola():  # la nuvoletta: un contorno solo di gobbe tonde, con l'ombra sotto e la luce sopra. Tutta vettoriale
    B=[(250,330,150),(430,215,175),(660,190,185),(860,270,165),(960,440,150),(850,600,160),(640,665,165),(410,650,165),(230,540,150),(560,430,260)]
    f=lambda c,dx,dy,k:''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="{r+k}" fill="{c}"/>' for x,y,r in B)
    return 1160,880,f('#17355f',0,14,6).replace('fill="#17355f"','fill="#17355f" ').join(['<g opacity=".16">','</g>'])+f('#ddd3bb',0,0,0)+'<g clip-path="url(#n)">'+f('#fffaf0',-8,-20,-2)+'</g><defs><clipPath id="n">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in B)+'</clipPath></defs>'
def goccia():return 240,240,'<circle cx="120" cy="128" r="104" fill="#17355f" opacity=".16"/><circle cx="120" cy="118" r="100" fill="#ddd3bb"/><circle cx="116" cy="110" r="91" fill="#fffaf0"/>'
def cuore():return 300,280,'<path d="M150 268C60 196 14 146 14 88C14 44 46 14 84 14C112 14 136 28 150 54C164 28 188 14 216 14C254 14 286 44 286 88C286 146 240 196 150 268Z" fill="#d94f3a"/><path d="M58 92C58 70 72 56 92 54" stroke="#ff9d86" stroke-width="18" fill="none" stroke-linecap="round"/>'
D={'nuvola':nuvola(),'goccia':goccia(),'cuoricino':cuore(),'lombrico':lombrico(),'scatola':scatola(),'lavatrice':lavatrice(),'cetriolo':cetriolo()}
with sync_playwright() as p:
    b=p.chromium.launch();S=Image.new('RGB',(4600,1000),(226,214,180));x=0
    for n,(w,h,o) in D.items():
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>');im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(W+f'pub/i_{n}.webp',quality=92,alpha_quality=96,method=6);S.paste(im,(x,0),im);x+=w+20
    b.close()
S.save(W+'cat/z2.png')
