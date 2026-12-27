import sys;sys.path.insert(0,'par')
from tuo import *
import collections
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;d=c.new_cdp_session(pg)
    T=lambda t,x,y=0:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    ev("CSL=1;carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));CAR.stars=40;CAR.energy=40;ZSNI=0;carHome();carNrg()");w(2500)
    L=[];d.on('Tracing.dataCollected',lambda x:L.extend(x['value']));D=[];d.on('Tracing.tracingComplete',lambda x:D.append(1));d.send('Emulation.setCPUThrottlingRate',{'rate':4});d.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
    pg.evaluate("window.__f=[];window.__g=1;(function g(t){__f.push(t);if(__g)requestAnimationFrame(g)})(0)")
    for y in(230,480):
        for a,z in((290,90),(90,290)):
            T('touchStart',a,y)
            for i in range(1,16):T('touchMove',a+(z-a)*i/15,y);w(14)
            T('touchEnd',0);w(700)
    f=pg.evaluate("__g=0,__f.slice(3)");d.send('Tracing.end')
    while not D:w(100)
    g=[round(f[i]-f[i-1]) for i in range(1,len(f))];print('fotogrammi',len(g),collections.Counter(17 if x<20 else 33 if x<40 else 50 if x<60 else 99 for x in g))
    t=collections.Counter()
    for x in L:
        if x.get('dur') and x['name'] in('Paint','RasterTask','UpdateLayoutTree','Layout','FunctionCall','Layerize','Commit','GPUTask','PrePaint'):t[x['name']]+=x['dur']/1000
    print({k:round(v) for k,v in t.items()},e);b.close()
