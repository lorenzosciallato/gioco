from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':900,'height':200});pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500)
    n=['coppa','coppa1','coppa2','coppa3','premio','platino','squadra','penna','fischietto','cono']
    h=pg.evaluate("(n)=>window.__ev('['+n.map(x=>'zIco(\"'+x+'\",80)').join()+'].join(\"\")')",n);print(h[:300]);print(pg.evaluate("window.__ev('typeof zIco+\" \"+zIco.toString().slice(0,300)')"))
    pg.evaluate("h=>{document.body.innerHTML='<div style=\"background:#24603d;position:fixed;inset:0;display:flex\">'+h+'</div>'}",h);pg.wait_for_timeout(600);pg.screenshot(path='par/o/ico.png');b.close()
