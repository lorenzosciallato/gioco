# monta la cartella del sito-app: il gioco + icona + foglietto delle impronte
import json,os,shutil,hashlib,sys
W='/home/claude/sz/';D=sys.argv[1].rstrip('/')+'/';os.makedirs(D,exist_ok=True)
U=json.load(open(W+'cat/usati.json'));s=open(W+'pub/index.html',encoding='utf8').read()
T='<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icona-192.png"><link rel="apple-touch-icon" href="icona-180.png"><meta name="theme-color" content="#7d9c70"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Serie Z"><script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).catch(()=>{});'
# quando c'e' rete il telefono si prende da solo tutto il resto, un file alla volta: cosi' senza rete funziona ogni cosa
T+='(()=>{if(!("serviceWorker" in navigator)||!window.caches)return;const P=ms=>new Promise(r=>setTimeout(r,ms));let su=0;const tutto=async()=>{if(su||!navigator.onLine)return;su=1;try{await navigator.serviceWorker.ready;for(let i=0;i<40&&!navigator.serviceWorker.controller;i++)await P(500);if(!navigator.serviceWorker.controller)return;const V=await(await fetch("versione.json",{cache:"no-store"})).json(),B=new URL("./",location.href).href,c=await caches.open("seriez"),H=new Set((await c.keys()).map(k=>k.url));let manca=0;for(const n in V){if(H.has(B+n+"?i="+V[n]))continue;while(document.hidden)await P(1500);if(!navigator.onLine)return;try{await(await fetch(n)).arrayBuffer();}catch(e){manca++;await P(3000);}await P(60);}for(const l of document.querySelectorAll("link[rel=stylesheet][href*=googleapis]"))try{const t=await(await fetch(l.href)).text();for(const m of t.matchAll(/\\/\\* latin \\*\\/[^}]*?url\\(([^)]+)\\)/g))await fetch(m[1]);}catch(e){}window.__tutto=!manca;if(manca)setTimeout(tutto,60000);}catch(e){}finally{su=0;}};addEventListener("load",()=>setTimeout(tutto,6000));addEventListener("online",()=>setTimeout(tutto,3000));})();</script>'
i=s.index('</head>');s=s[:i]+T+s[i:]
open(D+'index.html','w',encoding='utf8').write(s)
for n in U:shutil.copyfile(W+'pub/'+n,D+n)
A=['icona-180.png','icona-192.png','icona-512.png','icona-tonda-512.png','manifest.webmanifest']
for n in A+['sw.js']:shutil.copyfile(W+'app/'+n,D+n)
open(D+'.nojekyll','w').close()
V={n:hashlib.md5(open(D+n,'rb').read()).hexdigest()[:10] for n in ['index.html']+U+A};json.dump(V,open(D+'versione.json','w'),separators=(',',':'));print('sito',len(V),'file',round(sum(os.path.getsize(D+n) for n in V)/1e6,1),'MB')
