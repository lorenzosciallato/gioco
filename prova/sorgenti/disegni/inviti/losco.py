# il losco: solo dal busto in su, faccia mai visibile. Sfondo: parcheggio di notte sotto un lampione
from playwright.sync_api import sync_playwright
from PIL import Image
P='/home/claude/sz/pub/'
N0,N1,N2,N3,LU='#070d18','#0f1a2c','#17263d','#22375a','#ffd98a'
# cornice 1000x900, taglio in basso a 900
corpo=f'<path d="M40,900 C46,700 120,566 300,520 L700,520 C880,566 954,700 960,900Z" fill="{N2}"/><path d="M700,520 C880,566 954,700 960,900 H760 C770,740 740,600 640,520Z" fill="{N1}"/>'\
 f'<path d="M300,520 C130,562 54,700 40,900 H70 C80,706 150,584 318,540Z" fill="{LU}" opacity=".85"/>'\
 f'<path d="M300,520 L330,560 L500,700 L670,560 L700,520 L660,640 L560,900 H440 L340,640Z" fill="{N1}"/><path d="M500,660 L548,900 H500Z" fill="{N0}"/><circle cx="448" cy="820" r="15" fill="{N3}"/><circle cx="596" cy="820" r="15" fill="{N3}"/>'
nero=f'<path d="M330,300 C330,520 400,640 500,640 C600,640 670,520 670,300Z" fill="{N0}"/>'
bavero=f'<path d="M300,540 L262,300 Q300,330 352,352 Q372,500 500,650 L430,760Z" fill="{N3}"/><path d="M262,300 Q300,330 352,352 L346,372 Q300,348 266,326Z" fill="{LU}" opacity=".9"/><path d="M262,300 L300,540 L330,590 L316,470Z" fill="{LU}" opacity=".5"/><path d="M700,540 L738,300 Q700,330 648,352 Q628,500 500,650 L570,760Z" fill="{N2}"/><path d="M738,300 Q700,330 648,352 L654,372 Q700,348 734,326Z" fill="{N3}"/>'
cap=f'<path d="M150,262 C190,190 330,214 500,214 C670,214 810,190 850,262 C880,330 700,356 500,356 C300,356 120,330 150,262Z" fill="{N1}"/><path d="M150,262 C190,190 330,214 500,214 C400,222 240,230 170,300 Q140,286 150,262Z" fill="{LU}"/><path d="M300,236 C296,90 330,14 410,18 Q460,22 500,50 Q540,22 590,18 C670,14 704,90 700,236 Q500,292 300,236Z" fill="{N3}"/><path d="M590,18 C670,14 704,90 700,236 Q640,256 560,262 C600,180 610,90 590,18Z" fill="{N2}"/><path d="M300,236 C296,90 330,14 410,18 C350,40 330,110 328,244Z" fill="{LU}" opacity=".95"/><path d="M299,186 Q500,240 701,186 L700,240 Q500,296 300,240Z" fill="{N0}"/>'
# mano guantata con la busta piena di banconote
mano='<g transform="translate(500 760)">'+''.join(f'<g transform="rotate({r} 0 60) translate({x} {y})"><rect x="-88" y="-150" width="176" height="150" rx="8" fill="#8cc5df"/><rect x="-74" y="-136" width="148" height="122" rx="6" fill="none" stroke="#5a9dbd" stroke-width="7"/><circle cx="0" cy="-84" r="30" fill="#5a9dbd"/></g>' for r,x,y in ((-11,-24,-54),(8,26,-60),(-1,0,-72)))+f'<path d="M-150,-90 H150 L142,130 H-142Z" fill="#f6e3c2"/><path d="M-150,-90 L0,34 L150,-90 L150,-78 L0,58 L-150,-78Z" fill="#dcc096"/><path d="M96,-90 H150 L142,130 H110Z" fill="#e8d0a6"/>'\
 f'<path d="M-250,150 C-240,60 -196,16 -150,10 L-150,140Z" fill="{N1}"/><path d="M250,150 C240,60 196,16 150,10 L150,140Z" fill="{N0}"/>'+''.join(f'<rect x="-176" y="{y}" width="92" height="38" rx="19" fill="{N3}"/><rect x="84" y="{y}" width="92" height="38" rx="19" fill="{N1}"/>' for y in (-8,32,72,112))+'</g>'
SV={'lo1':(corpo+nero+bavero+cap,(0,0,1000,900)),'lom':(mano,(220,540,560,360))}
# fondale 1000x1250
import random;random.seed(4)
st=''.join(f'<circle cx="{random.randint(20,980)}" cy="{random.randint(20,430)}" r="{random.choice((2,2,3))}" fill="#f7ecd0" opacity=".8"/>' for _ in range(16))
fin=''.join(f'<rect x="{x}" y="{y}" width="30" height="40" fill="#e9b44c"/>' for x,y in ((96,500),(150,560),(822,480),(930,560),(770,590)))
fond=f'<rect width="1000" height="1250" fill="#132748"/>{st}<path d="M0,470 h210 v-60 h96 v110 h150 v700 H0Z" fill="#0e1d38"/><path d="M1000,440 h-250 v90 h-120 v90 h-180 v630 h550Z" fill="#0e1d38"/>{fin}'\
 f'<rect y="760" width="1000" height="490" fill="#1c2f4d"/><rect y="760" width="1000" height="16" fill="#26406a"/><path d="M236,176 L20,1250 H700Z" fill="#ffd98a" opacity=".16"/><path d="M236,176 L130,1250 H540Z" fill="#ffd98a" opacity=".14"/><ellipse cx="330" cy="1010" rx="330" ry="80" fill="#ffd98a" opacity=".22"/>'\
 f'<path d="M560,800 l60,450 h22 l-52,-450z M740,800 l190,450 h26 l-184,-450z" fill="#e9e2cf" opacity=".5"/>'\
 f'<rect x="60" y="150" width="20" height="640" fill="#0a1424"/><path d="M70,160 Q80,110 150,110 H236 v20 H152 Q96,132 82,170Z" fill="#0a1424"/><path d="M190,118 h92 l18,52 h-128z" fill="#0a1424"/><path d="M178,168 h116 q-10,30 -58,30 t-58,-30z" fill="#ffe9b0"/>'\
 f'<g transform="translate(680 690)"><path d="M0,120 q6,-40 60,-46 q36,-64 90,-64 h70 q56,0 90,64 q50,8 54,46 v26 h-364z" fill="#0c182b"/><path d="M84,74 q26,-44 66,-44 h32 v44z M194,30 h24 q36,0 62,44 h-86z" fill="#1d3355"/><circle cx="76" cy="146" r="34" fill="#070d18"/><circle cx="288" cy="146" r="34" fill="#070d18"/></g>'
SV['fond']=(fond,(0,0,1000,1250))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1010,'height':1260})
    for n,(x,(X,Y,W,H)) in SV.items():
        pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{X} {Y} {W} {H}">{x}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True)
    b.close()
T=Image.new('RGB',(2020,1250))
for i in (0,1):
    f=Image.open('fond.png').convert('RGB').copy();l=Image.open('lo1.png');f.paste(l,(0,300),l)
    if i:m=Image.open('lom.png');f.paste(m,(220,820),m)
    T.paste(f,(i*1020,0))
T.resize((1212,750),Image.LANCZOS).save('z.png')
