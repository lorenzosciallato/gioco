from playwright.sync_api import sync_playwright
import re,sys,os
F='fonts/node_modules/@fontsource/';src=open('pub/dbg.html',encoding='utf8').read();k=1.3
def ingr():
    f=lambda m:m.group(1)+('%.2f'%(float(m.group(2))*k))+'px'
    i=src.index('<script');A,B=src[:i],src[i:]
    A=re.sub(r'(font(?:-size)?:(?:italic )?(?:\d00 )?)(\d+(?:\.\d+)?)px',f,A);A=re.sub(r'(font:(?:\d00 )?clamp\([^)]*\))',lambda m:re.sub(r'(\d+(?:\.\d+)?)px',lambda n:'%.1fpx'%(float(n.group(1))*k),m.group(1)),A)
    return (A+B).replace("UI.style.zoom=k>1.08?(1.08/k).toFixed(3):''","UI.style.zoom='.831'")
H_=ingr()
def fo(r):
    u=r.request.url
    if 'css2' in u:
        css=''
        for n,d,ws in(('Anton','anton',[400]),('Barlow Condensed','barlow-condensed',[600,700]),('Inter','inter',[500,600,700]),('Federo','federo',[400]),('League Spartan','league-spartan',[800]),('Old Standard TT','old-standard-tt',[400,700])):
            if os.path.isdir(F+d):css+=''.join("@font-face{font-family:'%s';font-weight:%d;src:url(https://fonts.gstatic.com/%s-latin-%d-normal.woff2)}"%(n,w,d,w) for w in ws)
        css+="@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62% 125%;src:url(https://fonts.gstatic.com/ARCHIVO.woff2)}"
        return r.fulfill(body=css,content_type='text/css')
    if 'ARCHIVO' in u:return r.fulfill(path='/home/claude/sz/fonts/node_modules/@fontsource-variable/archivo/files/archivo-latin-standard-normal.woff2',headers={'access-control-allow-origin':'*'})
    n=u.split('/')[-1];d=n.split('-latin')[0];f=F+d+'/files/'+n
    return r.fulfill(path=f,headers={'access-control-allow-origin':'*'}) if os.path.exists(f) else r.abort()
def apri(p,W=360,H=635):
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.route('**/fonts.g*/**',fo);pg.route('**/dbg.html',lambda r:r.fulfill(body=H_,content_type='text/html; charset=utf-8'))
    pg.goto('http://localhost:8134/dbg.html');pg.wait_for_timeout(1500);pg.touchscreen.tap(W/2,300);pg.wait_for_timeout(5000);ev=(lambda q:pg.evaluate('(c)=>window.__ev(c)',q))
    for _ in range(60):
        if not ev('!!ZLY||!UI.querySelector(".zmbtns")'):break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(1800);return b,c,pg,e,ev
