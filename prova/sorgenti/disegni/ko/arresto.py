# i due agenti di fronte (stessa sagoma e stessi colori di quelli di schiena)
exec(open('corpi.py').read().split("_h=(-190,196,190,640);BX=")[0])
HL='#2c5580'
occ=lambda x:f'<ellipse cx="{x}" cy="352" rx="25" ry="19" fill="#fff"/><ellipse cx="{x+9}" cy="353" rx="13" ry="16" fill="{FA}"/><path d="M{x-30},350 Q{x},322 {x+30},348" fill="none" stroke="{FA}" stroke-width="8" stroke-linecap="round"/>'
testa_=f'<path d="M-150,372 C-168,120 168,120 150,372 L146,400 Q142,424 118,424 L-118,424 Q-142,424 -146,400Z" fill="{CA}"/>'\
 f'<path d="M-122,300 Q0,262 122,300 L118,424 Q96,492 0,494 Q-96,492 -118,424Z" fill="{GS}"/>'\
 f'<path d="M-104,318 Q0,288 104,318 L100,378 Q0,398 -100,378Z" fill="{PE}"/><path d="M-104,318 Q0,288 104,318 L103,332 Q0,304 -103,332Z" fill="{PO}"/>'+occ(-44)+occ(44)\
 +f'<path d="M-82,322 L-20,336 M82,322 L20,336" stroke="#5b3a2e" stroke-width="13" stroke-linecap="round"/><path d="M-8,382 L6,352 L16,384Z" fill="{PO}"/>'\
 f'<path d="M-148,300 Q0,236 148,300 L150,330 Q0,268 -150,330Z" fill="{HL}"/>'\
 f'<path d="M-124,326 Q-126,400 -92,452 M124,326 Q126,400 92,452" fill="none" stroke="{HL}" stroke-width="12" stroke-linecap="round"/>'
b=SV['ka'];g=b.index('<g transform="translate(0 30) scale(.93)">')
col=f'<path d="M-62,424 Q0,462 62,424 L62,446 Q0,480 -62,446Z" fill="{PO}"/>'
corpo=b[:g].replace(col,'').replace(f'<path d="M-62,410 h124 v80 h-124z" fill="{PE}"/>',f'<path d="M-62,410 h124 v80 h-124z" fill="{GS}"/>')
corpo=corpo.replace(f'<rect x="-108" y="572" width="216" height="60" rx="12" fill="{GS}"/>',f'<rect x="-120" y="586" width="240" height="44" rx="10" fill="#abd9f1"/>')
corpo=corpo.replace(''.join(f'<rect x="-108" y="{y}" width="216" height="60" rx="12" fill="{GS}"/>' for y in (656,740)),''.join(f'<rect x="{x}" y="684" width="66" height="112" rx="12" fill="{GS}"/><rect x="{x}" y="684" width="66" height="34" rx="12" fill="{CA}"/>' for x in (-120,-33,54)))
SV={'kaf':corpo+testa_,'kagf':gamba(-162,2,-146,-28,856)+f'<path d="M-162,872 L2,872 L0,890 L-160,890Z" fill="{PS}"/>'+scarpa(-87,132,1)}
BX={'kaf':(-284,150,190,940),'kagf':(-168,850,8,1274)}
import subprocess
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1300})
    for n,x in SV.items():
        x0,y0,x1,y1=BX[n];pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{x1-x0}" height="{y1-y0}" viewBox="{x0} {y0} {x1-x0} {y1-y0}">{x}</svg>');pg.wait_for_timeout(200);pg.locator('#s').screenshot(path=n+'.png',omit_background=True)
    br.close()
for n in SV:Image.open(n+'.png').save(P+'i_%s.webp'%n,quality=95,method=6)
B2={'kaf':(-284,150),'kagf':(-168,850),'kfg':(-212,896),'kf':(-275,190),'kfo':(-275,190),'kab':(90,500)}
T=Image.new('RGB',(1500,1200),'#8fa3b6')
def m(n,cx,f=0):
    i=Image.open(n+'.png').convert('RGBA');x,y=B2[n]
    if f:i=i.transpose(Image.FLIP_LEFT_RIGHT);x=-x-i.width
    T.paste(i,(cx+x,y-120),i)
for cx,f in ((310,0),(1190,1)):m('kagf',cx);m('kagf',cx,1);m('kaf',cx,f)
m('kfg',750);m('kfg',750,1);m('kf',750)
for cx,f in ((310,0),(1190,1)):m('kab',cx,f)
T.save('a.png')
