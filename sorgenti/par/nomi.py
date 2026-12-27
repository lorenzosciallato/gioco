from playwright.sync_api import sync_playwright
J="""(()=>{const N=[...new Set([...Object.keys(CT_ALL),...Object.keys(XT)])],g=document.createElement('canvas').getContext('2d'),out=[];let n=0,mn=99,mc=99,due=0;
for(const W of [320,344,360,375,390,412,431,480])for(const s of N){n++;const m=Math.min(W*.4,2*W*.2-28),[T,f]=zRighe(g,s,m,21,17,15.5);g.font='400 '+f+'px '+AFONT;const w=Math.max(...T.map(t=>g.measureText(t).width));if(w+4>2*W*.2-14||f<11)out.push([W,s,Math.round(w),f]);mn=Math.min(mn,f);
 const [T2,f2]=zRighe(g,s,W-52,50,38,29);g.font='400 '+f2+'px '+AFONT;const w2=Math.max(...T2.map(t=>g.measureText(t).width));if(w2>W-40||(T2.length>1?f2*2.05:f2)>86)out.push(['sip',W,s,Math.round(w2),f2]);mc=Math.min(mc,f2);if(T2.length>1)due++;}
return JSON.stringify({prove:n,nomi:N.length,coppie:N.length*(N.length-1),minAlto:mn,minSip:mc,due,fuori:out.slice(0,20),q:out.length,font:document.fonts.check('20px Anton')})})()"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':780});pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(2000);print(pg.evaluate('(c)=>window.__ev(c)',J));b.close()
