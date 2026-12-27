import sys,json;sys.path.insert(0,'par')
from tuo import *
P=sys.argv[1];H2=open(('../' if P=='8136' else '')+'g102/pub/dbg.html',encoding='utf8').read()
SP="""()=>{const k=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){const r=k.call(this,d,...a);if(d instanceof AudioDestinationNode&&!window.__an){const C=this.context,h=C.createBiquadFilter(),s=C.createBiquadFilter(),n=__an=C.createAnalyser(),u=C.createAnalyser();h.type='highpass';h.frequency.value=60;s.type='highshelf';s.frequency.value=1600;s.gain.value=4;k.call(this,h);k.call(h,s);k.call(s,n);k.call(this,u);n.fftSize=16384;u.fftSize=16384;const b=new Float32Array(16384);window.__l=[];setInterval(()=>{n.getFloatTimeDomainData(b);let q=0;for(const v of b)q+=v*v;u.getFloatTimeDomainData(b);let m=0,c=0;for(const v of b){const w=Math.abs(v);if(w>m)m=w;if(w>.8)c++;}__l.push([10*Math.log10(q/16384+1e-12),m,c/164]);},120);}return r;};}"""
with sync_playwright() as p:
    for cat in ['Terza Categoria','Promozione','Serie D','Serie A']:
        b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':635},has_touch=True,is_mobile=True);pg=c.new_page();pg.route('**/fonts.g*/**',fo);pg.add_init_script('('+SP+')()');ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);w=pg.wait_for_timeout
        pg.goto(f'http://localhost:{P}/dbg.html');w(1500);pg.touchscreen.tap(180,300);w(7000);ev(f"ZPVC='{cat}';zPvGioca();0");w(9000)
        def mis(n,t):
            w(int(t*1000));q=ev("__l.splice(0)");v=sorted(x[0] for x in q);print('  %-9s mediana %.1f  max %.1f  picco %.2f  oltre .8: %.2f%%'%(n,v[len(v)//2],v[-1],max(x[1] for x in q),max(x[2] for x in q)),flush=True)
        print(P,cat);ev("__l.length=0;0");mis('attesa',4);ev("sfx('fischio');MATCH.started=true;MATCH.hold=99;0");mis('fischio',2.5);w(2500);ev("__l.length=0;0");ev("score.h=1;sfx('gol');0");mis('gol',4);w(9000);ev("__l.length=0;score.a=1;sfx('subito');0");mis('subito',3);w(4500);ev("__l.length=0;sfx('tocco');0");mis('applauso',2);w(4000);ev("__l.length=0;sfx('spazza');0");mis('calcio',1)
        b.close()
