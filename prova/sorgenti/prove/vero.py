# telefono vero di Lorenzo: scritte ingrandite del 30% dal sistema (anche quelle messe al volo) e caratteri veri
import re,os,urllib.parse
from playwright.sync_api import sync_playwright
F='fonts/node_modules/@fontsource/';K=float(os.environ.get('K','1.3'))
JS="""()=>{const K=%s;if(K===1)return;const st=new CSSStyleSheet();st.replaceSync('html{-webkit-text-size-adjust:'+K*100+'%%!important;text-size-adjust:'+K*100+'%%!important}');const go=()=>{document.adoptedStyleSheets=[...document.adoptedStyleSheets,st]};go();}"""%K
def fo(r):
    u=urllib.parse.unquote_plus(r.request.url)
    if 'css2' in u:
        css=''
        for q in re.findall(r'family=([^&]+)',u):
            n,_,ax=q.partition(':');d=n.lower().replace(' ','-')
            if n=='Archivo':css+="@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62% 125%;src:url(https://fonts.gstatic.com/ARCHIVO.woff2)}";continue
            if not os.path.isdir(F+d):print('NO FONT',n);continue
            for f in os.listdir(F+d+'/files'):
                m=re.fullmatch(re.escape(d)+r'-latin-(\d+)-(normal|italic)\.woff2',f)
                if m:css+="@font-face{font-family:'%s';font-weight:%s;font-style:%s;src:url(https://fonts.gstatic.com/%s)}"%(n,m[1],m[2],f)
        return r.fulfill(body=css,content_type='text/css',headers={'access-control-allow-origin':'*'})
    if 'ARCHIVO' in u:return r.fulfill(path='fonts/node_modules/@fontsource-variable/archivo/files/archivo-latin-standard-normal.woff2',headers={'access-control-allow-origin':'*'})
    n=u.split('/')[-1];f=F+n.split('-latin')[0]+'/files/'+n
    return r.fulfill(path=f,headers={'access-control-allow-origin':'*'}) if os.path.exists(f) else r.abort()
def apri(p,W=360,H=690,dpr=2):
    b=p.chromium.launch(args=['--blink-settings=textAutosizingEnabled=true']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=dpr);pg=c.new_page();e=[]
    pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.route('**/fonts.g*/**',fo)
    H_=open('pub/dbg.html',encoding='utf8').read()
    if K!=1:H_=H_.replace("UI.style.zoom=k>1.08?(1.08/k).toFixed(3):''","UI.style.zoom='%.3f'"%(1.08/K))
    pg.route('**/dbg.html',lambda r:r.fulfill(body=H_,content_type='text/html; charset=utf-8'));pg.add_init_script('('+JS+')()')
    pg.goto('http://localhost:8134/dbg.html');pg.wait_for_timeout(1500);pg.touchscreen.tap(W/2,300);pg.wait_for_timeout(5000);ev=(lambda q:pg.evaluate('(c)=>window.__ev(c)',q))
    for _ in range(60):
        if not ev('!!ZLY||!UI.querySelector(".zmbtns")'):break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(1800);return b,c,pg,e,ev
