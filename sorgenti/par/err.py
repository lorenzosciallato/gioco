from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda x:print(str(x)[:300],(x.stack or '')[:500]));pg.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0);pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2500)
