from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':635},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]))
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(9000);pg.locator('#mNew').click();
    pg.evaluate("window.__f=[];window.__d=[];(function g(t){__f.push(t);requestAnimationFrame(g)})(0);{const o=CanvasRenderingContext2D.prototype.drawImage;}0")
    pg.wait_for_function("document.body.innerText.toUpperCase().includes('SCEGLI LA REGIONE')",timeout=30000);pg.wait_for_timeout(1500)
    pg.screenshot(path='par/o/l0.png');pg.evaluate("window.__k=performance.now()")
    pg.mouse.click(180,300);pg.wait_for_function("document.body.innerText.toUpperCase().includes('CATEGORIA')",timeout=20000);print('tagl',pg.evaluate("performance.now()-__k"))
    pg.wait_for_timeout(400);pg.screenshot(path='par/o/l1.png');pg.wait_for_timeout(3000);pg.screenshot(path='par/o/l2.png')
    print(pg.evaluate("__f.map((v,i)=>[Math.round(v-__k),Math.round(v-__f[i-1])]).filter(x=>x[0]>0&&x[0]<4000).map(x=>x.join(':')).join(' ')"));print(e);b.close()
