# l'icona dell'app: la Z e il pallone del logo, ridisegnati a tracciati
import math
from playwright.sync_api import sync_playwright
N='#0c2442';O='#d65f39';C='#f7f3e3'
Z='M98.2 0L244.8 50.5L227.6 104L118 189L212.8 211.8L191.8 285.8L1 244L21.8 169L118.2 90.5L46 69L52 46.8Q82 36 98.2 0Z'
Zi='M80 -6L244.8 50.5L227.6 104L118 189L212.8 211.8L191.8 285.8L1 244L21.8 169L118.2 90.5L46 69L62 2Z'
B=[[(21.2,114.2),(119.5,153.8),(122.8,124.2)],[(80,48),(28,91.2),(62.2,98.2),(44.8,106.5),(94.2,99.8),(53.8,85.2)],[(17.8,23),(.8,20.8),(0,69.5)],[(76.5,11.8),(47.2,0),(7.2,92.5)]]
hx=lambda x,y,r:'M'+'L'.join('%.2f %.2f'%(x+r*math.cos(i*math.pi/3),y+r*math.sin(i*math.pi/3)) for i in range(6))+'Z'
def palla(cx,cy,R):
    k=R/71;p=''
    for i in range(6):
        a=math.pi/6+i*math.pi/3;p+='<path d="%s" fill="%s"/>'%(hx(41.2*math.cos(a),41.2*math.sin(a),22.6),C)+'<path d="%s" fill="%s"/>'%(hx(82.4*math.cos(a),82.4*math.sin(a),22.6),C)
    return '<g transform="translate(%g %g) scale(%g) rotate(-8)"><circle r="71" fill="%s"/><g clip-path="url(#pc)">%s</g></g>'%(cx,cy,k,N,p)
def icona(sf,stacco,scoppio,riga=None,lato=None):
    # piu' grande e piu' semplice del logo: a 48 punti si devono leggere una Z e un pallone
    z='<g transform="translate(150 158) scale(1.12)">%s<path d="%s" fill="%s"/></g>'%('<path d="%s" fill="%s" transform="translate(9 11)"/>'%(Zi,lato) if lato else '',Zi,O)
    x,y,R=182,170,92
    raggi=''.join('<path d="M%sZ" fill="%s"/>'%('L'.join('%.1f %.1f'%(x+r*math.cos(math.radians(a)),y+r*math.sin(math.radians(a))) for a,r in q),scoppio) for q in ([(-72,112),(-79,158),(-68,160)],[(-46,112),(-53,182),(-38,176)],[(-20,114),(-25,164),(-13,160)]))
    r='<circle cx="256" cy="600" r="300" fill="none" stroke="%s" stroke-width="15"/>'%riga if riga else ''
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><clipPath id="pc"><circle r="64"/></clipPath></defs><rect width="512" height="512" fill="%s"/>%s%s%s<circle cx="%d" cy="%d" r="%d" fill="%s"/>%s</svg>'%(sf,r,z,raggi,x,y,R+11,stacco,palla(x,y,R))
T={'verde':icona('#4e8a4c','#4e8a4c',C,'#6fa268','#a8431f'),'crema':icona('#f3e6c4','#f3e6c4',O,None,N),'blu':icona(N,C,'#f5b141',None,'#8f3a1c')}
def salva():
    v=T['verde'];t=v.replace('<path d="M'+'','<path d="M',1)
    # per il cerchio di Android tutto sta un po' piu' in dentro, il campo resta fino al bordo
    a,b=v.index('<g transform="translate(150 158)'),v.rindex('</svg>');dentro=v[:a]+'<g transform="translate(256 256) scale(.84) translate(-262 -250)">'+v[a:b]+'</g></svg>'
    with sync_playwright() as p:
        b=p.chromium.launch()
        for nome,svg,n in (('icona-192',v,192),('icona-512',v,512),('icona-tonda-512',dentro,512),('icona-180',v,180)):
            g=b.new_page(viewport={'width':n,'height':n});g.set_content('<body style="margin:0"><style>svg{display:block;width:100vw;height:100vh}</style>'+svg);g.screenshot(path='app/'+nome+'.png');g.close()
        b.close()
if __name__=='__main__':salva()
