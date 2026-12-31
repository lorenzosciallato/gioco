# python3 cat/scena.py <scena> <scelta> [js extra sul giocatore C] [W H] : gioca la scena con un orologio finto, salva video (30 al secondo) e fotogrammi
import sys,os,subprocess;sys.path.insert(0,'par')
from vero import *
SC=sys.argv[1].split(',');sc,ch=sys.argv[1],sys.argv[2];ex=sys.argv[3] if len(sys.argv)>3 else '';W=int(sys.argv[4]) if len(sys.argv)>4 else 360;H=int(sys.argv[5]) if len(sys.argv)>5 else 690;MAX=float(os.environ.get('MAX','26'));DPR=float(os.environ.get('DPR','2'))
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

    ev("window.__zq=1;0")
    # strada vera: quante volte escono in un anno di settimane
    print('SCELTE',ev("""(()=>{const C=CAR,n={};C.age=22;C.energy=80;C.money=50;C.zsL='';for(let i=0;i<6000;i++){const q=zsQuale(C);if(q)n[q]=(n[q]||0)+1;}return JSON.stringify(n);})()"""),flush=True)
    print('BUSTA',ev("/zsFai\\(C,'losco',go\\)/.test(cpPrima.toString())"),'EVN',ev("EVN.map(e=>e[0]).join()"),flush=True)
    bad=0
    for W2,H2 in ((320,568),(360,690),(412,915)):
        pg.set_viewport_size({'width':W2,'height':H2});pg.wait_for_timeout(300)
        for s in SC:
            for ch in (0,1):
                ev("{const C=CAR;C.rel={boss:52,team:48,fans:45,gf:0,spons:0,mo:0};C.energy=80;C.money=50;C.srLvl=4;C.bst=null;C.club='CATNZARO';C.cat='Terza Categoria';window.__f=0;}zsFai(CAR,'%s',()=>{window.__f=1;});0"%s)
                Hs=set();fuori=set();t0=0;premi=0;fin=0
                for q in range(160):
                    pg.wait_for_timeout(120)
                    r=ev("""(()=>{const p=UI.querySelector('.zsheet.zvp:not(.zghost *)');if(!p)return null;const R=p.getBoundingClientRect(),o=[];for(const x of p.querySelectorAll('h1,small,p,button,.zr')){const g=document.createRange();g.selectNodeContents(x);const r=x.matches('button,.zr')?x.getBoundingClientRect():g.getBoundingClientRect();if(r.width&&(r.bottom>innerHeight+1||r.right>innerWidth+1||r.left<-1||r.top<R.top-30))o.push(x.textContent.slice(0,20));}const b=p.querySelector('.zbd');if(b&&b.scrollHeight>b.clientHeight+2)o.push('scorre '+(b.scrollHeight-b.clientHeight));return [Math.round(R.height),o,[...p.querySelectorAll('.zsct')].filter(x=>!x.disabled&&!x.classList.contains('ok')).length]})()""")
                    if r:
                        Hs.add(r[0]);fuori|=set(r[1])
                        if r[2]:
                            premi+=1
                            if premi>3:ev("{const B=[...UI.querySelectorAll('.zvp .zsct')].filter(x=>!x.disabled);const b=B[B.length>1?%d:0];if(b)b.click();}0"%ch);premi=0
                    if q>12 and ev("!ZSCN.S&&!zsIn&&!!UI.querySelector('.hx')&&!window.__f"):fin=1;break
                E_=ev("JSON.stringify([CAR.rel.boss-52,CAR.rel.team-48,CAR.rel.fans-45,Math.round(CAR.energy-80),CAR.money-50,CAR.bst])")
                male=(not fin) or max(Hs or {0})-min(Hs or {0})>4 or fuori or e
                bad+=bool(male);print('NO ' if male else 'ok ',W2,H2,s,ch,'fine',fin,'altezze',sorted(Hs),'fuori',sorted(fuori),E_,flush=True)
                ev("carHome();0");pg.wait_for_timeout(500)
    print('MALE',bad,'ERRORI',e,ev("window.__err||''"));b.close()
