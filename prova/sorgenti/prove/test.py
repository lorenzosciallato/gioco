import sys;sys.path.insert(0,'par')
from vero import *
exec(open('cat/rompi2.py').read().split('with sync_playwright')[0].split('from vero import *')[1])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=2);pg=c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.on('console',lambda m:e.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text else None);pg.route('**/fonts.g*/**',fo);pg.goto('http://localhost:8134/prova_tel.html');pg.wait_for_timeout(4000);pg.screenshot(path='cat/p0.png')
    for q in ('[data-n="1"]','[data-s="incinta"]','[data-n="3"]','[data-s="cane"]','[data-g="1"]','[data-g="4"]','[data-s="nota"]','[data-s="proposta"]','[data-s="amante"]','[data-s="divorzio"]','[data-s="carte"]','[data-s="arretrato"]','[data-s="presa"]','[data-s="mingh"]','[data-s="nonna"]','[data-s="ko"]','[data-s="bimbi"]','[data-s="poker"]','[data-s="sagra"]','[data-s="trasloco"]','[data-s="radio"]','[data-s="losco"]'):
        pg.tap('#pv '+q);n=0
        for k in range(300):
            pg.wait_for_timeout(500)
            if False and k==14:pg.screenshot(path='cat/p1.png')
            if pg.evaluate("!document.querySelector('#pv').classList.contains('via')"):break
            pg.evaluate("(()=>{const B=[...document.querySelectorAll('.zvp .zsct,.zmm .dn')].filter(x=>x.closest('.zmm')?/Scegli|Ancora/.test(document.getElementById('mmT').textContent):!x.disabled&&!x.classList.contains('ok'));if(B.length)B[B.length-1].click()})()")
        print(q,k/2,e,flush=True)
    pg.tap('#pv .n');pg.wait_for_timeout(1500);pg.screenshot(path='cat/p2.png');pg.tap('#pvt');pg.wait_for_timeout(500);print(pg.evaluate("document.querySelector('#pv').className"),e);b.close()
