// ================= BACHECA DELLE SFIDE (v2) =================
// Tutto viene preparato PRIMA che la camera si muova (immagini decodificate, mobile già disegnato fuori schermo):
// durante il movimento il telefono sposta soltanto immagini pronte (transform e opacity, niente altro).
const ZBAM=/*@@MAPPA*/{};   // premio -> posizione nell'atlante (6 colonne)
const ZBA={p:null,pr:null,prs:'',ar:null,t:0,iv:0,aperta:0};
const ZBAC={ov:570,w:2099,nuovo:1529};   // striscia di campo: punti di sovrapposizione col fondale, larghezza totale, parte nuova (nella scala del fondale, alto 2293)
function zBaImg(u){return new Promise(ok=>{const i=new Image();i.decoding='async';i.onload=()=>{(i.decode?i.decode():Promise.resolve()).then(()=>ok(i),()=>ok(i));};i.onerror=()=>ok(null);i.src=u;});}
// atlante dei premi acceso, atlante spento e polveroso, striscia di campo: scaricati e decodificati una volta sola
function zBaArte(){if(ZBA.ar)return ZBA.ar;return ZBA.ar=(async()=>{const [a,s,c]=await Promise.all([zBaImg('premi.webp'),zBaImg('premi_s.webp'),zBaImg('campo_dx.webp')]);if(!a||!s||!c){ZBA.ar=null;return null;}return {a,c,s,su:s.src,au:a.src,cu:c.src};})();}
// quali pezzi di ogni premio sono accesi: un bit per traguardo
function zBaMask(x,FT){if(ZTRO[x.id])return zTfV(x.id);const f=FT[x.id]||0;return ZC2[x.id]?(f>0?1:0)|(f>1?2:0):f?1:0;}
function zBaVisti(){try{return JSON.parse(localStorage.getItem('sz_ba_visti')||'null');}catch(e){return null;}}
function zBaFirma(){let c='';try{c=ZSFD.flatMap(g=>g.L).map(x=>{const r=zSfCorso(x.id);return r?r.n:'';}).join();}catch(e){}
  return [stage.clientWidth,stage.clientHeight,UI.style.zoom,ZSCENE,ZSFP,localStorage.getItem('sz_sfide'),localStorage.getItem('sz_trofei'),localStorage.getItem('sz_ba_visti'),c].join('|');}
const zBaPos=k=>'background-position:'+(k%6*20)+'% '+((k/6|0)*20)+'%';
// il numero di maglia che la sfida sblocca: targhetta sul piedistallo, nello stile dell'epoca (smalto, stoffa cucita, numero a caldo, stampa)
function zBaNum(x,on,nv){const p=ZPROT[x.id]||[],n=p[0]!=null?p[0]:ZLS[x.id]&&ZLS[x.id].nm;if(n==null)return '';const c1=p[2]||x.k[0],r=p[3]||x.k[1],c2=Math.abs(lum(c1)-lum(r))<.3?(lum(c1)>.5?'#0c2442':'#f7f3e3'):r,c0=lum(c1)<.55?c1:lum(r)<.55?r:'#0c2442';
  return '<span class="b-n e'+(x.y<1950?0:x.y<1980?1:x.y<2000?2:3)+(on&&!nv?' on':'')+'"'+(nv?' data-n="1"':'')+' style="--c1:'+c1+';--c2:'+c2+';--c0:'+c0+'">'+n+'</span>';}
function zBaPremio(x,gi,i,FT,vis){const m=zBaMask(x,FT),won=FT[x.id]?1:0,v=vis?(vis[x.id]||0):m|(won?64:0),T=ZTRO[x.id],n=T?T.t.length:ZC2[x.id]?2:1,M=ZBAM[x.id]!=null?ZBAM[x.id]:ZBAM.oro,cr=zSfCorso(x.id);
  const pz=(cl,k,bit,ex)=>{const on=m>>bit&1,nv=on&&!(v>>bit&1);return '<i class="'+cl+(on&&!nv?'':' sp')+(ex||'')+'"'+(nv?' data-n="1"':'')+' style="'+zBaPos(k)+'"></i>';};
  let h='';if(T){const S=n===2?['argento']:n===3?['bronzo','argento']:['bronzo','argento','oro'];S.forEach((s,j)=>{h+=pz('b-t t'+(j+1),ZBAM[s],j);});}else if(n===2)h+=pz('b-t tm',ZBAM.medaglia,1);
  h+=pz('b-o',M,T?n-1:0,x.id==='rmn1984'?' mo':x.id==='lei2016'||x.id==='laz1987'||x.id==='mln2005'?' dn':'');const nn=won&&!(v&64);
  return '<button class="b-p'+(won&&!nn?' si':'')+'" data-x="'+gi+'.'+i+'" data-id="'+x.id+'"'+(nn||(m&~v)?' data-nv="1"':'')+' aria-label="'+esc(x.t)+'"><span class="og'+(T?' mu':n===2?' me':'')+'"><span class="b-st">'+h+'</span><i class="b-pd"></i>'+zBaNum(x,won,nn)+(cr&&!won?'<span class="b-av"><i></i>'+cr.n+'/'+cr.t+'</span>':'')+'</span><b'+(x.t.length>27?' class="ll"':x.t.length>19?' class="lu"':'')+'>'+esc(x.t)+'</b></button>';}
function zBaCostruisci(A,sp){const q=parseFloat(UI.style.zoom)||1,W=UI.clientWidth,H=UI.clientHeight,FT=zSfFatte(),vis=zBaVisti(),TOT=ZSFD.reduce((a,g)=>a+g.L.length,0),N=ZSFD.reduce((a,g)=>a+g.L.filter(x=>FT[x.id]).length,0);
  const o=document.createElement('section');o.className='zba';if(UI.style.zoom)o.style.zoom=UI.style.zoom;o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label','Sfide');o.style.setProperty('--ac','url("'+A.au+'")');o.style.setProperty('--sp','url("'+A.su+'")');
  const righe=n=>({1:[1],2:[2],3:[3],4:[2,2],5:[3,2],6:[3,3],7:[2,3,2],8:[3,2,3],9:[3,3,3],10:[3,4,3],11:[4,4,3]})[n]||[3,3,3];
  const pag=ZSFD.map((g,gi)=>{let i=0;return '<div class="b-pg"><h2>'+g.n+'<small>'+g.L.filter(x=>FT[x.id]).length+' / '+g.L.length+'</small></h2>'+righe(g.L.length).map(n=>'<div class="b-ri n'+n+'">'+g.L.slice(i,i+=n).map(x=>zBaPremio(x,gi,g.L.indexOf(x),FT,vis)).join('')+'</div>').join('')+'</div>';}).join('');
  // bandierine lungo l'arco del frontone
  let bd='<path d="M34 46Q80 5 150 5T266 46" fill="none" stroke="#f1e7c9" stroke-width="1.4"/>';for(let n=0;n<9;n++){const t=(n+.5)/9,u=t<.5?t*2:(t-.5)*2,a=t<.5?[34,46,80,5,150,5]:[150,5,220,5,266,46],X=(1-u)*(1-u)*a[0]+2*(1-u)*u*a[2]+u*u*a[4],Y=(1-u)*(1-u)*a[1]+2*(1-u)*u*a[3]+u*u*a[5];bd+='<path d="M'+(X-6).toFixed(1)+' '+(Y-.5).toFixed(1)+'h12l-6 15z" fill="'+['#d55d38','#f1e7c9','#e9bd58'][n%3]+'"/>';}
  const scro=d=>'<svg class="sc" viewBox="0 0 100 300" preserveAspectRatio="none" aria-hidden="true"><g fill="#9a6b3f">'+(d?'<path d="M100 300V268l-9 4-6-9-11 6-4 14-12 3 2 14zM0 0h26l-4 9-10 2-3 11-9 3zM60 196l9-5 7 6-2 11-9 3-7-6zM96 120l4-3v22l-6-4-2-8z"/>':'<path d="M0 300V262l7 2 5-8 9 5 6 15 12 5-3 19zM100 0H78l3 8 8 3 4 10 7 1zM18 92l8-6 9 3 1 10-8 6-9-4zM30 214l6-3 5 5-3 8-7 1z"/>')+'</g><g fill="#7b5230">'+(d?'<path d="M100 300v-14l-8 2-3 12zM63 199l5-2 3 4-3 5-5-1z"/>':'<path d="M0 300v-18l6 4 3 14zM22 95l5-3 4 3-2 5-5 1z"/>')+'</g><g stroke="#12284a" stroke-width="1.2" opacity=".5" fill="none">'+(d?'<path d="M14 230l22-9M20 238l18-7"/>':'<path d="M62 132l24 10M70 126l18 8"/>')+'</g></svg>';
  const palla='<svg class="pa" viewBox="0 0 74 74" aria-hidden="true"><circle cx="37" cy="37" r="33" fill="#f1e7c9" stroke="#12284a" stroke-width="3.5"/><path d="M37 25l11.500 8.500-4.500 13.500H30l-4.500-13.500z" fill="#12284a"/><path d="M37 25V5M48.500 33.500l18-6M44 47l11 15M30 47L19 62M25.500 33.500l-18-6" stroke="#12284a" stroke-width="3.2" stroke-linecap="round" fill="none"/></svg>';
  o.innerHTML='<div class="b-mo"><div class="b-om"></div><div class="b-ar"><div class="b-tr"><div class="b-fr"></div><svg class="b-bd" viewBox="0 0 300 100" preserveAspectRatio="none" aria-hidden="true">'+bd+'</svg><div class="b-nm" aria-live="polite"><b>'+N+'</b><i>/ '+TOT+'</i></div><div class="b-sg">SFIDE</div></div>'
    +'<div class="b-bo"><div class="b-in"><div class="b-ps">'+pag+'</div><div class="b-lm"><i></i><i></i><i></i></div><div class="b-gl"></div><div class="b-lu"></div><button class="b-fs" data-d="-1" aria-label="Gruppo precedente">'+ZI.back+'</button><button class="b-fs d" data-d="1" aria-label="Gruppo successivo">'+ZI.back+'</button></div>'
    +'<div class="b-an s">'+scro(0)+palla+'<svg class="to" viewBox="0 0 54 40" aria-hidden="true"><rect x="1" y="1" width="52" height="38" rx="3" fill="#9aa3ab" stroke="#5b646d" stroke-width="2"/><path d="M8 28l38-16" stroke="#c3cad0" stroke-width="2"/><g fill="#4b535b"><circle cx="7" cy="7" r="2.2"/><circle cx="47" cy="7" r="2.2"/><circle cx="7" cy="33" r="2.2"/><circle cx="47" cy="33" r="2.2"/></g></svg><svg class="ma" viewBox="0 0 16 44" aria-hidden="true"><circle cx="8" cy="10" r="7" fill="#e9bd58" stroke="#8a6220" stroke-width="2"/><circle cx="6" cy="8" r="2" fill="#fff1c2"/></svg></div>'
    +'<div class="b-an d">'+scro(1)+palla+'<svg class="as" viewBox="0 0 100 26" preserveAspectRatio="none" aria-hidden="true"><rect x="0" y="1" width="100" height="24" fill="#c79a63" stroke="#7a5230" stroke-width="1.5"/><path d="M0 9h100M0 17h100" stroke="#a87c4a" stroke-width=".8"/></svg><svg class="ma" viewBox="0 0 16 44" aria-hidden="true"><path d="M8 4C1 10 1 26 8 34C15 26 15 10 8 4z" fill="none" stroke="#6b7079" stroke-width="3"/><circle cx="8" cy="4" r="3" fill="#4b535b"/></svg></div></div><div class="b-pi"></div></div>'
    +'<i class="b-po" style="left:9%"></i><i class="b-po" style="left:27%"></i><i class="b-po" style="left:73%"></i><i class="b-po" style="left:91%"></i><i class="b-vi"></i></div><button class="bk" aria-label="Indietro">'+ZI.back+'</button><div class="sk" hidden></div>';
  // il pezzo di campo a destra: stessa scala e stessa altezza del fondale, agganciato al suo bordo
  const B=zBox().match(/-?[\d.]+/g).map(Number),k=B[2]/ZLW,sw=stage.clientWidth,st=new Image();st.alt='';st.className='nub zbs';st.decoding='sync';st.src=A.cu;
  st.style.cssText='position:absolute;inset:auto;max-width:none;object-fit:fill;left:'+(B[0]+(ZLW-ZBAC.ov)*k).toFixed(1)+'px;top:'+B[1]+'px;width:'+(ZBAC.w*k).toFixed(1)+'px;height:'+B[3]+'px';
  // sui telefoni piccoli il pezzo nuovo e' piu' stretto dello schermo: continua, girato allo specchio
  let fila=st;if(ZBAC.nuovo*k<sw+8){fila=document.createElement('div');fila.className='nub zbs';fila.style.cssText=st.style.cssText;fila.decode=()=>st.decode();st.className='';st.style.cssText='position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:fill';const s2=st.cloneNode();s2.style.left='calc(100% - 1px)';s2.style.right='auto';s2.style.transform='scaleX(-1)';fila.append(st,s2);}
  const mL=Math.max(ZLW-150,Math.min(ZLW,ZLW+ZBAC.nuovo-sw/k)),P=Math.round(B[0]+mL*k);
  return {o,strip:fila,P,q,W,H,FT,sp,vis};}
function zBaButta(){const p=ZBA.p;ZBA.p=null;if(p){p.o.remove();p.strip.remove();}}
function zBaPrep(){const f=zBaFirma();if(ZBA.p&&ZBA.p.sig===f&&ZBA.p.o.isConnected&&ZBA.p.strip.isConnected)return Promise.resolve(ZBA.p);if(ZBA.pr&&ZBA.prs===f)return ZBA.pr;zBaButta();ZBA.prs=f;
  const pr=ZBA.pr=(async()=>{const [A,sp]=await Promise.all([zBaArte(),zTrSpenti()]);if(!A||ZBA.pr!==pr)return ZBA.pr!==pr?ZBA.pr:null;zBaButta();const p=zBaCostruisci(A,sp);p.sig=zBaFirma();stage.appendChild(p.o);zSc.appendChild(p.strip);ZBA.p=p;
    const ps=p.o.querySelector('.b-ps');ps.scrollLeft=ZSFP*ps.clientWidth;try{await Promise.race([p.strip.decode(),new Promise(ok=>setTimeout(ok,400))]);}catch(e){}await new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(ok,60))));if(ZBA.pr===pr)ZBA.pr=null;return ZBA.p===p?p:null;})();return pr;}
// col menu fermo si prepara tutto in anticipo; se si esce dal menu si butta via
function zBaIdle(n){clearTimeout(ZBA.t);n=n||0;ZBA.t=setTimeout(()=>{if(ZMODE!=='scene'||!UI.querySelector('.zmbtns')||ZBA.aperta||stage.querySelector('.zfd'))return;if(ZLY||ZMAI){if(n<40)zBaIdle(n+1);return;}
    (window.requestIdleCallback||setTimeout)(()=>{if(ZMODE==='scene'&&!ZLY&&!ZMAI&&!ZBA.aperta&&UI.querySelector('.zmbtns')&&!stage.querySelector('.zfd'))zBaPrep();},{timeout:1500});},650);
  if(!ZBA.iv)ZBA.iv=setInterval(()=>{if(ZBA.p&&!ZBA.aperta&&!ZBA.pr&&(ZMODE!=='scene'||!UI.querySelector('.zmbtns')||UI.style.display==='none'))zBaButta();},1500);}
//@@TESTA
async function zSfide(D,torna){if(stage.querySelector('.zfd')||ZBA.aperta)return;ZBA.aperta=1;let PR=null;for(let i=0;i<3&&!PR;i++)PR=await zBaPrep();if(!PR||stage.querySelector('.zfd')){ZBA.aperta=0;torna&&torna(1);return;}
  const o=PR.o,q=PR.q,W=PR.W,H=PR.H,FT=PR.FT,sp=PR.sp,P=PR.P,V=ZCALM||ZSFQ?1e-3:ZSFV?.62:1,TL=[],AN=[],ms=x=>x*V,Q=s=>o.querySelector(s),QA=s=>[...o.querySelectorAll(s)],muto=ZCALM||ZSFQ;let vivo=1,salta=0,pronto=0;ZSFQ=0;ZSFV=1;o.classList.add('zfd');
  const dopo=(t,f)=>{TL.push(setTimeout(()=>{if(vivo&&!salta)f();},ms(t)));},an=(e,kf,t0,d,op)=>{if(!e||!e.animate)return null;const a=e.animate(kf,Object.assign({duration:Math.max(1,ms(d)),delay:ms(t0),fill:'both',easing:'linear'},op||{}));AN.push(a);return a;},
    K=(T,t0,d)=>T.map(([t,tr,ea])=>Object.assign({offset:Math.max(0,Math.min(1,(t-t0)/d)),transform:tr},ea?{easing:ea}:{}));
  // il resto del menu sta fermo mentre la camera si muove
  const ferme=document.getAnimations().filter(a=>{try{return a.playState==='running'&&!(window.CSSTransition&&a instanceof CSSTransition)&&!o.contains(a.effect.target);}catch(e){return false;}});ferme.forEach(a=>{try{a.pause();}catch(e){}});
  // ---- 1. la camera cammina verso destra: paesaggio, logo e pulsanti sono un movimento solo
  const men=UI.querySelector('.zmenu')||D,EC='cubic-bezier(.5,0,.14,1)',OC={duration:Math.max(1,ms(760)),easing:EC,fill:'both'},mo=Q('.b-mo'),ar=Q('.b-ar'),om=Q('.b-om');
  const cam=[zSc.animate([{transform:'translateX(0px)'},{transform:'translateX('+-P+'px)'}],OC),zLg.animate([{translate:'0px 0px'},{translate:-P+'px 0px'}],OC),men.animate([{transform:'translateX(0px)'},{transform:'translateX('+(-P/q).toFixed(1)+'px)'}],OC)];
  if(!muto){zVib(12);zRumore('vento',.04,.9);zNota(1500,330,.3,.1,'sine',.58*V);}
  // ---- 2. l'ombra si allarga, poi il mobile cade storto, si schiaccia, rimbalza dall'altra parte, resta storto, e si raddrizza da solo
  const G=640,B=860,Hc=Math.round(H*1.25);
  an(om,[{opacity:0,transform:'scale(.25)'},{opacity:.8,transform:'scale(1)'}],560,B-560,{easing:'ease-in'});
  an(ar,K([[G,'translateY('+-Hc+'px) rotate(-7deg)','cubic-bezier(.5,0,.9,.55)'],[B,'translateY(0px) rotate(-6deg) scale(1,1)','ease-out'],[B+45,'translateY(0px) rotate(-5deg) scale(1.07,.885)','ease-out'],[B+130,'translateY(-30px) rotate(2deg) scale(.965,1.045)','ease-in'],[B+220,'translateY(0px) rotate(5.2deg) scale(1.035,.955)','ease-out'],[B+270,'translateY(0px) rotate(4.600deg) scale(1,1)'],[1280,'translateY(0px) rotate(4.600deg) scale(1,1)','ease-in'],[1370,'translateY(0px) rotate(7deg) scale(1.012,.985)','cubic-bezier(.3,0,.2,1)'],[1450,'translateY(0px) rotate(-2.200deg) scale(.99,1.02)','ease-out'],[1510,'translateY(0px) rotate(.9deg) scale(1,1)','ease-out'],[1560,'translateY(0px) rotate(0deg) scale(1,1)']],G,1560-G),G,1560-G);
  // l'insegna, appesa a un chiodo, dondola in ritardo e resta storta
  an(Q('.b-sg'),K([[B,'rotate(-5deg)','ease-out'],[B+110,'rotate(19deg)','ease-in-out'],[B+280,'rotate(-17deg)','ease-in-out'],[B+440,'rotate(9deg)','ease-in-out'],[B+590,'rotate(-11deg)','ease-in-out'],[B+720,'rotate(-3deg)','ease-in-out'],[B+830,'rotate(-5deg)']],B,830),B,830,{fill:'none'});
  // il campo sobbalza una volta sola
  an(zSc,[{translate:'0px 0px'},{translate:'0px 9px',offset:.22},{translate:'0px -5px',offset:.5},{translate:'0px 2px',offset:.75},{translate:'0px 0px'}],B,300,{fill:'none'});
  // polvere ai lati e una vite che se ne va per conto suo
  QA('.b-po').forEach((p,i)=>an(p,[{opacity:.9,transform:'scale(.3)'},{opacity:0,transform:'translate('+(i<2?-1:1)*(34+i%2*22)+'px,'+-(20+(i+1)%2*22)+'px) scale('+(1.7+i%2*.6)+')'}],B+(i%2)*40,560,{easing:'ease-out',fill:'forwards'}));
  {const v=Q('.b-vi'),X=W*.26,Y=-H*.2;an(v,[{opacity:1,transform:'translate('+X+'px,'+Y+'px) rotate(0deg)',easing:'cubic-bezier(.2,.7,.5,1)'},{opacity:1,transform:'translate('+(X+46)+'px,'+(Y-110)+'px) rotate(300deg)',offset:.3,easing:'cubic-bezier(.5,0,.9,.5)'},{opacity:1,transform:'translate('+(X+86)+'px,'+(H*.46)+'px) rotate(900deg)',offset:.82,easing:'ease-out'},{opacity:1,transform:'translate('+(X+104)+'px,'+(H*.46-22)+'px) rotate(1080deg)',offset:.91,easing:'ease-in'},{opacity:0,transform:'translate('+(X+118)+'px,'+(H*.46)+'px) rotate(1200deg)'}],B+215,900,{fill:'forwards'});}
  dopo(B,()=>{if(!muto){zRumore('botta',0,1);zTonf(1);zNota(95,34,.5,.6,'sine');zVib([70,30,40]);}});dopo(B+220,()=>{if(!muto){zRumore('asse',0,.8);zTonf(.45);zVib(22);zNota(2600,1900,.07,.05,'triangle',.02);}});dopo(B+215+740,()=>{if(!muto)zTock(14,.12);});
  dopo(1300,()=>{if(!muto)zRumore('cigolio',0,.7);});dopo(1450,()=>{if(!muto){zTock(-4,.4);zTonf(.3);zVib(18);}});
  // ---- 3. un'anta si apre, l'altra no: trema, e alla fine cede di schianto e resta appesa a un cardine
  const O_=1560,aS=Q('.b-an.s'),aD=Q('.b-an.d'),X_=2060;
  an(aS,K([[O_,'rotateY(0deg)','ease-in-out'],[O_+70,'rotateY(-9deg)','ease-in-out'],[O_+130,'rotateY(-5deg)','cubic-bezier(.45,0,.3,1)'],[O_+360,'rotateY(-124deg)','ease-out'],[O_+440,'rotateY(-114deg)']],O_,440),O_,440);
  an(aD,K([[O_,'rotateY(0deg)'],[O_+50,'rotateY(8deg)'],[O_+95,'rotateY(1deg)'],[O_+150,'rotateY(9deg)'],[O_+195,'rotateY(1deg)'],[O_+255,'rotateY(11deg)'],[O_+330,'rotateY(2deg)'],[X_-70,'rotateY(2deg)','ease-in'],[X_-20,'rotateY(-3deg)','cubic-bezier(.5,0,.8,.3)'],[X_+90,'rotateY(126deg) rotateZ(0deg) translateY(0px)','ease-out'],[X_+150,'rotateY(106deg) rotateZ(0deg) translateY(0px)','ease-in'],[X_+250,'rotateY(118deg) rotateZ(5deg) translateY(14px)','ease-out'],[X_+320,'rotateY(118deg) rotateZ(2deg) translateY(14px)','ease-in-out'],[X_+400,'rotateY(118deg) rotateZ(3.500deg) translateY(14px)']],O_,X_+400-O_),O_,X_+400-O_);
  an(ar,[{transform:'none'},{transform:'translateX(7px) rotate(1.3deg)',offset:.25},{transform:'translateX(-4px) rotate(-.7deg)',offset:.55},{transform:'none'}],X_+80,260,{fill:'none',easing:'ease-out'});
  dopo(O_,()=>{if(!muto){zRumore('cigolio',0,1);zVib(10);}});[50,150,255].forEach((t,i)=>dopo(O_+t,()=>{if(!muto){zTock(-9+i,.22);zVib(7);}}));dopo(X_+80,()=>{if(!muto){zRumore('botta',0,.75);zTonf(.7);zVib([40,20,20]);}});dopo(X_+250,()=>{if(!muto){zRumore('asse',0,.7);zVib(12);}});
  // ---- 4. dentro è un'altra cosa: vampata calda, lucine a catena, i premi saltano sul posto
  an(Q('.b-lu'),[{opacity:0},{opacity:.9,offset:.3},{opacity:.55,offset:.6},{opacity:0}],O_+140,900,{easing:'ease-out'});
  QA('.b-lm i').forEach((e,i)=>an(e,[{opacity:0},{opacity:1}],O_+230+i*90,120));
  const PG=QA('.b-pg'),ps=Q('.b-ps'),pop=(pg,d)=>{if(!pg||pg.dataset.v)return;pg.dataset.v=1;if(ZCALM)return;[...pg.querySelectorAll('.og')].forEach((e,i)=>an(e,[{transform:'translateY(14px) scale(.5)',opacity:0},{transform:'translateY(-7px) scale(1.1)',opacity:1,offset:.55},{transform:'scale(.97)',opacity:1,offset:.78},{transform:'none',opacity:1}],d+i*36,400,{easing:'ease-out',fill:'backwards'}));};
  pop(PG[ZSFP],O_+200);
  dopo(O_+230,()=>{if(!muto)[0,4,7,12,16,19,24].forEach((n,i)=>{zTock(n,.2,i*.07*V);zNota(262*Math.pow(2,n/12),262*Math.pow(2,n/12),.5,.05,'triangle',i*.07*V);});});dopo(X_+170,()=>{if(!muto)[0,7,12,16].forEach(n=>zNota(262*Math.pow(2,n/12),262*Math.pow(2,n/12),1.300,.06,'triangle'));});
  an(Q('.b-nm'),[{opacity:0,transform:'scale(.4)'},{opacity:1,transform:'scale(1.18)',offset:.6},{opacity:1,transform:'none'}],X_+60,300,{easing:'ease-out'});
  // ---- una vittoria nuova: il premio si accende, il numero si stacca dalla targhetta e si ristampa
  const accendi=(b,t0)=>{const pz=[...b.querySelectorAll('i[data-n]')],nu=b.querySelector('.b-n[data-n]');delete b.dataset.nv;pz.forEach((e,i)=>{const t=t0+i*260;e.removeAttribute('data-n');e.animate([{opacity:1},{opacity:0}],{duration:110,delay:t,fill:'forwards'});
      setTimeout(()=>{if(!vivo)return;e.classList.remove('sp');e.animate([{opacity:0,transform:'scale(.7)'},{opacity:1,transform:'scale(1.2)',offset:.5},{opacity:1,transform:'scale(.96)',offset:.8},{opacity:1,transform:'none'}],{duration:520,easing:'ease-out',fill:'forwards'});zTock(12+i*3,.3);zNota(784,1568,.5,.07,'triangle');zVib(20);},t+110);});
    const tn=t0+pz.length*260+(pz.length?240:0);if(nu){nu.removeAttribute('data-n');setTimeout(()=>{if(!vivo)return;nu.classList.add('on');b.classList.add('si');zTock(7,.25);nu.animate([{transform:'translateX(-50%)',easing:'ease-out'},{transform:'translateX(-50%) translateY(-38px) rotate(-16deg) scale(1.7)',offset:.42,easing:'cubic-bezier(.6,0,.9,.4)'},{transform:'translateX(-50%) translateY(0px) scale(1.35,.6)',offset:.64,easing:'ease-out'},{transform:'translateX(-50%) scale(.92,1.14)',offset:.82},{transform:'translateX(-50%)'}],{duration:640});
      setTimeout(()=>{if(vivo){zTonf(.55);zVib(26);}},400);},tn);}else b.classList.add('si');return tn+700;};
  const nuove=pg=>{if(!pg)return;let t=260;for(const b of pg.querySelectorAll('[data-nv]'))t=accendi(b,t);};
  const su=()=>{if(pronto||!vivo)return;pronto=1;o.classList.add('ok');nuove(PG[ZSFP]);try{const S={};ZSFD.forEach(g=>g.L.forEach(x=>{const m=zBaMask(x,FT)|(FT[x.id]?64:0);if(m)S[x.id]=m;}));localStorage.setItem('sz_ba_visti',JSON.stringify(S));PR.sig='';}catch(e){}
    if(ZSFA){const id=ZSFA;ZSFA=null;ZSFD.forEach((g,gi)=>g.L.forEach((x,i)=>{if(x.id===id){const b=Q('[data-x="'+gi+'.'+i+'"]');if(b)setTimeout(()=>{if(vivo&&sk.hidden)apri(b);},ZCALM?0:260);}}));}};dopo(X_+290,su);
  // un tocco durante lo spettacolo porta subito alla fine
  const saltaTutto=()=>{if(pronto||salta)return;salta=1;TL.forEach(clearTimeout);cam.concat(AN).forEach(a=>{try{a.finish();}catch(e){}});requestAnimationFrame(()=>{salta=0;su();});};o.addEventListener('pointerdown',saltaTutto);
  // ---- gruppi: scorrono col dito
  let cur=-1,raf=0;const NG=ZSFD.length,seg=()=>{raf=0;const i=Math.max(0,Math.min(NG-1,Math.round(ps.scrollLeft/Math.max(1,ps.clientWidth))));if(i===cur)return;const pr=cur;cur=ZSFP=i;PG.forEach((p,j)=>p.classList.toggle('qui',j===i));Q('.b-fs').classList.toggle('no',!i);Q('.b-fs.d').classList.toggle('no',i>=NG-1);if(pr>=0){zTock(i,.16);zVib(6);pop(PG[i],0);if(pronto)nuove(PG[i]);}};ps.addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(seg);},{passive:true});seg();
  for(const f of QA('.b-fs'))f.onclick=()=>{const i=Math.max(0,Math.min(NG-1,cur+ +f.dataset.d));ps.scrollTo({left:i*ps.clientWidth,behavior:ZCALM?'auto':'smooth'});};
  const fine=()=>{vivo=0;TL.forEach(clearTimeout);AN.forEach(a=>{try{a.cancel();}catch(e){}});cam.forEach(a=>{try{a.cancel();}catch(e){}});ferme.forEach(a=>{try{a.play();}catch(e){}});o.remove();PR.strip.remove();if(ZBA.p===PR)ZBA.p=null;ZBA.aperta=0;};
  //@@MEZZO
  o.fuori=fine;
  //@@CODA
  // ---- ritorno: un solo movimento di camera. Campo, logo, pulsanti e bacheca scorrono insieme, stessa partenza, stessa curva, stesso arrivo
  Q('.bk').onclick=()=>{if(!pronto||o.dataset.v)return;o.dataset.v=1;SND.tasto(0);vivo=0;TL.forEach(clearTimeout);o.classList.add('via');
    const c=ZCALM?0:1,O={duration:c?820:1,easing:'cubic-bezier(.45,0,.12,1)',fill:'both'};
    const R=[zSc.animate([{transform:'translateX('+-P+'px)'},{transform:'translateX(0px)'}],O),zLg.animate([{translate:-P+'px 0px'},{translate:'0px 0px'}],O),men.animate([{transform:'translateX('+(-P/q).toFixed(1)+'px)'},{transform:'translateX(0px)'}],O),mo.animate([{transform:'translateX(0px)'},{transform:'translateX('+(P/q).toFixed(1)+'px)'}],O)];
    Q('.bk').animate([{opacity:1},{opacity:0}],{duration:c?140:1,fill:'both'});cam.forEach(a=>{try{a.cancel();}catch(e){}});if(c)zRumore('vento',0,.45);
    R[0].onfinish=()=>{fine();R.forEach(a=>a.cancel());torna&&torna();};};}
//@@APRI
// dal menu principale
function zSfApri(){const N=UI.querySelector('.zmbtns');if(!N||N.dataset.x||ZMODE!=='scene'||ZLY||ZMAI)return;N.dataset.x=1;N.style.pointerEvents='none';
  zSfide(N,()=>{N.style.pointerEvents='';delete N.dataset.x;const b=document.getElementById('mSfi');b&&b.focus({preventScroll:true});zBaIdle();});}
