# la tavola della cena, l'anello e il parapetto del campo: vettoriali come gli altri oggetti
from playwright.sync_api import sync_playwright;from PIL import Image;import io
W='/home/claude/sz/';R=lambda x,y,w,h,r,c,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>';P=lambda d,c,e='':f'<path d="{d}" fill="{c}" {e}/>';E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>';L=lambda d,c,w,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def tovaglia():
    # quadretti in prospettiva: le righe si allargano venendo avanti
    o='<clipPath id="t"><path d="M150 0H1450L1600 560H0Z"/></clipPath><g clip-path="url(#t)">'+R(0,0,1600,560,0,'#fbf1dc');n=15
    X=lambda i,y:(150+(1300/n)*i)*(1-y/560)+(1600/n*i)*(y/560)
    for i in range(1,n,2):o+=P(f'M{X(i,0):.1f} 0L{X(i+1,0):.1f} 0L{X(i+1,560):.1f} 560L{X(i,560):.1f} 560Z','#d9533c','opacity=".62"')
    y=[0,34,72,115,163,217,277,344,419,502,560]
    for k in range(1,len(y)-1,2):o+=R(0,y[k],1600,y[k+1]-y[k],0,'#d9533c','opacity=".62"')
    return 1600,560,o+R(0,0,1600,10,0,'#fff','opacity=".55"')+'</g>'
def candela():
    o=E(150,560,120,30,'#17355f','opacity=".22"')+E(150,545,104,30,'#c98a31')+E(150,537,104,28,'#efb857')+E(150,535,72,17,'#c98a31')
    o+=P('M112 262C112 246 188 246 188 262V530C188 548 112 548 112 530Z','#fff3d9')+P('M160 250C178 251 188 255 188 262V530C188 540 176 544 160 545Z','#e2cfa6')+P('M112 262C112 246 188 246 188 262C188 280 178 276 176 300C174 318 162 314 162 292C160 276 132 280 130 306C128 326 114 318 112 300Z','#fffaf0')
    return 300,600,o+L('M150 256V226','#4a2f1c',7)
def fiamma():return 160,260,P('M80 8C120 80 150 118 150 170C150 220 118 252 80 252S10 220 10 170C10 118 50 90 80 8Z','#f2a53a')+P('M82 88C104 130 122 150 122 186C122 220 104 240 80 240S40 220 40 188C40 156 70 140 82 88Z','#fbd76a')+P('M80 160C92 180 100 192 100 208C100 228 92 238 80 238S60 228 60 208C60 192 72 180 80 160Z','#fffbe6')
def calice():
    o=E(150,640,86,20,'#17355f','opacity=".2"')+E(150,628,78,18,'#cfe0ea')+E(150,624,78,16,'#eaf3f7')+R(143,360,14,262,6,'#cfe0ea')+R(143,360,6,262,3,'#fff')
    B='M56 40C40 200 60 330 150 366C240 330 260 200 244 40Z';o+=P(B,'#dcebf2','opacity=".55"')+f'<clipPath id="v"><path d="{B}"/></clipPath><g clip-path="url(#v)">'+R(0,170,300,220,0,'#a3202e')+E(150,170,101,18,'#c8384a')+P('M200 160H300V400H150C210 340 214 240 200 160Z','#7d1622')+'</g>'
    return 300,668,o+E(150,40,94,17,'none','stroke="#fff" stroke-width="7" opacity=".9"')+L('M82 96C76 170 84 240 110 292','#fff',13,'stroke-opacity=".75"')
def anello(ap):
    o=E(320,700,250,34,'#17355f','opacity=".22"')
    if ap:
        o+=P('M90 70C90 40 112 20 140 20H500C528 20 550 40 550 70L526 400H114Z','#1f4a86')+P('M126 82C126 66 138 56 152 56H488C502 56 514 66 514 82L496 392H144Z','#fbf1dc')+P('M320 56H488C502 56 514 66 514 82L496 392H400C420 260 400 140 320 56Z','#ead9b4')
        o+=P('M60 400H580L604 640C606 670 590 690 560 690H80C50 690 34 670 36 640Z','#17355f')+P('M60 400H580L588 480H52Z','#2a5b9c')+P('M112 400H528L520 452C500 470 140 470 120 452Z','#fffaf0')
        o+='<g><circle cx="320" cy="330" r="98" fill="none" stroke="#b98325" stroke-width="30"/><circle cx="320" cy="326" r="98" fill="none" stroke="#f2c23d" stroke-width="24"/></g>'+L('M238 282C254 250 284 232 318 230','#fff3c4',10)
        o+=P('M112 400H528L520 452C500 470 140 470 120 452Z','#fffaf0')+P('M320 440C420 440 508 430 522 440L520 452C500 466 400 468 320 468Z','#ead9b4')
        o+=P('M260 128L286 96H354L380 128L320 214Z','#a9dcef')+P('M260 128H380L320 214Z','#7cc0dd')+P('M286 96L298 128H342L354 96Z','#e3f6fc')+P('M298 128H342L320 214Z','#c4ebf7')+R(302,204,36,26,8,'#d9a437')
    else:o+=P('M60 400H580L604 640C606 670 590 690 560 690H80C50 690 34 670 36 640Z','#17355f')+P('M72 260C76 230 96 214 124 214H516C544 214 564 230 568 260L584 408H56Z','#2a5b9c')+P('M72 260C76 230 96 214 124 214H516C544 214 564 230 568 260L571 290H69Z','#3f78bd')+R(284,392,72,44,10,'#d9a437')
    return 640,740,o
def parapetto():
    o=''
    for x in(110,760,1410):o+=R(x,40,64,460,8,'#0f4a4a')+R(x,40,24,460,8,'#1b6a66')
    o+=R(0,110,1600,170,10,'#1d5f3c')+R(0,110,1600,20,8,'#2f8a55')+R(0,256,1600,24,8,'#154a2e')
    return 1600,500,o+R(-20,20,1640,58,20,'#e8e2d0')+R(-20,20,1640,22,11,'#fffaf0')+R(-20,62,1640,16,8,'#c3b897')
D={'tovaglia':tovaglia(),'candela':candela(),'fiamma':fiamma(),'calice':calice(),'anello':anello(1),'anello0':anello(0),'parapetto':parapetto()}
with sync_playwright() as p:
    b=p.chromium.launch();S=Image.new('RGB',(3000,1300),(60,90,80));x=y=0
    for n,(w,h,o) in D.items():
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{o}</svg>');im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(W+f'pub/i_{n}.webp',quality=92,alpha_quality=96,method=6);k=600/h;q=im.resize((int(w*k),600))
        if x+q.width>3000:x=0;y+=650
        S.paste(q,(x,y),q);x+=q.width+20
    b.close()
S.save(W+'cat/z2.png')
