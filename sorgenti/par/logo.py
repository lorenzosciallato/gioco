from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':635});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:200]))
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2500);pg.locator('#zTap').click()
    for i in range(12):pg.wait_for_timeout(330);pg.screenshot(path=f'par/o/L{i}.png')
    pg.wait_for_timeout(4000);pg.screenshot(path='par/o/L12.png');print(e);b.close()
