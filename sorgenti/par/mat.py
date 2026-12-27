from playwright.sync_api import sync_playwright
import re,sys,json,os
F='fonts/node_modules/@fontsource/'
src=open('g102/pub/dbg.html',encoding='utf8').read()
def ingr(k):
    i=src.find('<script');h,b=src[:i],src
    f=lambda m:m.group(1)+('%.2f'%(float(m.group(2))*k))+'px'
    out=re.sub(r'(font(?:-size)?:(?:italic )?(?:\d00 )?)(\d+(?:\.\d+)?)px',f,src)
    return re.sub(r'(font:(?:\d00 )?clamp\([^)]*\))',lambda m:re.sub(r'(\d+(?:\.\d+)?)px',lambda n:'%.1fpx'%(float(n.group(1))*k),m.group(1)),out)
SZ=json.loads(sys.argv[1]);J="""(()=>{const o=[];const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
for(const s of ['.zcq .zqn','.zcq .zqn b','.zcq .zqn small','.zcq .zhx','.zcq .zcm','.zcq .zcm span','.zcv','#zsD li','#zsD h2','#zsG','.hxa','.hxst','.hxhd h1','.hxhd p'])for(const e of document.querySelectorAll('#ui '+s)){if(!vis(e))continue;const r=e.getBoundingClientRect();let c=e.parentElement,b=[0,0,innerWidth,innerHeight];while(c&&c.id!=='ui'){const k=getComputedStyle(c);if(k.overflow!=='visible'&&!c.classList.contains('hxsw')){const q=c.getBoundingClientRect();b=[Math.max(b[0],q.left),Math.max(b[1],q.top),Math.min(b[2],q.right),Math.min(b[3],q.bottom)];}c=c.parentElement;}
if(e.closest('.hxpg')&&(r.left<0||r.left>=innerWidth))continue;if(r.top<b[1]-1.5||r.bottom>b[3]+1.5||r.left<b[0]-1.5||r.right>b[2]+1.5||e.scrollWidth>e.clientWidth+1&&e.clientWidth)o.push(s+' '+(e.textContent||'').slice(0,16)+' '+[r.top-b[1],b[3]-r.bottom,r.left-b[0],b[2]-r.right].map(Math.round));}
const q=document.querySelector('.zcq .zsq,.zsq.tre');if(q)o.unshift('scena '+Math.round(q.getBoundingClientRect().height));return o})()"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H,k in SZ:
        e=[];pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2 if W<500 else 1);pg.on('pageerror',lambda x:e.append(str(x)[:200]))
        def fo(r):
            u=r.request.url
            if 'css2' in u:
                css=''
                for n,d,ws in(('Anton','anton',[400]),('Barlow Condensed','barlow-condensed',[600,700]),('Inter','inter',[500,600,700])):
                    if os.path.isdir(F+d):css+=''.join("@font-face{font-family:'%s';font-weight:%d;src:url(https://fonts.gstatic.com/%s-latin-%d-normal.woff2)}"%(n,w,d,w) for w in ws)
                return r.fulfill(body=css,content_type='text/css')
            n=u.split('/')[-1];d=n.split('-latin')[0];f=F+d+'/files/'+n
            return r.fulfill(path=f,headers={'access-control-allow-origin':'*'}) if os.path.exists(f) else r.abort()
        pg.route('**/fonts.g*/**',fo)
        if k!=1:pg.route('**/dbg.html',lambda r:r.fulfill(body=ingr(k),content_type='text/html; charset=utf-8'))
        ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.goto('http://localhost:8133/dbg.html',wait_until='commit');pg.wait_for_function('()=>!!window.__ev');pg.wait_for_timeout(900)
        ev("carNew('Gigi','Leccamuffi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=405;CAR.round=2;CAR.pr={k:1,m:94};0")
        n=f'{W}x{H}_{k}';ev("ZPG=2;carHome()");pg.wait_for_timeout(1300);print(n,'contratto',pg.evaluate(J));pg.screenshot(path=f'par/m_{n}_c.png')
        ev("cpStaff('pr')");pg.wait_for_timeout(1100);print(n,'coach',pg.evaluate(J),'scorre',pg.evaluate("(()=>{const s=document.querySelector('.scroll');return s.scrollHeight-s.clientHeight})()"),e);pg.screenshot(path=f'par/m_{n}_s.png')
        G='''(()=>{const o=[];for(const e of document.querySelectorAll('#ui *')){if(![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim()))continue;if(e.closest('.hxtk'))continue;const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();if(!r.width||r.right<2||r.left>innerWidth-2)continue;let c=e,why='';while(c&&c.id!=='ui'){const k=getComputedStyle(c),q=c.getBoundingClientRect();if(k.overflowY==='hidden'&&(r.top<q.top-3||r.bottom>q.bottom+3)){why='V '+c.className;break}if((k.overflowX==='hidden')&&(r.right>q.right+2||r.left<q.left-2)){why='O '+c.className;break}if(/auto|scroll/.test(k.overflowY)&&!c.classList.contains('hxsw')&&!c.classList.contains('zpc'))break;c=c.parentElement}if(!why&&(r.right>innerWidth+1||r.left<-1))why='schermo';if(why)o.push(e.textContent.slice(0,18)+' ['+why+']')}return o})()'''
        for nm,c in(('campo','ZPG=1;carHome()'),('statistiche','ZPG=0;carHome()'),('snack','carNrg()'),('scarpe','cpScarpe()'),('negozio','carShop(carHome)'),('abilita','carSkills()'),('vita','carRels()'),('campionato','carTable()')):
            ev(c);pg.wait_for_timeout(750);q=pg.evaluate(G)
            if q:print(n,nm,q[:6]);pg.screenshot(path=f'par/x_{n}_{nm}.png')
        print(n,'fatto',e);pg.close()
    b.close()
