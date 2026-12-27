import sys,json;sys.path.insert(0,'par')
from tuo import *
SPIA="""()=>{const o=AudioBufferSourceNode.prototype.start;window.__s=[];const T0=performance.now();AudioBufferSourceNode.prototype.start=function(...a){const c=this.context;__s.push([this.buffer,this.loop,+(c.currentTime+Math.max(0,(a[0]||0)-c.currentTime)).toFixed(2)]);return o.apply(this,a)};
const k=AudioNode.prototype.connect;window.__pk=0;AudioNode.prototype.connect=function(d,...a){const r=k.call(this,d,...a);if(d instanceof AudioDestinationNode&&!window.__an){const n=__an=this.context.createAnalyser();n.fftSize=32768;k.call(this,n);const b=new Float32Array(32768);setInterval(()=>{n.getFloatTimeDomainData(b);let m=0,q=0;for(const v of b){m=Math.max(m,Math.abs(v));q+=v*v;}__pk=Math.max(__pk,m);window.__rms=10*Math.log10(q/32768+1e-12);},250);}return r;};}"""
NOMI="""(()=>{const B=ZTIFO.banchi,N=new Map();for(const b in B)for(const k in B[b])if(B[b][k]&&B[b][k].b)N.set(B[b][k].b,b+':'+k);for(const k in ZSUB)if(k.endsWith('_'))N.set(ZSUB[k],k);const r=__s.splice(0).map(q=>(N.get(q[0])||'?'+q[0].duration.toFixed(1))+(q[1]?'*':'')+'@'+q[2]);return r.join(' ');})()"""
def apri2(p):
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':360,'height':635},has_touch=True,is_mobile=True,device_scale_factor=1);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.route('**/fonts.g*/**',fo);pg.route('**/dbg.html',lambda r:r.fulfill(body=H_,content_type='text/html; charset=utf-8'));pg.add_init_script('('+globals()['SPIA']+')()')
    pg.goto('http://localhost:8135/dbg.html');pg.wait_for_timeout(1500);pg.touchscreen.tap(180,300);pg.wait_for_timeout(7000);return b,pg,e,(lambda q:pg.evaluate('(c)=>window.__ev(c)',q))
def gira(pg,e,ev,i):
    w=pg.wait_for_timeout;R={'id':i};n=lambda t:(R.__setitem__(t,ev(NOMI)),print('  ',t+':',R[t]))[1];S=lambda:ev("JSON.stringify(ZTIFO.stato)")
    print('=====',i);ev("__pk=0;0")
    if i.startswith('L'):ev(f"CAR=null;ZPVC={json.dumps(i[1:])};zPvGioca();0")
    else:
        ev(f"CAR=null;localStorage.removeItem('sz_l_{i}');ZGIO['{i}']();0");w(2600)
        if pg.locator('#hPlay').count():
            print('   casa',S());n('casa');w(1200);print('   musica gioco',ev("SND.mus?1:0") if 0 else '',S());pg.locator('#hPlay').first.tap(no_wait_after=True)
    w(1200);n('cartello');w(4200 if i!='ita1934' else 6500);n('prima');print('   ',S(),'rms',round(ev("__rms"),1))
    if i=='zai1974':w(9000);n('scena');print('   ',S())
    if ev("!!MATCH&&!MATCH.started"):pg.touchscreen.tap(180,298);w(1800);n('via')
    if ev("!!ZRG"):w(9000);n('rigori');print('   ',S(),'pk',ev('__pk'),e);return R
    for k in range(8):
        if ev("st")=='comm':break
        w(500)
    ev("MATCH.hold=0;MATCH.queued=[];MATCH.pending={type:'A'};MATCH.pendingT=.1;0")
    for _ in range(80):
        if ev("st")=='aim':break
        w(80)
    w(500);ev("aim={sx:0,sy:0,cx:0,cy:0,power:.85,dPow:.85,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x),active:false};classify();startStrike();0");w(300);ev("strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");w(500);n('calcio')
    ev("if(M&&!M.goalIn&&st!=='comm'){st='fly';M.auto=false;M.kicked=true;goal();}0");w(1600);n('gol');print('   ',S())
    ev("sfx('palo');0");w(400);ev("ZTIFO.dett();0");w(200)
    for _ in range(20):
        if ev("st")=='comm':break
        pg.touchscreen.tap(180,310);w(250)
    w(6500);ev("ZTIFO.dett();0");w(5000);n('dopo')
    pau=ev("!!MATCH&&!(ZDR&&ZDR.Y.fin)&&MATCH.min<45")
    if pau:
        ev("M=null;res=null;aim=null;st='comm';MATCH.queued=[];MATCH.pending=null;MATCH.chainMin=0;MATCH.plan=[70];MATCH.min=44;MATCH.hold=0;0")
        for _ in range(60):
            if ev("MATCH.halftime"):break
            w(80)
        w(1500);n('pausa')
        for _ in range(60):
            if not ev("MATCH.halftime"):break
            pg.touchscreen.tap(180,310);w(150)
        w(400);n('ripresa')
    fin=ev("ZDR&&ZDR.Y.fin||90");ev(f"M=null;res=null;aim=null;st='comm';score={{h:{4 if i=='zai1974' else 3},a:2}};MATCH.pending=null;MATCH.queued=[];MATCH.plan=[];MATCH.chainMin=0;MATCH.halftime=false;MATCH.min={fin-1};if(ZDR){{ZDR.gs=[99];ZDR.rip=0;}}MATCH.hold=0;__s.length=0;0")
    for _ in range(100):
        if ev("!MATCH||st==='final'"):break
        w(80)
    w(7500);n('fine');print('   ',S(),'rms',round(ev("__rms"),1))
    if pg.locator('#zzB').count():pg.locator('#zzB').first.tap(no_wait_after=True)
    else:pg.touchscreen.tap(180,298)
    w(2500);n('uscita');print('   ',S(),'PICCO %.2f'%ev('__pk'),'errori',e);
    ev("zZaPulisci();CAR=null;0" if 0 else "0");return R
if __name__=='__main__':
    with sync_playwright() as p:
        for i in sys.argv[1:]:
            b,pg,e,ev=apri2(p)
            try:gira(pg,e,ev,i)
            except Exception as x:print('GUASTO',i,str(x)[:400],e)
            b.close()
