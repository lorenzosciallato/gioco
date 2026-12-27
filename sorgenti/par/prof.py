from playwright.sync_api import sync_playwright
import collections
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':360,'height':635},device_scale_factor=2);pg=ctx.new_page();c=ctx.new_cdp_session(pg)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mNew').click()
    pg.wait_for_function("document.body.innerText.toUpperCase().includes('SCEGLI LA REGIONE')",timeout=30000);pg.wait_for_timeout(1500);c.send('Profiler.enable');pg.mouse.click(180,300);pg.wait_for_function("document.body.innerText.toUpperCase().includes('CATEGORIA')",timeout=20000)
    c.send('Profiler.start');pg.wait_for_timeout(1300);r=c.send('Profiler.stop')['profile'];d=r['timeDeltas'];n={x['id']:x for x in r['nodes']};t=collections.Counter()
    for s,q in zip(r['samples'],d):f=n[s]['callFrame'];t[(f['functionName'],f['url'][-12:],f['lineNumber'],f['columnNumber'])]+=q/1000
    for k,v in t.most_common(14):print(round(v),k)
    b.close()
