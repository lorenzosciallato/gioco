# il furgone da dietro, un portellone solo col finestrino largo; e la faccia di Minghioni che ci sta dietro
exec(open('corpi.py').read().split("_h=(-190,196,190,640);BX=")[0])

SV={}
W=(-292,206,584,338)
buco='<defs><mask id="m"><rect x="-425" y="-4" width="850" height="1048" fill="#fff"/><rect x="%d" y="%d" width="%d" height="%d" rx="30" fill="#000"/></mask><clipPath id="c"><rect x="%d" y="%d" width="%d" height="%d" rx="30"/></clipPath></defs>'%(W+W)
AZ,AZs='#2d5077','#264668'
sb=''.join(f'<rect x="{x-11}" y="200" width="22" height="350" fill="#a9b4b9"/><rect x="{x+3}" y="200" width="8" height="350" fill="#8797a0"/>' for x in (-262,-99,99,262))
SV['kw']=buco+'<g mask="url(#m)">'+ruota(-300)+ruota(300)+lamp(-262)+lamp(262)+f'<rect x="-395" y="100" width="790" height="760" rx="48" fill="{FB}"/><rect x="-395" y="618" width="790" height="84" fill="{ST}"/><rect x="-343" y="142" width="686" height="678" rx="40" fill="{FO}"/><rect x="-328" y="157" width="656" height="648" rx="32" fill="{AZ}"/><rect x="-328" y="618" width="656" height="84" fill="{ST}"/><rect x="-56" y="738" width="112" height="26" rx="13" fill="{GS}"/><rect x="-306" y="192" width="612" height="366" rx="42" fill="{FB}"/></g><g clip-path="url(#c)">'+sb+'</g>'
SV['kw']+=f'<rect x="-421" y="840" width="842" height="98" rx="26" fill="{BP}"/><rect x="-421" y="912" width="842" height="26" rx="13" fill="{BD}"/>'+''.join(f'<rect x="{x}" y="862" width="130" height="50" rx="16" fill="#c9244a"/><rect x="{x+(0 if x<0 else 84)}" y="862" width="46" height="50" rx="16" fill="#ee4b45"/>' for x in (-366,236))+f'<rect x="-92" y="858" width="184" height="50" rx="10" fill="#f7f3e3"/>'
SV['kwd']='<rect x="0" y="0" width="600" height="350" fill="#0f1c2e"/><rect x="60" y="34" width="480" height="316" rx="22" fill="#152636"/>'

BX={'kw':(-425,-4,425,1044),'kwd':(0,0,600,350)}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1300})
    for n,x in SV.items():
        x0,y0,x1,y1=BX[n];pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg id="s" xmlns="http://www.w3.org/2000/svg" width="{x1-x0}" height="{y1-y0}" viewBox="{x0} {y0} {x1-x0} {y1-y0}">{x}</svg>');pg.locator('#s').screenshot(path=n+'.png',omit_background=True)
    b.close()
for a,n in (('kfo','kw0'),('kf','kw1')):Image.open(a+'.png').convert('RGBA').crop((0,0,550,520)).save(n+'.png')
for n in ('kw','kwd','kw0','kw1'):Image.open(n+'.png').save(P+'i_%s.webp'%n,quality=95,method=6)
T=Image.new('RGB',(1800,1100),'#7f95a9')
for q,n in enumerate(('kw0','kw1')):
    x=q*900+25;d=Image.open('kwd.png').convert('RGBA');T.paste(d,(x+425-300,20+4+200),d);f=Image.open(n+'.png');f=f.resize((round(550*.86),round(520*.86)),Image.LANCZOS);T.paste(f,(x+425-f.width//2,20+4+214),f);v=Image.open('kw.png').convert('RGBA');T.paste(v,(x,20),v)
T.save('f.png')
