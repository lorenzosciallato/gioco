// ---------- numero di maglia ----------
const zNm=C=>C&&C.nm||10;
// numero stampato sulla maglia, con la stessa luce della stoffa
function zNumM(g,x,y,s,K,n,nome){const c2=cdist(K.shirt,K.shorts)<150||Math.abs(lum(K.shirt)-lum(K.shorts))<.3?(lum(K.shirt)>.5?'#0c2442':'#f7f3e3'):K.shorts,X=x+s/2,T=(t,Y,f,mw)=>{g.font='400 '+f+'px '+AFONT;const w=g.measureText(t).width,k=Math.min(1,mw/w);for(const o of [0,1]){g.save();if(o){g.beginPath();g.rect(x,y,s/2,s);g.clip();}g.translate(X,Y);g.scale(k,1);g.fillStyle=o?'rgba(20,16,40,.07)':zCaldo(c2);g.fillText(t,0,0);g.restore();}};
  g.save();g.textAlign='center';g.textBaseline='alphabetic';if(nome){T(nome.toUpperCase(),y+s*.33,s*.125,s*.46);T(''+n,y+s*.8,s*.46,s*.44);}else T(''+n,y+s*.71,s*.5,s*.44);g.restore();}
// i numeri dei protagonisti si guadagnano: finche' non vinci una sfida con quel numero resta chiuso (contano solo le sfide gia' giocabili)
function zNmSfida(n){if(CAR&&CAR.nm===n)return null;const L=ZSFD.flatMap(g=>g.L).filter(x=>ZGIO[x.id]&&ZPROT[x.id]&&ZPROT[x.id][0]===n),F=zSfFatte();return L.length&&!L.some(x=>F[x.id])?L[0]:null;}
// hai firmato: la maglia e' stesa al filo, sotto scorrono i numeri. Con cambia=1 e' il cambio di numero dalla pagina del contratto
function zMagV(tm,sot,fine,cambia){let n=CAR.nm||8,fin=0;const K=kitOf(tm,null),KG={shirt:'#a9b3b0',shorts:'#e4e8e4'};while(!CAR.nm&&zNmSfida(n))n++;
  frame(zHead(cambia?'Numero di maglia':'Contratto firmato',esc(sot),cambia?'zBack':null)+'<div class="zc">'+(cambia?'':'<div class="zk">Numero di maglia</div>')+'<div class="znw"><i></i><div role="listbox" aria-label="Numero di maglia">'+Array.from({length:99},(_,i)=>'<button role="option" tabindex="-1" data-n="'+(i+1)+'"'+(zNmSfida(i+1)?' class="bl"':'')+'>'+(i+1)+'</button>').join('')+'</div></div><p class="znb" aria-live="polite"></p></div><div class="znz">'+zBtn('sN',cambia?'Conferma':'Avanti','',true)+zBtn('sS','Vai alla sfida','',true)+'</div>');
  const NB=UI.querySelector('.znb'),bN=document.getElementById('sN'),bS=document.getElementById('sS');
  const blocco=()=>{const x=zNmSfida(n);NB.innerHTML=x?zLock+'<span>Il numero '+n+' si sblocca vincendo <b>'+esc(x.t)+'</b></span>':'';NB.classList.toggle('si',!!x);bN.disabled=!!x;bN.hidden=!!x&&!!cambia;bS.hidden=!x||!cambia;};
  const R=UI.querySelector('.znw>div'),B=[...R.children],V=document.createElement('div');V.className='zmv';V.innerHTML='<svg aria-hidden="true"></svg><div class="pe"><canvas></canvas></div>';UI.appendChild(V);
  const F=V.firstChild,P=V.lastChild,c=P.firstChild;let s=0,y0=0;
  const maglia=()=>{const d=Math.min(3,window.devicePixelRatio||1),w=s+14,h=s*.985+26;if(c.width!==Math.round(w*d)){c.width=Math.round(w*d);c.height=Math.round(h*d);c.style.width=w+'px';c.style.height=h+'px';}const g=c.getContext('2d');g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);
    g.save();g.globalAlpha=.16;g.translate(6,8);zDivisa(g,4,12,s,{shirt:'#0c2442',shorts:'#0c2442'});g.restore();{const Q=zNmSfida(n)?KG:K;zDivisa(g,4,12,s,Q);zNumM(g,4,12,s,Q,n);}
    const k=Math.max(1,s/150);for(const u of [.3,.7]){const X=4+s*u;g.fillStyle='#8f5f35';rrPath(g,X-3.5*k,1,8*k,25*k,3*k);g.fill();g.fillStyle='#d9a566';rrPath(g,X-4.5*k,0,8*k,25*k,3*k);g.fill();g.fillStyle='#8f5f35';g.fillRect(X-4.5*k,11*k,8*k,2.4*k);}};
  // la maglia prende tutto il cielo che resta tra il logo e il pannello
  const posa=()=>{if(!V.isConnected)return;const q=parseFloat(UI.style.zoom)||1,W_=UI.clientWidth,e=UI.querySelector('.zsheet')||UI.querySelector('.panel');let t=0,x=e;while(x&&x!==UI){t+=x.offsetTop-(x.scrollTop&&x!==e?x.scrollTop:0);x=x.offsetParent;}const l=zLg.getBoundingClientRect(),st=stage.getBoundingClientRect();y0=Math.max(46,Math.min(72,stage.clientHeight*.115))/q;const a=t-y0-40;s=Math.max(96,Math.min(W_*.74,a,330));
    F.setAttribute('width',W_);F.setAttribute('height',40);F.setAttribute('viewBox','0 0 '+W_+' 40');F.style.top=(y0-12)+'px';const L='M-6 6Q'+W_/2+' 30 '+(W_+6)+' 6';F.innerHTML='<path d="'+L+'" fill="none" stroke="#0c2442" stroke-opacity=".2" stroke-width="3" transform="translate(2 4)"/><path d="'+L+'" fill="none" stroke="#f7f3e3" stroke-width="4"/><path d="'+L+'" fill="none" stroke="#c9b58d" stroke-width="4" stroke-dasharray="3 6"/>';
    P.style.top=(y0-7)+'px';P.style.marginLeft=-(s+14)/2+'px';maglia();};
  const vesti=()=>{const m=R.scrollLeft/64;for(let i=Math.max(0,Math.floor(m)-5);i<=Math.min(98,Math.ceil(m)+5);i++){const u=Math.min(1,Math.abs(i-m));B[i].style.transform='scale('+(1-.42*u).toFixed(3)+')';B[i].style.opacity=(1-.55*u-.05*Math.min(4,Math.abs(i-m))).toFixed(3);}
    const k=Math.max(1,Math.min(99,Math.round(m)+1));if(k!==n||!R.dataset.v){B[n-1].classList.remove('on');B[n-1].setAttribute('aria-selected','false');n=k;B[n-1].classList.add('on');B[n-1].setAttribute('aria-selected','true');blocco();if(R.dataset.v){maglia();const t=performance.now();if(t-ul>34){ul=t;zTock(n%2?3:5,.1);zVib(5);}}R.dataset.v=1;}};
  let ul=0,ra=0,tf=0;const vai=(k,l)=>R.scrollTo({left:(k-1)*64,behavior:l&&!ZCALM?'smooth':'auto'});
  // quando il numero si ferma viene stampato: la stoffa prende il colpo
  let ns=n;const stampa=()=>{if(n===ns)return;ns=n;zTonf(.22);zVib(14);za(c,[{transform:'none'},{transform:'scale(1.05,.95)',offset:.25},{transform:'scale(.98,1.025)',offset:.55},{transform:'none'}],{duration:320});};
  R.onscroll=()=>{if(!ra)ra=requestAnimationFrame(()=>{ra=0;vesti();});clearTimeout(tf);tf=setTimeout(stampa,130);};for(const b of B)b.onclick=()=>vai(+b.dataset.n,1);
  R.tabIndex=0;R.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();vai(Math.max(1,Math.min(99,n+d)),0);}};
  posa();vai(n,0);vesti();requestAnimationFrame(()=>{posa();vai(n,0);vesti();});setTimeout(posa,380);document.fonts&&document.fonts.ready.then(()=>V.isConnected&&posa());
  // entra scorrendo sul filo e si ferma dondolando
  const dondola=(k,d)=>za(P,[{transform:'rotate(0)'},{transform:'rotate('+13*k+'deg)',offset:.18},{transform:'rotate('+-8*k+'deg)',offset:.42},{transform:'rotate('+4.6*k+'deg)',offset:.64},{transform:'rotate('+-2*k+'deg)',offset:.83},{transform:'none'}],{delay:d||0,duration:1300,easing:'ease-in-out'});
  za(F,[{transform:'scaleX(0)'},{transform:'none'}],{duration:260,easing:'cubic-bezier(.3,0,.2,1)'});za(P,[{translate:-UI.clientWidth+'px 0'},{translate:'0 0'}],{delay:200,duration:520,easing:'cubic-bezier(.2,.75,.3,1)'});dondola(1,200);zTock(5,.22,.58);zTonf(.16,.6);
  if(!ZCALM)setTimeout(()=>{if(P.isConnected&&!fin&&c.animate)P.animate([{rotate:'-1deg'},{rotate:'1deg'}],{duration:2500,direction:'alternate',iterations:Infinity,easing:'ease-in-out',delay:-1250});},1500);
  P.onclick=()=>{if(fin)return;zTock(2,.16);dondola(.6);};
  if(cambia){zOn('zBack',()=>fine());zOn('sS',()=>{const x=zNmSfida(n);if(x)zNmVai(x);});}
  zOn('sN',()=>{if(fin||zNmSfida(n))return;fin=1;CAR.nm=n;carSave();zVib(12);dondola(-.9);za(P,[{translate:'0 0'},{translate:'-12px 0',offset:.25},{translate:UI.clientWidth+'px 0'}],{duration:360,easing:'cubic-bezier(.5,0,.8,.4)',fill:'forwards'});za(F,[{opacity:1},{opacity:0}],{delay:220,duration:140,fill:'forwards'});setTimeout(fine,ZCALM?0:340);});}

// dalla pagina del contratto: si cambia numero quando si vuole
function zNmCambia(){const C=CAR;zMagV(carTeam(C.club),zTitleCase(C.club),()=>{ZPG=2;carHome();},1);}
function zNmVai(x){ZSFP=ZSFD.findIndex(g=>g.L.includes(x));ZSFA=x.id;ZSFQ=1;showModePicker();setTimeout(zSfApri,90);}
