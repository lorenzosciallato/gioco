import sys
from playwright.sync_api import sync_playwright
for W,H in((390,844),(360,640),(1084,700)):
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1);ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q);pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8000);ev("zScene('m2',0);0");pg.wait_for_timeout(900)
    ev("ZMNI.g={n:4,t:performance.now()};zMini('g');0");pg.wait_for_function("window.__ev('!!(ZMAI&&ZMAI.prova)')",timeout=30000)
    r=pg.evaluate("""()=>new Promise(f=>{const c=document.querySelector('.zmini [data-z=cb]'),q=c.parentNode;let m=0,n=0,z=1,t0=performance.now();const g=()=>{const a=c.getBoundingClientRect(),b=q.getBoundingClientRect();if(c.style.transform){n++;const v=Math.max(a.left-b.left,a.top-b.top,b.right-a.right,b.bottom-a.bottom);if(v>m)m=v;z=Math.max(z,a.width/b.width);}performance.now()-t0<9000?requestAnimationFrame(g):f([m,n,z])};g()})""");print(W,H,'bordo scoperto max px',r)
