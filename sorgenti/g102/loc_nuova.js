let ZLVI=0;
function zLocura(){const B=document.getElementById('mNew'),N=UI.querySelector('.zmbtns');if(!B||!N||ZLO||N.dataset.x||ZMODE!=='scene'||ZLY)return;N.dataset.x=1;N.style.pointerEvents='none';
  const W=stage.clientWidth,H=stage.clientHeight,q0=stage.getBoundingClientRect(),ie=B.querySelector('img'),ir=ie.getBoundingClientRect(),ic={x:ir.left-q0.left+ir.width/2,y:ir.top-q0.top+ir.height/2,h:ir.height},Bt=[...N.children];
  const O=ZLO=document.createElement('div');O.id='zLo';O.setAttribute('role','dialog');O.setAttribute('aria-label','La Locura');O.innerHTML='<div class="zlq"></div><i class="zla"></i>';
  for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])O.addEventListener(t,e=>e.stopPropagation());stage.appendChild(O);
  const jh=200,CW=jh*820/855,CH=jh*950/855,cx=.495,cy=.518,J=zMattaPronta(),Q=O.querySelector('.zlq'),A=O.querySelector('.zla');J._stop=0;J.style.cssText='left:0;top:0;width:'+CW+'px;height:'+CH+'px;opacity:0;margin:0';O.appendChild(J);Q.style.opacity=0;
  const chi=()=>ZLO===O,LI=x=>x*x*(3-2*x),C=ZCALM?0:1,pos=(x,y,h,r)=>'translate('+(x-CW*cx)+'px,'+(y-CH*cy)+'px) scale('+h/jh+') rotate('+(r||0)+'deg)',att=ms=>new Promise(s=>setTimeout(s,ms*C));
  // da un punto all'altro senza strappi: la grandezza cresce sempre della stessa proporzione, e la posizione la segue
  const volo=(a,b,ms,arco)=>{if(ZCALM)ms=1;const K=[],L=Math.log(b.h/a.h),n=Math.max(2,Math.round(ms/20));for(let i=0;i<=n;i++){const e=LI(i/n),h=a.h*Math.exp(L*e),p=Math.abs(L)<.6?e:(h-a.h)/(b.h-a.h);K.push({transform:pos(a.x+(b.x-a.x)*p,a.y+(b.y-a.y)*p-(arco||0)*Math.sin(Math.PI*e),h,(a.r||0)*(1-e)+(b.r||0)*e)});}return J.animate(K,{duration:ms,easing:'linear',fill:'both'});};
  const torna=()=>{ie.style.opacity='';zSc.style.opacity='';N.style.visibility='';N.style.pointerEvents='';delete N.dataset.x;J.getAnimations().forEach(a=>a.cancel());O.remove();ZLO=null;};
  // la foto del menu, per ripartire dalla stessa inquadratura
  const zb=zBox().match(/-?[\d.]+/g).map(Number),ms=zb[2]/2450;
  const esci=()=>{if(O.dataset.v)return;O.dataset.v=1;J._stop=1;zSc.style.opacity='';ie.style.opacity='';
    Q.animate([{opacity:1},{opacity:0}],{duration:420*C+1,easing:'ease',fill:'forwards'});
    zLg.getAnimations().forEach(a=>{if(a.effect.getKeyframes().some(k=>k.translate))a.cancel();});za(zLg,[{translate:'0 -46px',opacity:0},{translate:'0 0',opacity:1}],{delay:120,duration:380,easing:EO});
    N.style.visibility='';Bt.forEach((b,i)=>{b.getAnimations().forEach(a=>a.cancel());za(b,[{opacity:0,transform:'translateX(-70px) scale(.96)'},{opacity:1,transform:'none'}],{delay:120+i*45,duration:360,easing:EO});});
    setTimeout(()=>{Z.chiudi();torna();B.focus({preventScroll:true});},ZCALM?0:640);};
  let Z=null;
  J._p.then(async()=>{if(!chi())return;
    // 1. ride gia' dentro il pulsante e intanto cresce; i pulsanti e il logo escono
    ie.style.opacity=0;J.style.opacity='';J._ridi();const qI={x:ic.x,y:ic.y,h:ic.h},qG={x:W*.5,y:H*.42,h:Math.min(H*.42,W*.9)};volo(qI,qG,720);
    setTimeout(()=>{if(!chi())return;Bt.forEach((b,i)=>za(b,[{opacity:1,transform:'none'},{opacity:0,transform:'translateX(-70px) scale(.94)'}],{delay:i*35,duration:230,easing:'cubic-bezier(.5,0,.75,.4)',fill:'forwards'}));za(zLg,[{translate:'0 0',opacity:1},{translate:'0 -46px',opacity:0}],{delay:30,duration:260,easing:'cubic-bezier(.5,0,.75,.4)',fill:'forwards'});setTimeout(()=>{if(chi())N.style.visibility='hidden';},340);},C*160);
    const a0=att(420),F=await zCarica('l');await att(60);if(!chi())return;
    Z=O.gamba=F(Q,{testa:J,breve:ZLVI>0,menu:{s:ms,l:zb[0],oriz:zb[1]+1806*ms},alto:()=>A.offsetTop,suona:(v,r)=>SND.suona('z',v*.8,r),tasto:()=>SND.tasto(0),ridi:()=>J._ridi(),scelta:(r,c,g,s)=>{O.dataset.reg=r;O.dataset.cat=c;O.dataset.gir=g;O.dataset.squ=s;},esci});ZLVI++;
    await Promise.all([Z.pronta,a0]);if(!chi())return;
    // 2. dietro di lei il campo del menu diventa il campo della corsa: stesse colline, e la telecamera scende sul prato
    Z.avvia();Q.animate([{opacity:0},{opacity:1}],{duration:260*C+1,easing:'linear',fill:'forwards'});
    if(ZCALM){J.style.opacity=0;return;}
    await att(420);if(!chi())return;
    // 3. la testa vola al suo posto sul prato, e da li' spunta tutto il corpo: da adesso ride sulle spalle
    zSc.style.opacity=0;const m=volo(qG,Z.testa(),430,40);await new Promise(s=>{m.onfinish=s;});if(!chi())return;Z.nasci();requestAnimationFrame(()=>requestAnimationFrame(()=>{J.style.opacity=0;}));
  }).catch(()=>{if(chi()){torna();[...Bt,zLg].forEach(b=>b.getAnimations().forEach(a=>a.cancel()));}});}
