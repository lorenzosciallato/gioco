# il losco a pezzi (cappello, busto, busta, guanti, braccio alla tesa), il parcheggio con la luce separata, e il gatto col cappello. Stessi disegni di losco.py
exec(open('losco.py').read().split("SV={'lo1'")[0])
i=mano.index('<g transform="translate(500 760)">')+len('<g transform="translate(500 760)">');j=mano.index(f'<path d="M-250,150');corpo_b=mano[i:j];g='<g transform="translate(500 760)">'
dita=lambda x,c:''.join(f'<rect x="{x}" y="{y}" width="92" height="38" rx="19" fill="{c}"/>' for y in (-8,32,72,112))
sx=g+f'<path d="M-330,190 C-300,70 -210,6 -150,10 L-140,190Z" fill="{N1}"/><path d="M-330,190 C-300,70 -210,6 -150,10 L-150,28 C-206,28 -286,84 -312,190Z" fill="{LU}" opacity=".8"/>'+dita(-176,N3)+'</g>'
dx=g+f'<path d="M330,190 C300,70 210,6 150,10 L140,190Z" fill="{N0}"/>'+dita(84,N3)+'</g>'
# il braccio che sale a toccare la tesa
br=f'<path d="M694,372 L800,352 L1000,900 H720Z" fill="{N1}"/><path d="M694,372 L720,367 L790,900 H720Z" fill="{N3}"/><path d="M676,350 L806,326 L818,384 L690,410Z" fill="{N0}"/><path d="M690,352 C684,300 700,262 742,254 C786,248 812,280 806,330Z" fill="{N3}"/>'+''.join(f'<rect x="{x}" y="{y}" width="40" height="86" rx="20" transform="rotate(-8 {x} {y})" fill="{c}"/>' for x,y,c in ((694,232,'#2b4470'),(732,224,N3),(770,222,'#2b4470')))
gatto=f'<path d="M330,404 C400,404 424,350 404,300 C396,276 366,282 372,306 C384,344 366,368 316,366Z" fill="{N1}"/>'\
 f'<path d="M210,150 C300,150 344,250 344,340 C344,396 320,410 210,410 C100,410 76,396 76,340 C76,250 120,150 210,150Z" fill="{N2}"/><path d="M210,150 C120,150 76,250 76,340 C76,386 92,402 140,408 C104,380 100,250 178,166Z" fill="{LU}" opacity=".85"/><path d="M210,150 C300,150 344,250 344,340 C344,396 320,410 240,410 C300,370 306,250 240,158Z" fill="{N1}"/>'\
 f'<path d="M160,410 q0,-44 26,-44 t26,44z M212,410 q0,-44 26,-44 t26,44z" fill="{N3}"/>'\
 f'<path d="M112,112 L98,14 L176,58Z M308,112 L322,14 L244,58Z" fill="{N2}"/><path d="M122,86 L114,40 L150,62Z M298,86 L306,40 L270,62Z" fill="#c9705f"/><ellipse cx="210" cy="128" rx="116" ry="92" fill="{N2}"/><path d="M210,36 C146,36 94,76 94,128 C94,160 114,188 142,204 C112,150 126,80 210,36Z" fill="{LU}" opacity=".85"/>'\
 f'<ellipse cx="164" cy="128" rx="26" ry="29" fill="#ffd34f"/><ellipse cx="256" cy="128" rx="26" ry="29" fill="#ffd34f"/><ellipse cx="166" cy="129" rx="8" ry="22" fill="{N0}"/><ellipse cx="258" cy="129" rx="8" ry="22" fill="{N0}"/><path d="M198,164 h24 l-12,14z" fill="#e0806c"/><path d="M210,178 q-10,14 -24,8 M210,178 q10,14 24,8" fill="none" stroke="{N0}" stroke-width="5" stroke-linecap="round"/><path d="M120,166 L62,158 M120,178 L66,188 M300,166 L358,158 M300,178 L354,188" stroke="#8fa3c4" stroke-width="4" stroke-linecap="round"/>'
chiusi=f'<ellipse cx="164" cy="128" rx="29" ry="32" fill="{N2}"/><ellipse cx="256" cy="128" rx="29" ry="32" fill="{N2}"/><path d="M142,130 q22,14 44,0 M234,130 q22,14 44,0" fill="none" stroke="#ffd34f" stroke-width="7" stroke-linecap="round"/>'
import random;random.seed(4)
st=''
for _ in range(26):
    x,y=random.randint(20,980),random.randint(20,430);r=random.choice((2,2,3))
    if x>330:st+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f7ecd0" opacity=".8"/>'
s=open('losco.py').read();k=s.index("fin=''");exec(s[k:s.index("SV['fond']=(fond")].replace('fond=f','fond=f',1))
cono=['<path d="M236,176 L20,1250 H700Z" fill="#ffd98a" opacity=".16"/>','<path d="M236,176 L130,1250 H540Z" fill="#ffd98a" opacity=".14"/>','<ellipse cx="330" cy="1010" rx="330" ry="80" fill="#ffd98a" opacity=".22"/>'];lamp='<path d="M178,168 h116 q-10,30 -58,30 t-58,-30z" fill="#ffe9b0"/>'
for c in cono:assert c in fond;fond=fond.replace(c,'')
assert lamp in fond;fond=fond.replace(lamp,lamp.replace('#ffe9b0','#5b6170'))
luce=''.join(cono)+lamp
SV={'lob':(corpo+nero+bavero,(0,250,1000,650)),'loc':(cap,(136,4,728,360)),'lou':(corpo_b.join([g,'</g>']),(320,510,360,390)),'los':(sx,(160,740,270,170)),'lod':(dx,(570,740,270,170)),'loz':(br,(660,210,340,690)),'log':(gatto,(50,0,380,416)),'loh':(gatto+chiusi,(50,0,380,416)),'lol':(luce,(0,150,720,1100)),'b_losco':(fond,(0,0,1000,1250))}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1010,'height':1260},device_scale_factor=1.3)
    for n,(x,(X,Y,W,H)) in SV.items():
        pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{X} {Y} {W} {H}">{x}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True);Image.open(n+'.png').save(P+('ib_losco' if n=='b_losco' else 'i_'+n)+'.webp',quality=94,method=6)
    b.close()
f=Image.open('b_losco.png').convert('RGBA');l=Image.new('RGBA',f.size);l.paste(Image.open('lol.png'),(0,195));f=Image.alpha_composite(f,l)
def comp(L,dy=390):
    T=f.copy()
    for n in L:
        q=Image.new('RGBA',f.size);X,Y=SV[n][1][:2];q.paste(Image.open(n+'.png'),(round(X*1.3),round((Y+300)*1.3)));T=Image.alpha_composite(T,q)
    return T
A=comp(['lob','loc','lou','los','lod']);B=comp(['lob','loc','loz']);D=f.copy();q=Image.new('RGBA',f.size);q.paste(Image.open('log.png'),(400,1000));D=Image.alpha_composite(D,q)
T=Image.new('RGB',(f.width*3,f.height))
for i,x in enumerate((A,B,D)):T.paste(x.convert('RGB'),(i*f.width,0))
T.resize((1950,812)).save('z.png')
