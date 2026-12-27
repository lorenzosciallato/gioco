from playwright.sync_api import sync_playwright
import json,sys,collections
dove=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-gpu-rasterization']);ctx=b.new_context(viewport={'width':360,'height':635},device_scale_factor=2);pg=ctx.new_page();c=ctx.new_cdp_session(pg)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2500)
    if dove=='locura':
        pg.locator('#zTap').click();pg.wait_for_timeout(9500)
    ev=[];c.on('Tracing.dataCollected',lambda d:ev.extend(d['value']));done=[]
    c.on('Tracing.tracingComplete',lambda d:done.append(1))
    c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    c.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline,v8.execute,blink.user_timing,disabled-by-default-v8.cpu_profiler','transferMode':'ReportEvents'})
    pg.evaluate("window.__t0=performance.now();performance.mark('via');window.__f=[];(function g(){window.__f.push(performance.now()-window.__t0);requestAnimationFrame(g)})()")
    if dove=='logo':pg.locator('#zTap').click()
    else:pg.locator('#mNew').click()
    if len(sys.argv)>3:pg.wait_for_timeout(int(sys.argv[3]));pg.mouse.click(180,300)
    pg.wait_for_timeout(int(sys.argv[2]))
    f=pg.evaluate("window.__f");c.send('Tracing.end')
    while not done:pg.wait_for_timeout(200)
    g=[(round(f[i-1]),round(f[i]-f[i-1])) for i in range(1,len(f)) if f[i]-f[i-1]>70];print('scatti',g[:40])
    t0=[e['ts'] for e in ev if e['name']=='via'][0]
    H=collections.defaultdict(lambda:collections.Counter())
    for e in ev:
        if e.get('dur') and e['ts']>t0 and e['name'] in('Paint','ImageDecodeTask','Decode Image','RasterTask','Rasterize','UpdateLayer','Layerize','PrePaint','Commit','FunctionCall','FireAnimationFrame','Layout','UpdateLayoutTree','GPUTask','Decode LazyPixelRef','Draw LazyPixelRef'):H[int((e['ts']-t0)/200000)][e['name']]+=e['dur']/1000
    for k in sorted(H):
        r={a:round(v) for a,v in H[k].items() if v>8}
        if r:print(k*200,r)
    b.close()
