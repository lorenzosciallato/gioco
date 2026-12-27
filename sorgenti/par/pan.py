from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':640},device_scale_factor=1.5);e=[];pg.on('pageerror',lambda x:e.append(str(x)))
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mSingle').click();pg.wait_for_timeout(1000);pg.locator('#ziPv').click();pg.wait_for_timeout(900);pg.locator('[data-f="4"]').click();pg.wait_for_timeout(300);bb=pg.locator('#zpBk').bounding_box();print(bb['y']+bb['height'],e);pg.screenshot(path='par/pan.png');b.close()
