# python3 cat/scena.py <scena> <scelta> [js extra sul giocatore C] [W H] : gioca la scena con un orologio finto, salva video (30 al secondo) e fotogrammi
import sys,os,subprocess;sys.path.insert(0,'par')
from vero import *
sc,ch=sys.argv[1],sys.argv[2];ex=sys.argv[3] if len(sys.argv)>3 else '';W=int(sys.argv[4]) if len(sys.argv)>4 else 360;H=int(sys.argv[5]) if len(sys.argv)>5 else 690;MAX=float(os.environ.get('MAX','26'));DPR=float(os.environ.get('DPR','2'))
CLK="""()=>{const R=requestAnimationFrame.bind(window),ST=setTimeout.bind(window),CT=clearTimeout.bind(window),PN=performance.now.bind(performance),SI=setInterval.bind(window),CI=clearInterval.bind(window);let on=0,t=0,q=[],T=[],id=1e9;
window.__on=()=>{t=PN();on=1;};performance.now=()=>on?t:PN();window.requestAnimationFrame=f=>{if(!on)return R(f);q.push([++id,f]);return id;};const CR=cancelAnimationFrame.bind(window);window.cancelAnimationFrame=i=>{q=q.filter(x=>x[0]!==i);CR(i);};
window.setTimeout=(f,ms,...a)=>{if(!on||typeof f!=='function')return ST(f,ms,...a);T.push({i:++id,f:()=>f(...a),d:t+(+ms||0)});return id;};window.clearTimeout=i=>{T=T.filter(x=>x.i!==i);CT(i);};window.setInterval=(f,ms)=>{if(!on)return SI(f,ms);const i=++id,g=()=>{T.push({i,f:()=>{f();g();},d:t+ms});};g();return i;};window.clearInterval=i=>{T=T.filter(x=>x.i!==i);CI(i);};
window.__st=async dt=>{t+=dt;for(const a of document.getAnimations()){if(a.playState==='running'||a.__v){if(!a.__v){a.__v=1;try{a.pause();}catch(e){}}try{const e=a.effect.getComputedTiming().endTime;a.currentTime=(a.currentTime||0)+dt;if(isFinite(e)&&a.currentTime>=e){a.__v=0;a.finish();}}catch(e){}}}
const D=T.filter(x=>x.d<=t).sort((a,b)=>a.d-b.d);T=T.filter(x=>x.d>t);for(const x of D){try{x.f();}catch(e){console.error(e);}await 0;}const Q=q;q=[];for(const x of Q){try{x[1](t);}catch(e){window.__err=(window.__err||'')+e.stack;}}for(let i=0;i<8;i++)await 0;for(const a of document.getAnimations())if(!a.__v&&a.playState==='running'){a.__v=1;try{a.pause();a.currentTime=0;}catch(e){}}};}"""
with sync_playwright() as p:
    import vero
    b=p.chromium.launch(args=['--blink-settings=textAutosizingEnabled=true','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,device_scale_factor=DPR);pg=c.new_page();e=[]
    pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.on('console',lambda m:e.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text else None);pg.route('**/fonts.g*/**',fo)
    H_=open('pub/dbg.html',encoding='utf8').read()
    if K!=1:H_=H_.replace("UI.style.zoom=k>1.08?(1.08/k).toFixed(3):''","UI.style.zoom='%.3f'"%(1.08/K))
    pg.route('**/dbg.html',lambda r:r.fulfill(body=H_,content_type='text/html; charset=utf-8'));pg.add_init_script('('+JS+')()');0
    pg.goto('http://localhost:8134/dbg.html');pg.wait_for_timeout(1500);pg.touchscreen.tap(W/2,300);pg.wait_for_timeout(6000);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    ev("""CAR={first:'Mario',last:'Rossi',age:19,club:'CALDAROLA',cat:'Terza Categoria',year:1,week:14,apps:12,gol:7,assist:4,energy:72,stars:22,rel:{boss:52,team:48,fans:45,gf:0,spons:0},sk:{pace:14,power:18,tech:12,vision:9,fk:5},srLvl:4,srPts:30,sp:[],own:{},form:[6,7,7],nr:10,round:0,fx:[]};carSeason();for(let i=0;i<11;i++){carSimRound(null);CAR.round++;}zFix(CAR);ZMODE&&0;0""")
    ev("{const C=CAR;%s;}window.__fine=0;carHome();0"%ex);pg.wait_for_timeout(1500)

    f=lambda cat,voto,n,eta,past:ev("""(()=>{const C=CAR;C.cat='%s';C.ss=Object.assign({},C.ss,{rn:%d,rs:%s*%d});C.age=%d;C.energy=80;C.money=50;C.rel.gf=0;C.rel.mo=0;C.rel.boss=50;C.gfn=null;C.filmT=%s;C.filmW=null;C.week=40;C.inc=0;let k=0;for(let i=0;i<4000;i++)if(zsQuale(C)==='film')k++;return k/40+'%%';})()"""%(cat,n,voto,n,eta,past))
    for a in (('Terza Categoria',7,10,22,'0'),('Terza Categoria',7,10,22,'1'),('Terza Categoria',7,10,22,'2'),('Eccellenza',7,10,22,'0'),('Serie D',7,10,22,'0'),('Serie A',7,10,22,'0'),('Terza Categoria',6,10,22,'0'),('Terza Categoria',7,3,22,'0'),('Terza Categoria',7,10,18,'0')):print(a,f(*a),flush=True)
    # la scena vera aumenta il conto di uno
    ev("{const C=CAR;C.cat='Terza Categoria';C.club='CALDAROLA';C.age=22;C.filmT=null;C.filmW=null;C.zsR=0;}zsFai(CAR,'film',()=>{});0")
    for q in range(90):
        pg.wait_for_timeout(500);ev("{const B=[...UI.querySelectorAll('.zvp .zsct')].filter(x=>!x.disabled);if(B.length)B[B.length-1].click();}0")
        if q>8 and ev("!ZSCN.S&&!zsIn&&!!UI.querySelector('.hx')"):break
    print('dopo una scena:',ev("CAR.filmT"),'secondi',q/2,'energia',ev("Math.round(CAR.energy)"),'potenza',ev("CAR.sk.power"),e,ev("window.__err||''"));b.close()
