// ================= L'ENTRATA E I PULSANTI DEGLI IMPREVISTI =================
// è proprio il pulsante Gioca, col suo anello dell'energia, che si allarga fino a diventare un oblò sulla scena e poi riempie lo schermo.
// Alla fine torna indietro, alla sua misura e al suo posto
const zsTagl=(r,x,y)=>'circle('+Math.max(0,r).toFixed(1)+'px at '+x.toFixed(1)+'px '+y.toFixed(1)+'px)';
function zsGioca(){const q=UI.querySelector('.hx .hxr');if(!q||q.closest('.zghost'))return null;for(const a of q.getAnimations())a.finish();const R=stage.getBoundingClientRect(),g=q.querySelector('.hxgo').getBoundingClientRect(),z=parseFloat(UI.style.zoom)||1,W=R.width,H=R.height,b=q.getBoundingClientRect();if(!b.width)return null;
  const c=document.createElement('div');c.className='hx zsgio';c.setAttribute('aria-hidden','true');c.style.cssText='position:absolute;z-index:9;pointer-events:none;left:'+(b.left-R.left)/z+'px;top:'+(b.top-R.top)/z+'px;width:'+b.width/z+'px;height:'+b.height/z+'px';const k=q.cloneNode(true);k.style.cssText='position:absolute;inset:0;width:100%;height:100%';for(const x of k.querySelectorAll('[id]'))x.removeAttribute('id');const h=k.querySelector('.hal');if(h)h.remove();k.querySelector('.val').style.transition='none';c.appendChild(k);UI.appendChild(c);q.style.visibility='hidden';
  const r=g.width/2,x=b.left+b.width/2-R.left,y=b.top+b.height/2-R.top;return {q,c,k:k.querySelector('.hxgo'),z,W,H,r,x,y,ox:W/2,oy:H*((ZSCN.S&&ZSCN.S.oy)||.64),or:Math.min(W*.4,H*.27),max:Math.hypot(W,H)*.72};}
// un movimento solo, senza mai fermarsi: il raggio segue una curva continua (punti: tempo, raggio, velocità) e tutto il resto nasce da lì
const zsCurva=(P,u)=>{let i=0;while(i<P.length-2&&u>P[i+1][0])i++;const [a,x,m]=P[i],[b,y,n]=P[i+1],h=b-a,t=Math.max(0,Math.min(1,(u-a)/h)),q=t*t,w=q*t;return (2*w-3*q+1)*x+(w-2*q+t)*h*m+(3*q-2*w)*y+(w-q)*h*n;};
const zsDolce=(a,b,u)=>{const t=Math.max(0,Math.min(1,(u-a)/(b-a)));return t*t*t*(t*(6*t-15)+10);};
// il cerchio resta fermo a centrocampo. Se c'è il pannello, la scena e il verde sono già al loro posto: si parte da vicino e si allarga, senza su e giù
function zsMoto(c,P,buco,el,D){const S=ZSCN.S,su=S&&S.pan.v>.5,A=[],B=[],N=72,z0=su?1.12:1,fu=su&&S.fuoco,d0=fu?(c.y-S.fuoco*c.H)*z0:su?Math.max(0,c.y+c.or*.97-(c.y+z0*(c.H-S.ph-c.y))):c.y-c.oy,l0=Math.log(c.or),l1=su?Math.log(c.max*.85):Math.log(c.H-c.y);el.style.transformOrigin=c.x+'px '+c.y+'px';
  for(let i=0;i<=N;i++){const u=i/N,r=c.r*Math.exp(zsCurva(P,u)),h=r*.945*buco(u),e=zsDolce(l0,l1,Math.log(r)),z=1+(z0-1)*(1-e);let d=d0*(1-e);if(fu)d=Math.min(d,Math.max(0,z*c.y-h-2));if(!su)d=Math.max(d,Math.min(0,c.y+Math.max(h,c.or)-c.H));
    A.push({transform:'scale('+(r/c.r).toFixed(4)+')'});B.push({clipPath:zsTagl(h/z,c.x,c.y-d/z),transform:'translateY('+d.toFixed(2)+'px) scale('+z.toFixed(4)+')'});}
  c.c.animate(A,{duration:D,fill:'both'});el.animate(B,{duration:D,fill:'both'});}
const zsSfondo=(c,K,D)=>{const h=c.q.closest('.zcol');if(!h)return null;{const a=h.getBoundingClientRect(),b=stage.getBoundingClientRect();h.style.transformOrigin=(c.x-a.left+b.left)/c.z+'px '+(c.y-a.top+b.top)/c.z+'px';}return h.animate(K,{duration:D,fill:'both'});};
function zsScritta(c,su,d,ms){const o=su?[0,1]:[1,0];for(const x of c.k.children)za(x,[{opacity:o[0]},{opacity:o[1]}],{duration:ms,delay:d,fill:'both',easing:'ease-in-out'});c.k.animate(o.map(q=>({color:'rgba(255,255,255,'+q+')'})),{duration:ms,delay:d,fill:'both',easing:'ease-in-out'});}
function zsApre(el){const c=ZCALM?null:zsGioca();if(!c){el.style.clipPath='';if(!ZCALM)za(el,[{opacity:0},{opacity:1}],{duration:260});return Promise.resolve();}
  const D=1150,m=Math.log(c.or/c.r),f=Math.log(c.max*1.3/c.r);el.style.zIndex=5;
  zsMoto(c,[[0,0,0],[.1,-.085,0],[.4,m-.05,.42],[.62,m+.075,.85],[1,f,(f-m)*3.1]],u=>zsDolce(.13,.43,u),el,D);zsScritta(c,0,50,170);
  zsSfondo(c,[{scale:1,opacity:1,easing:'cubic-bezier(.4,0,.3,1)'},{scale:1.12,opacity:0,offset:.55},{scale:1.16,opacity:0}],D);
  zNota(260,620,.24,.07,'sine');zVib(12);return new Promise(ok=>setTimeout(()=>{for(const q of el.getAnimations())q.cancel();el.style.clipPath='';el.style.zIndex=1;c.c.remove();ok();},D));}
function zsChiude(el,fine){if(ZCALM){fine();el.remove();return;}el.style.zIndex=5;requestAnimationFrame(()=>{const c=zsGioca();
  if(!c){const v=za(el,[{opacity:1},{opacity:0}],{duration:300,fill:'both'});setTimeout(()=>{fine();el.remove();},300);return;}
  const D=1080,m=Math.log(c.or/c.r),f=Math.log(c.max*1.3/c.r);
  zsMoto(c,[[0,f,-(f-m)*3.6],[.34,m+.075,-.75],[.52,m-.03,-.5],[.82,-.05,-.35],[.91,.03,0],[1,0,0]],u=>1-zsDolce(.5,.8,u),el,D);zsScritta(c,1,D*.72,190);
  const h=zsSfondo(c,[{scale:1.12,opacity:0},{scale:1.1,opacity:0,offset:.38,easing:'cubic-bezier(.3,0,.2,1)'},{scale:1,opacity:1,offset:.86},{scale:1,opacity:1}],D);
  zNota(560,230,.24,.06,'sine');setTimeout(()=>zTock(6,.14),D*.82);setTimeout(()=>{c.q.style.visibility='';c.c.remove();if(h)h.cancel();fine();el.remove();},D);});}
// i pulsanti: due cerchi come Gioca. Quello che tocchi si riempie, l'altro sparisce
const zsLet=t=>{const w=t.split(/\s+/),m=Math.max(...w.map(x=>x.length));return Math.min(w.length>2?16.5:w.length>1?20:29,118/m).toFixed(1);};   // la scritta sta sempre dentro il cerchio
const zsTasto=(id,t,si)=>'<button class="zsct '+(si?'si':'')+'" id="'+id+'" style="--g:'+zsLet(t)+'cqw"><svg viewBox="0 0 100 100"><circle class="f" cx="50" cy="50" r="47"/><circle class="a" cx="50" cy="50" r="47"/></svg><i></i><b>'+t+'</b></button>';
// il pannello: il verde sale (o c'è già), si ferma, e solo dopo entrano le scritte, una alla volta
async function zsSu(){const S=ZSCN.S;if(!S)return;if(S.iris)await S.iris;if(S.pan.v<1)await ZSCN.tw(S.pan,{v:1},460,'o');}
const zsParole=(x,d,g)=>{x.innerHTML=(typeof zEs==='function'&&zEs()?zMxT(x.textContent):x.textContent).split(' ').map(w=>'<span class="zpw"><span>'+esc(w)+'</span></span>').join(' ');[...x.querySelectorAll('.zpw>span')].forEach((w,i)=>za(w,[{transform:'translateY(105%)',opacity:0},{transform:'none',opacity:1}],{delay:d+i*(g||55),duration:420}));return d+x.querySelectorAll('.zpw').length*(g||55);};
function zsFoglio(o){const S=ZSCN.S,z=parseFloat(UI.style.zoom)||1,giu=!!S&&S.pan.v<.02,gia=o.t&&zsFoglio.t===o.t&&!!UI.querySelector('.zvp');zsFoglio.t=o.t;st='hub';ZDIR='';
  frame((o.t||o.k?'<div class="zh"><div class="zht">'+(o.k?'<small>'+o.k+'</small>':'')+(o.t?'<h1>'+o.t+'</h1>':'')+'</div></div>':'')+(o.f?'<p class="zfr">'+esc(o.f)+'</p>':'')+(o.x||[]).map(t=>'<p class="zp1">'+t+'</p>').join('')+(o.R&&o.R.length?'<div class="zc tight">'+o.R.join('')+'</div>':'')+(o.b?'<div class="zg2 zcir">'+o.b.map((t,i)=>zsTasto('zs'+i,t,i===o.b.length-1)).join('')+'</div>':''));
  for(const g of UI.querySelectorAll('.zghost'))g.remove();const p=UI.querySelector('.zsheet');p.classList.add('zvp');if(o.R)p.classList.add('con');for(const a of p.getAnimations())a.cancel();if(S){p.style.height=S.ph/z+'px';const bd=p.querySelector('.zbd'),n=Math.min(S.H*.72,(p.scrollHeight+(bd?bd.scrollHeight-bd.clientHeight:0))*z);if(n>S.ph+2){if(giu)S.ph=n;else ZSCN.tw(S,{ph:n},340,'io');p.style.height=n/z+'px';}if(giu)ZSCN.tw(S.pan,{v:1},460,'o');}
  let d=gia?0:giu?520:120;const e=(x,k,w)=>x&&za(x,k,w);if(!gia){e(p.querySelector('.zem'),[{transform:'scaleX(0)'},{transform:'none'}],{delay:giu?380:0,duration:480});const k=p.querySelector('.zht small');if(k){e(k,[{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0 0 0)'}],{delay:d,duration:320});d+=160;}const h=p.querySelector('h1');if(h)d=zsParole(h,d,75)+120;}
  const f=p.querySelector('.zfr');if(f&&!o.ferma)d=zsParole(f,d,75)+(o.R?1100:120);if(o.dopo)d=Math.max(d,o.dopo);for(const w of p.querySelectorAll('.zp1,.zr')){e(w,[{opacity:0,transform:'translateY(-10px)'},{opacity:1,transform:'none'}],{delay:d,duration:420});d+=110;}
  const B=[...p.querySelectorAll('.zsct')];if(!gia)B.forEach((b,i)=>e(b,[{opacity:0,transform:'scale(.4)'},{opacity:1,transform:'none'}],{delay:d+80+i*90,duration:480,easing:ESP}));if(!gia&&!ZCALM){for(const b of B)b.disabled=true;setTimeout(()=>{for(const b of B)if(!b.classList.contains('ok'))b.disabled=false;},d+200);}   // finché non si vedono non si possono premere
  return {p,B,d};}
function zsScegli(B){return new Promise(ok=>B.forEach((b,i)=>{b.onclick=()=>{for(const q of B)q.disabled=true;zVib(14);zTock(8,.2);b.classList.add('ok');for(const q of B)if(q!==b)za(q,[{transform:'none',opacity:1},{transform:'scale(.3)',opacity:0}],{duration:210,easing:'cubic-bezier(.5,-.3,.7,.4)',fill:'both'});za(b,[{transform:'none'},{transform:'scale(.9)',offset:.3},{transform:'scale(1.07)',offset:.75},{transform:'none'}],{duration:330});setTimeout(()=>ok(i),ZCALM?0:330);};}));}
const zsPronto=async()=>{const S=ZSCN.S;if(S&&S.iris)await S.iris;if(S&&S.pan.v>=.02&&S.pan.v<1)await zsSu();};
async function zsP(o){await zsPronto();return zsScegli(zsFoglio(o).B);}
function zsTesto(ms){const p=UI.querySelector('.zvp');if(!p)return Promise.resolve();zsFoglio.t='';for(const x of p.querySelectorAll('.zem,.zh,.zfr,.zp1,.zc,.zcir'))za(x,[{opacity:1},{opacity:0}],{duration:ms||150,fill:'both'});return new Promise(k=>setTimeout(()=>{if(p.isConnected)UI.replaceChildren();k();},ZCALM?0:ms||150));}
// il pannello se ne va e la scena si prende tutto lo schermo
async function zsVia(){const S=ZSCN.S;await zsTesto(150);if(S&&S.pan.v>0)await ZSCN.tw(S.pan,{v:0},420,'io');}
const zsRiga=C=>([k,d])=>{const e=k==='nrg',v=Math.round(e?C.energy:k==='pot'?C.sk.power:C.rel[k]||0);return zRow({label:e?'Energia':k==='pot'?'Potenza':k==='sk'?'Abilità':esc(rln(C,k)),value:d?(d>0?'+':'−')+Math.abs(d)+(k==='sk'||k==='pot'?'':'%'):'intatta',valCol:d?(d>0?'var(--green)':'var(--red)'):'',bar:k==='sk'?null:v,barCol:e?zEnergyCol(v):v>=50?'var(--green)':v>=25?'var(--gold)':'var(--red)'});};
async function zsE(C,t,R,o){o=o||{};await zsPronto();carSave();await zsScegli(zsFoglio({t,k:o.k,f:o.f,ferma:o.fatta,dopo:o.dopo,x:o.x?[o.x]:[],R:R.map(zsRiga(C)),b:['Continua']}).B);}
// una frase detta da qualcuno: il pannello è fermo, si legge con calma
async function zsDice(chi,t,ms){await zsTesto(130);await zsSu();const r=zsFoglio({k:chi,f:t});await ZSCN.att(r.d+(ms||500+t.length*42));}
