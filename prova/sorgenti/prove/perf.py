# misura il passaggio menu -> Sfide (e ritorno) con CPU rallentata 6x: tempi tra un fotogramma e l'altro, compiti lunghi, fotogrammi persi dal compositore
import sys,json;sys.path.insert(0,'par')
from tuo import *
W,H=int(sys.argv[1]) if len(sys.argv)>1 else 390,int(sys.argv[2]) if len(sys.argv)>2 else 844
nome=sys.argv[3] if len(sys.argv)>3 else 'perf'
MIS="""(()=>{const R=window.__R={f:[],lt:[],t0:performance.now()};let l=0;const f=t=>{if(l)R.f.push([Math.round(l-R.t0),+(t-l).toFixed(1)]);l=t;if(!R.stop)requestAnimationFrame(f);};requestAnimationFrame(f);
try{new PerformanceObserver(L=>{for(const e of L.getEntries())R.lt.push([Math.round(e.startTime-R.t0),Math.round(e.duration)]);}).observe({entryTypes:['longtask']});}catch(e){}})()"""
def stat(F,a,b):
    d=[x[1] for x in F if a<=x[0]<b]
    if not d:return None
    return dict(n=len(d),med=sorted(d)[len(d)//2],max=max(d),over50=sum(1 for x in d if x>50),over33=sum(1 for x in d if x>33.4),fps=round(1000*len(d)/sum(d),1))
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    cdp=c.new_cdp_session(pg);w(1500)
    L=cdp.send('LayerTree.enable')
    info=ev("JSON.stringify({el:document.querySelectorAll('*').length,an:document.getAnimations().length})")
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':6});w(600)
    ev(MIS);w(400)
    cdp.send('Tracing.start',{'categories':'cc,benchmark,devtools.timeline,disabled-by-default-devtools.timeline,blink.user_timing','transferMode':'ReturnAsStream'})
    t0=ev("performance.now()-__R.t0")
    pg.locator('#mSfi').tap(no_wait_after=True)
    w(5200)
    info2=ev("JSON.stringify({el:document.querySelectorAll('*').length,an:document.getAnimations().filter(a=>a.playState==='running').length,pronto:!!document.querySelector('.zfd.ok,.zba.ok')})")
    t1=ev("performance.now()-__R.t0")
    bk=pg.locator('.zfd .bk, .zba .bk').first
    bk.tap(no_wait_after=True);w(2200)
    t2=ev("performance.now()-__R.t0")
    ev("__R.stop=1;0")
    cdp.send('Tracing.end')
    ev_done=[]
    cdp.on('Tracing.tracingComplete',lambda x:ev_done.append(x))
    for _ in range(100):
        if ev_done:break
        w(100)
    h=ev_done[0]['stream'];buf=b''
    import base64
    while True:
        r=cdp.send('IO.read',{'handle':h,'size':1<<20});d=r['data'];buf+=base64.b64decode(d) if r.get('base64Encoded') else d.encode()
        if r.get('eof'):break
    T=json.loads(buf);T=T['traceEvents'] if isinstance(T,dict) else T
    R=json.loads(ev("JSON.stringify(__R)"))
    out=dict(vista=[W,H],prima=json.loads(info),dopo=json.loads(info2))
    out['andata_0_1300']=stat(R['f'],t0,t0+1300);out['andata_tutta']=stat(R['f'],t0,t0+3800);out['ritorno']=stat(R['f'],t1,t1+1100)
    out['compiti_lunghi_andata']=[x for x in R['lt'] if t0-50<=x[0]<t0+3800];out['compiti_lunghi_ritorno']=[x for x in R['lt'] if t1-50<=x[0]<t1+1300]
    # traccia: somma per tipo durante l'andata
    ts=[x for x in T if x.get('name')=='EventDispatch' and x.get('args',{}).get('data',{}).get('type') in('pointerup','click','touchend')]
    base=ts[0]['ts'] if ts else min(x['ts'] for x in T if x.get('ts'))
    agg={};
    for x in T:
        if x.get('ph')=='X' and base<=x['ts']<base+3.8e6*1 and x['name'] in('Layout','UpdateLayoutTree','Paint','PrePaint','Layerize','Commit','RasterTask','ImageDecodeTask','Decode Image','FunctionCall','EvaluateScript','ParseHTML','Decode LazyPixelRef','CompositeLayers','UpdateLayer','PaintImage','Animation','HitTest'):
            a=agg.setdefault(x['name'],[0,0,0]);a[0]+=1;a[1]+=x.get('dur',0)/1000;a[2]=max(a[2],x.get('dur',0)/1000)
    out['traccia_andata']={k:[v[0],round(v[1]),round(v[2])] for k,v in sorted(agg.items(),key=lambda z:-z[1][1])}
    # fotogrammi del compositore
    fr={}
    for x in T:
        if x.get('name')=='PipelineReporter' and x.get('ph') in('b','e'):
            a=x.get('args',{}).get('chrome_frame_reporter',{})
            if 'state' in a and base<=x['ts']<base+3.8e6:fr[a['state']]=fr.get(a['state'],0)+1
    out['compositore_andata']=fr
    dl=[x for x in T if x.get('name')=='DrawFrame' and base<=x['ts']<base+3.8e6];dd=sorted((dl[i+1]['ts']-dl[i]['ts'])/1000 for i in range(len(dl)-1))
    if dd:out['disegni_andata']=dict(n=len(dd),med=round(dd[len(dd)//2],1),p95=round(dd[int(len(dd)*.95)],1),max=round(dd[-1],1),over50=sum(1 for v in dd if v>50))
    try:
        Ly=cdp.send('LayerTree.enable')
    except Exception:pass
    out['err']=e[:3]
    json.dump(out,open(f'tmp/{nome}_{W}.json','w'),indent=1);print(json.dumps(out,indent=1));b.close()
