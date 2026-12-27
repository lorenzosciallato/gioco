import re,json,shutil
b=open('sch/a3/index.html',encoding='utf8').read()
def r(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
r('<title>Menu con vista larga</title>','<title>Serie Z — Il calcio partendo dal basso</title>')
b=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Serie Z, gioco di carriera calcistica per telefono: parti dalla Terza Categoria e provi ad arrivare in Serie A. Si tira e si passa trascinando il dito e colpendo il pallone al momento giusto; fuori dal campo ci sono allenamenti, soldi, sponsor, negozio e vita privata. Menu illustrato con paesaggio di campagna, musica e impostazioni di difficoltà e volume.">',b,1)
# pulsanti del menu
# musica: accompagna le schermate, tace in partita
r("  const vol=()=>{if(!A)return;mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus),A.currentTime,.03);","  let amb=1;const scena=v=>{if(v===amb||!A)return;amb=v;mus.gain.cancelScheduledValues(A.currentTime);mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus)*v,A.currentTime,v?.5:.35);};\n  const vol=()=>{if(!A)return;mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus)*amb,A.currentTime,.03);")
r("return {vol,verso,on,","return {scena,vol,verso,on,")
r("buildTexts();newMatch();\n","setInterval(()=>SND.scena(UI.style.display==='none'||(MATCH&&MATCH.started&&!MATCH.over&&st!=='hub')?0:1),200);\nbuildTexts();newMatch();\n")
# difficolta': Media = il gioco com'era; Facile e Difficile cambiano pallone, portiere, pressione e forza dell'avversario
r("const ROLL={","const zDif=(f,d)=>ZIMP.dif===0?f:ZIMP.dif===2?d:1;   // facile, difficile (media = 1)\nconst ROLL={")
r("const dur=ROLL[CATEGORIA]*rand(0.92,1.08);","const dur=ROLL[CATEGORIA]*zDif(1.18,.85)*rand(0.92,1.08);")
r("rand(-0.08,0.1))/KQ[CATEGORIA]","rand(-0.08,0.1))/(KQ[CATEGORIA]*zDif(.88,1.1))",2)
r("k.x+=k.dive*8.5*KQ[CATEGORIA]*f*dt","k.x+=k.dive*8.5*KQ[CATEGORIA]*zDif(.9,1.07)*f*dt")
r("2.6*KQ[CATEGORIA]*dt","2.6*KQ[CATEGORIA]*zDif(.9,1.07)*dt")
r("v=PRESS[CATEGORIA]*(1.15","v=PRESS[CATEGORIA]*zDif(.82,1.18)*(1.15")
r("STRDIFF=(me.str-op.str)/100-(C.hard?.09:0);","STRDIFF=(me.str-op.str)/100-(C.hard?.09:0)+(ZIMP.dif===0?.07:ZIMP.dif===2?-.07:0);")
# pulizia del riquadro di prova
b=re.sub(r"\n#zProva[^\n]*","",b);b=re.sub(r"\n@media\(max-height:700px\)\{#zProva[^\n]*","",b);b=re.sub(r"\n@keyframes zpr[^\n]*","",b)
r("@media(max-height:700px){#zProva div{min-height:29px!important}#zProva button{height:29px!important}}","")
r("setTimeout(()=>{const w=document.getElementById('zProva');if(w)w.classList.add('su');},ZCALM?0:4.5*ZBT);","")
i=b.index("const ZTAG=")+11;j=b.index(";\nconst ZSP",i);T=json.loads(b[i:j]);b=b[:i]+json.dumps({'frecce':T['frecce']},ensure_ascii=False)+b[j:]

# minigiochi nascosti: cinque tocchi sull'animale
r("{SND.verso(a+(1+ZVN[a]++%4));return;}});","{zSalta(a+(a===`g`?{100:0,194:1,284:3,426:2}[x0]:0));if(!zMini(a))SND.verso(a+(1+ZVN[a]++%4));return;}});")
r("const ZVER={m1:","""const ZMGI={m:['mucca.js','ZMUCCA'],g:['galline.js','ZGALLINE'],d:['gatto.js','ZGATTO']},ZMNI={};let ZMAI=null;   // animale -> pezzo da caricare
function zCarica(a){const g=ZMGI[a];if(!g.p)g.p=new Promise((ok,no)=>{const s=document.createElement('script');s.src=g[0];s.onload=()=>ok(window[g[1]]);s.onerror=()=>{g.p=null;s.remove();no();};document.head.appendChild(s);});return g.p;}
function zMini(a){if(a==='d'&&ZCOST)return true;if(!ZMGI[a]||ZMAI)return !!ZMAI;const n=performance.now(),c=ZMNI[a]||(ZMNI[a]={n:0,t:0});c.n=n-c.t<2600?c.n+1:1;c.t=n;if(c.n===1)zCarica(a).catch(()=>{});if(c.n<5)return false;c.n=0;ZMAI=1;if(a==='d'){zGatto();return true;}
  // il minigioco sta dentro allo stesso schermo, sopra al disegno e sotto a logo e pulsanti: il campo non si muove, il resto esce
  const D=document.createElement('div');D.style.cssText='position:absolute;inset:0;z-index:0;visibility:hidden;pointer-events:auto;transition:opacity .4s';
  const N=UI.querySelector('.zmbtns'),Bt=N?[...N.children]:[],esce=g=>{if(!N)return;N.style.pointerEvents=UI.style.pointerEvents=g?'none':'';zSc.classList.toggle('gioca',g);
    if(g){za(zLg,[{translate:'0 0',opacity:1},{translate:'0 -60px',opacity:0}],{duration:380,easing:EI,fill:'forwards'});Bt.forEach((b,i)=>za(b,[{opacity:1,transform:'none'},{opacity:0,transform:'translateX(-90px)'}],{delay:i*45,duration:300,easing:EI,fill:'forwards'}));}
    else{zLg.getAnimations().forEach(a=>{if(a.effect.getKeyframes().some(k=>k.translate))a.cancel();});za(zLg,[{translate:'0 -46px',opacity:0},{translate:'0 0',opacity:1}],{duration:520,easing:EO});Bt.forEach((b,i)=>{b.getAnimations().forEach(a=>a.cancel());za(b,[{opacity:0,transform:'translateX(-70px)'},{opacity:1,transform:'none'}],{delay:i*70,duration:480,easing:EO,fill:'backwards'});});}};
  const via=()=>{D.v=1;zSc.querySelectorAll('img').forEach(i=>i.style.visibility='');D.style.opacity=0;esce(false);setTimeout(()=>{D.remove();ZMAI=null;},420);};
  zCarica(a).then(F=>{const im=zSc.querySelector('img:not(.nub)');if(ZMODE!=='scene'||!im){ZMAI=null;return;}im.after(D);const an=ZANI.m0,pz=new Image(),mi=new Image(),mu=new Image();pz.src=an.q;mi.src=an.i;mu.src=an.u;
    ZMAI=F(D,{ctx:SND.ctx,vol:()=>Math.min(1,zVol(ZIMP.fx)*1.6),pronto:()=>requestAnimationFrame(()=>{D.style.visibility='';esce(true);if(a==='g')setTimeout(()=>{if(ZMAI&&D.isConnected&&!D.v)im.style.visibility='hidden';},900);zSc.querySelectorAll('[data-ani]').forEach(x=>x.remove());}),esci:via,da:()=>({k:Math.max(stage.clientWidth/1290,stage.clientHeight/2293)*ZQ.s,d:ZQ.d,im,b:an.bq,p:pz,mi,mu,r:an.r,cielo:ZSKYC[ZSCENE]})});}).catch(e=>{ZMAI=null;});return true;}
// il cane e' un costume: il menu resta li', il gatto passa sopra al disegno
let ZCOST=null;{const z0=zScene;zScene=(n,ms)=>{if(ZCOST&&n!=='m1'){ZURL.m1=ZCOST;ZCOST=null;}return z0(n,ms);};}
function zGatto(){const via=()=>{ZMAI=null;};zCarica('d').then(F=>{const im=zSc.querySelector('img:not(.nub)');if(ZMODE!=='scene'||ZSCENE!=='m1'||!im){via();return;}const W=stage.clientWidth,H=stage.clientHeight,k=Math.max(W/1290,H/2293)*ZQ.s,d=Math.min(2,window.devicePixelRatio||1),c=document.createElement('canvas');
  c.className='nub';c.width=Math.round(W*d);c.height=Math.round(H*d);c.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';zSc.appendChild(c);const ox=W/2-1225*k,oy=H+ZQ.d-2293*k,dx=(W-ox)/k,O={k,d,ox,oy,dx,basso:Math.min(2125,(H-oy)/k),grande:1.35,passo:Math.min(1.2,Math.max(1,(dx-1392)/760))};
  ZMAI=F(c,Object.assign(O,{ctx:SND.ctx,vol:()=>Math.min(1,zVol(ZIMP.fx)*1.5),ok:()=>c.isConnected&&ZMODE==='scene'&&ZSCENE==='m1'&&zSc.style.opacity!=='0'&&!!document.getElementById('mCar'),fine:()=>{if(!c.isConnected||ZSCENE!=='m1'||!im.isConnected||!ZMAI||!ZMAI.uscito()){c.remove();ZMAI=null;return;}
    // il costume vuoto resta sul prato: entra nel disegno del menu, finche' non cambia lo sfondo
    const g=ZMAI,K=document.createElement('canvas');K.width=2450;K.height=2293;const x=K.getContext('2d');x.drawImage(im,0,0,2450,2293);g.timbro(x);K.toBlob(B=>{if(!B){c.remove();ZMAI=null;return;}const u=URL.createObjectURL(B),t=new Image();t.src=u;const f=()=>{if(ZSCENE==='m1'){ZCOST=ZURL.m1;ZURL.m1=u;im.src=u;}requestAnimationFrame(()=>requestAnimationFrame(()=>{c.remove();ZMAI=null;}));};t.decode?t.decode().then(f,f):t.onload=f;},'image/webp',.93);}}));}).catch(via);}
{const s=document.createElement('style');s.textContent='#zst .zsc .nub{transition:opacity .35s}#zst .zsc.gioca .nub{opacity:0}#zst .zsc{isolation:isolate}#zst .zsc .nub{z-index:1}';document.head.appendChild(s);}
const ZVER={m1:""")
ZA=open("g102/animali.json",encoding="utf8").read()
# il logo si anima e suona solo la prima volta, non a ogni ritorno al menu
r("zPose('hero',cam?760:560);zHit(cam?1500:1200,false);za(","zPose('hero',cam?760:560);za(")
# Locura piu' veloce, Italia compresa
r("{delay:i*14,duration:220,easing:EI,fill:'forwards'}));[Tt,Bk]","{delay:i*4,duration:150,easing:EI,fill:'forwards'}));[Tt,Bk]")
r('volo(qI,qG,C*2450)','volo(qI,qG,C*820)')
r("{delay:80+i*70,duration:420,easing:'cubic-bezier(.5,0,.75,.4)',fill:'forwards'}));za(zLg,[{translate:'0 0',opacity:1},{translate:'0 -46px',opacity:0}],{delay:120,duration:480,","{delay:i*35,duration:230,easing:'cubic-bezier(.5,0,.75,.4)',fill:'forwards'}));za(zLg,[{translate:'0 0',opacity:1},{translate:'0 -46px',opacity:0}],{delay:30,duration:260,")
r("{duration:1900,easing:'cubic-bezier(.5,0,.2,1)',fill:'both'}));","{duration:820,easing:'cubic-bezier(.45,0,.2,1)',fill:'both'}));")
r("N.style.visibility='hidden';},760);},C*820);","N.style.visibility='hidden';},340);},C*200);")
r('setTimeout(s,C*2530)','setTimeout(s,C*840)')
r('volo(qG,qF,C*1750)','volo(qG,qF,C*560)')
r("{delay:80+i*58,duration:560,easing:'cubic-bezier(.35,0,.3,1)'}","{delay:i*15,duration:340,easing:'cubic-bezier(.35,0,.3,1)'}")
r("setTimeout(()=>O.classList.add('ok'),C*1000);},C*1680);});","setTimeout(()=>O.classList.add('ok'),C*380);},C*200);});")
r("{duration:460});za(Bk,[{opacity:0,transform:'translateX(-26px)'},{opacity:1,transform:'none'}],{delay:80,duration:420});","{duration:280});za(Bk,[{opacity:0,transform:'translateX(-26px)'},{opacity:1,transform:'none'}],{delay:40,duration:260});")
r("{delay:140,duration:1250,easing:'cubic-bezier(.5,0,.2,1)',fill:'both'}));","{delay:60,duration:640,easing:'cubic-bezier(.45,0,.2,1)',fill:'both'}));")
r('{delay:640,duration:620,easing:EO});','{delay:320,duration:380,easing:EO});')
r('{delay:i*70,duration:560,easing:EO});});},ZCALM?0:560);','{delay:i*45,duration:360,easing:EO});});},ZCALM?0:280);')
r('setTimeout(()=>volo(qF,qI,1350),ZCALM?0:260);','setTimeout(()=>volo(qF,qI,640),ZCALM?0:100);')
r('},ZCALM?0:1640);','},ZCALM?0:745);')
r('},ZCALM?0:1960);','},ZCALM?0:1050);')
# passaggi: niente lampi verdi. il cielo viaggia insieme al paesaggio; la telecamera che si tuffa resta quella originale
r("zst.style.background=ZSKYC[n];","zst.style.background=zSc.style.background=ZSKYC[n];")
# la scena vecchia se ne va solo quando il disegno nuovo e' gia pronto
r("if(old.length&&ms){za(im,[{opacity:0},{opacity:1}],{duration:ms,easing:'ease'});}\n  setTimeout(()=>old.forEach(o=>o.remove()),old.length?(ms||0)+80:0);return im;}","if(!old.length)return im;im.style.visibility='hidden';let ok=0;const su=()=>{if(ok)return;ok=1;im.style.visibility='';if(ms)za(im,[{opacity:0},{opacity:1}],{duration:ms,easing:'ease'});setTimeout(()=>old.forEach(o=>o.remove()),(ms||0)+80);};(im.decode?im.decode():Promise.resolve()).then(su,su);setTimeout(su,900);return im;}")
# prima del calcio d'inizio si puo' tornare indietro alla pagina del giocatore
r("function zHubSync(){","""const zPB=document.createElement('button');zPB.id='pBack';zPB.setAttribute('aria-label','Indietro');zPB.hidden=true;
zPB.style.cssText='all:unset;box-sizing:border-box;position:absolute;left:12px;width:44px;height:44px;border-radius:50%;background:#0f3d25;border:2px solid #f7f3e3;display:grid;place-items:center;cursor:pointer;z-index:3;color:#f7f3e3';
const zPS=document.createElement('style');zPS.textContent='#pBack[hidden]{display:none!important}#pBack svg{width:20px;height:20px;stroke:#f7f3e3}#pBack:active{transform:scale(.93)}';document.head.appendChild(zPS);
function zPrima(){const on=!ZHUB&&st==='comm'&&MATCH&&!MATCH.started&&!MATCH.over&&CAR&&CAR.cur&&!CAR.live&&!document.getElementById('zcur');
  if(on===!zPB.hidden)return;if(on){if(!zPB.firstChild){zPB.innerHTML=ZI.back;zPB.firstChild.style.cssText='width:20px;height:20px';for(const t of['pointerdown','mousedown','touchstart','pointerup','touchend'])zPB.addEventListener(t,e=>e.stopPropagation());
    zPB.onclick=e=>{e.stopPropagation();if(zPB.hidden)return;SND.tasto(0);ZDIR='back';CAR.cur=null;CAR.live=null;MATCH.over=true;carSave();zPB.hidden=true;carHome();};stage.appendChild(zPB);}
    const Lo=commLayout(),k=stage.clientHeight/H;zPB.style.top=Math.round((Lo.cy-Lo.R)*k-58)+'px';zPB.hidden=false;za(zPB,[{opacity:0,transform:'translateX(-20px)'},{opacity:1,transform:'none'}],{duration:260});}else zPB.hidden=true;}
function zHubSync(){zPrima();""")
r("const f=Math.max(0,90-L.m)/90;score=","if(!L){C.cur=null;return false;}const f=Math.max(0,90-L.m)/90;score=")
# in Carriera non la coppa ma davide e golia, come sul pulsante
r("e.innerHTML='<span>'+(k?zIco(ZEM[k],60):'')+'</span>';","e.innerHTML='<span>'+(k?zIco(k==='Carriera'&&t==='Carriera'?'car2':ZEM[k],60):'')+'</span>';if(t==='Carriera')e.classList.add('dg');")
r("#ui .zem.zpl span{width:16px","#ui .zem.dg span{background:#d15f3a}#ui .zem.dg .zim{object-fit:contain;width:56px!important;height:58px!important}#ui .zem.zpl span{width:16px")
r("const ZVER={m1:","const ZANI="+ZA+""";   // disegni per far muovere gli animali quando li tocchi
for(const n in ZANI)for(const q of["p","i","u","q"])if(ZANI[n][q]){const im=new Image();im.src=ZANI[n][q];}
function zSalta(n){const a=ZANI[n];if(!a)return;const B=zBox().match(/-?[\d.]+/g).map(Number),k=B[2]/2450,[x0,y0,x1,y1]=a.b,r=a.r;zSc.querySelectorAll("[data-ani="+n+"]").forEach(x=>x.remove());
  const D=document.createElement("div");D.dataset.ani=n;D.className="nub";D.style.cssText="position:absolute;pointer-events:none;left:"+(B[0]+x0*k)+"px;top:"+(B[1]+y0*k)+"px;width:"+(x1-x0)*k+"px;height:"+(y1-y0)*k+"px";
  const im=(s,l,t,w,h,p)=>{const i=new Image();i.alt="";i.src=s;i.style.cssText="position:absolute;inset:auto;max-width:none;object-fit:fill;left:"+l*k+"px;top:"+t*k+"px;width:"+w*k+"px;height:"+h*k+"px;transform-origin:50% 100%";p.appendChild(i);return i;};
  im(a.p,0,0,x1-x0,y1-y0,D);let G=D,oy=0;if(a.t){G=document.createElement("div");oy=140;G.style.cssText="position:absolute;overflow:hidden;left:"+(-60*k)+"px;width:"+(x1-x0+120)*k+"px;top:"+(-oy*k)+"px;height:"+(a.t-y0+oy)*k+"px";D.appendChild(G);}
  const i=im(a.i,r[0]-x0+(a.t?60:0),r[1]-y0+oy,r[2],r[3],G),u=a.u?im(a.u,r[0]-x0,r[1]-y0,r[2],r[3],D):null,s=Math.random()<.5?-1:1;zSc.appendChild(D);
  const K=a.t?Array.from({length:13},(_,j)=>{const m=.55*(1-j/12),q=Math.min(1,m*3);return{transform:"rotate("+Math.sin(m*26)*.05*q+"rad) scale("+(1+.07*Math.sin(q*Math.PI))+","+(1+.1*Math.sin(q*Math.PI))+")"};}):[[0,0,1,1,0],[.1,0,1.06,.9,0],[.32,-46,.97,1.05,9],[.42,-52,1,1,6],[.66,0,1,1,0],[.72,0,1.07,.9,0],[.84,-9,1,1.02,-2],[1,0,1,1,0]].map(v=>({offset:v[0],transform:"translateY("+v[1]*k+"px) rotate("+v[4]*s+"deg) scale("+v[2]+","+v[3]+")"}));
  if(u){i.style.transformOrigin=u.style.transformOrigin="46% "+a.o*100+"%";u.animate(K,{duration:550,easing:"linear"});}
  i.animate(K,{duration:a.t?550:640,easing:a.t?"linear":"ease-in-out"}).onfinish=()=>D.remove();}
const ZVER={m1:""")
# La Locura nuova: la gamba col calzettone al posto della mappa
_i=b.index("function zLocura(){");_j=b.index("setTimeout(zMattaPronta,1200);");b=b[:_i]+open("g102/loc_nuova.js",encoding="utf8").read()+b[_j:]
_i=b.index("// un gradino di cartone tagliato a mano");_j=b.index("let ZLO=null,ZMTT=null;");b=b[:_i]+b[_j:]
r("setTimeout(zMattaPronta,1200);","setTimeout(()=>{zMattaPronta();zCarica('l').catch(()=>{});},1200);")
r("d:['gatto.js','ZGATTO']}","d:['gatto.js','ZGATTO'],l:['locura.js','ZLOCURA']}")
r("#zLo .zmt{position:absolute;margin-top:env(safe-area-inset-top,0px);transform-origin:49.5% 51.8%;","#zLo .zla{position:absolute;top:env(safe-area-inset-top,0px)}#zLo .zmt{position:absolute;transform-origin:49.5% 51.8%;")
r("A=new C();out=","try{A=new C({latencyHint:.045});}catch(e){A=new C();}out=")
r("return {scena,vol,verso,","return {scena,vol,verso,suona:(k,v,r)=>{if(A)play(k,A.currentTime,v,r);},")
def _via(n):
    global b
    i=b.index(n);q=json.JSONDecoder();j=i+len(n);k=q.raw_decode(b[j:])[1];print("tolto",n,k);b=b[:i]+n+("[]" if b[j]=="[" else '""')+b[j+k:]
_via("ZMAP=");_via("ZGRA=")
_i=b.index("const ZREG=[");_k=json.JSONDecoder().raw_decode(b[_i+11:])[1];b=b[:_i]+"const ZREG=[]"+b[_i+11+_k:]
exec(open("g102/partita.py",encoding="utf8").read())
open('g102/g102.html','w',encoding='utf8').write(b);open('g102/pub/dbg.html','w',encoding='utf8').write(b.replace("requestAnimationFrame(loop);\n})();","window.__ev=c=>eval(c);requestAnimationFrame(loop);\n})();"))
shutil.copy('sch/a3/f1.mp3','g102/pub/f1.mp3');print(len(b),[m for m in re.findall('zProva',b)])
