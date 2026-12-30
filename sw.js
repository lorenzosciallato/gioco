// tiene il gioco sul telefono. A ogni apertura chiede solo un foglietto (versione.json) con le impronte dei file: riscarica quelli cambiati, il resto e' gia' qui
const DEP='seriez',BASE=new URL('./',self.location).href;let V=null,VP=null;
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const chiave=n=>BASE+n+(V&&V[n]?'?i='+V[n]:'');
async function versione(rete){const c=await caches.open(DEP);if(rete){try{const a=new AbortController(),t=setTimeout(()=>a.abort(),4000),r=await fetch(BASE+'versione.json?t='+Date.now(),{cache:'no-store',signal:a.signal});if(r.ok){const j=await r.json();clearTimeout(t);V=j;await c.put(BASE+'versione.json',new Response(JSON.stringify(j)));pulisci(c);return;}}catch(e){}}
  if(!V){const r=await c.match(BASE+'versione.json');if(r)V=await r.json();}}
async function pulisci(c){const buone=new Set(Object.keys(V).map(chiave));for(const k of await c.keys())if(k.url.startsWith(BASE)&&k.url!==BASE+'versione.json'&&k.url!==VECCHIO&&!buone.has(k.url))await c.delete(k);}
const VECCHIO=BASE+'ultimo-buono';
async function prendi(n){const c=await caches.open(DEP),k=chiave(n);let r=await c.match(k);if(r)return r;
  try{r=await fetch(BASE+n,{cache:'no-cache'});if(r.ok&&V&&V[n])try{const t=r.clone(),u=n==='index.html'?r.clone():null;await c.put(k,t);if(u)await c.put(VECCHIO,u);}catch(e){}return r;}catch(e){if(n==='index.html'){r=await c.match(VECCHIO);if(r)return r;}throw e;}}
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET')return;
  if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){e.respondWith((async()=>{const c=await caches.open('caratteri'),r=await c.match(e.request,{ignoreVary:true});if(r)return r;const q=await fetch(e.request);if(q.ok||q.type==='opaque')c.put(e.request,q.clone());return q;})());return;}
  if(!u.href.startsWith(BASE)||e.request.headers.get('range'))return;let n=decodeURIComponent(u.pathname.slice(new URL(BASE).pathname.length));if(n==='versione.json'||n==='sw.js')return;
  if(e.request.mode==='navigate'){e.respondWith((async()=>{await versione(true);return prendi('index.html');})());return;}
  e.respondWith((async()=>{if(!V)await(VP||(VP=(async()=>{await versione(false);if(!V)await versione(true);VP=null;})()));return prendi(n||'index.html');})());});
