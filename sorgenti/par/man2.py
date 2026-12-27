from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2.6);pg=c.new_page();d=c.new_cdp_session(pg);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2500)
    ev("(()=>{const o=zManAt;zManAt=t=>{if(t>=0&&!window.__h){window.__h=1;performance.mark('colpo')}o(t)}})()")
    L=[];d.on('Tracing.dataCollected',lambda x:L.extend(x['value']));D=[];d.on('Tracing.tracingComplete',lambda x:D.append(1))
    d.send('Emulation.setCPUThrottlingRate',{'rate':4});d.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline,blink.user_timing,toplevel','transferMode':'ReportEvents'})
    pg.locator('#zTap').click();pg.wait_for_timeout(6500);d.send('Tracing.end')
    while not D:pg.wait_for_timeout(100)
    t0=[e['ts'] for e in L if e['name']=='colpo'][0]
    for x in sorted(((e['ts']-t0)/1000,e['dur']/1000,e['name'],str(e.get('args',{}))[:170]) for e in L if e.get('dur',0)>5000 and -100000<e['ts']-t0<1100000):
        if 'Task' in x[2] and x[2]!='ImageDecodeTask' and x[2]!='RasterTask':continue
        print(round(x[0]),round(x[1]),x[2],x[3])
    b.close()
