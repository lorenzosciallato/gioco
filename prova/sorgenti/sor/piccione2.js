// ---------- IL PICCIONE IN SCENA: arriva di corsa, si stampa sullo schermo, scivola, torna su seduto sul pannello e dà la notizia ----------
const zPcI={};function zPcCarica(){return Promise.race([Promise.all(['pic_va','pic_vb','pic_vc','pic_sp','pic_st','pic_ur','pic_so','pic_p','pic_al','pic_f'].map(n=>{let m=zPcI[n];if(!m){m=zPcI[n]=new Image();m.src='i_'+n+'.webp';}return m.decode().then(()=>1,()=>0);})).then(a=>a.every(q=>q)),new Promise(r=>setTimeout(()=>r(false),6000))]);}
function zPiccione(){const W=stage.clientWidth,H=stage.clientHeight,d=Math.min(2,window.devicePixelRatio||1),cv=document.createElement('canvas');cv.id='zPic';cv.setAttribute('aria-hidden','true');cv.width=Math.round(W*d);cv.height=Math.round(H*d);stage.appendChild(cv);const g=cv.getContext('2d'),I=zPcI,Q=ZPIC,ss=zVo.ss;
  const P={W,H,via:0,f:null,pose:'',o:'A',b:'0',al:0,alv:0,alt:0,base:H,x:W/2,k:1,jy:0,jv:0,sx:1,sy:1,r:0,t:0,PI:[]};let ul=0;
  const im=(n,x,y,w,h)=>g.drawImage(I[n],x,y,w,h);
  // piume: poche, disegnate, che scendono dondolando
  const piuma=p=>{g.save();g.translate(p.x+Math.sin(p.t*3+p.f)*p.a,p.y);g.rotate(Math.sin(p.t*3+p.f)*.7+p.f);g.globalAlpha=Math.min(1,(p.d-p.t)*3);const s=p.s;g.fillStyle=p.c;g.beginPath();g.moveTo(0,-s);g.quadraticCurveTo(s*.42,-s*.2,0,s*.8);g.quadraticCurveTo(-s*.42,-s*.2,0,-s);g.fill();g.strokeStyle='#4a5668';g.lineWidth=s*.07;g.beginPath();g.moveTo(0,-s*.8);g.lineTo(0,s*1.05);g.stroke();g.restore();};
  P.piume=(x,y,n)=>{for(let i=0;i<n;i++){const a=Math.random()*6.28,v=170+Math.random()*330;P.PI.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-60,t:0,d:1.6+Math.random()*1.1,f:Math.random()*6,a:6+Math.random()*10,s:W*(.026+Math.random()*.016),c:Math.random()<.5?'#8794ab':'#5a6679'});}};
  // in piedi, a pezzi: respira dai piedi, l'ala gesticola dalla spalla, occhio e becco cambiano nella loro cella
  const inPiedi=(x,y,k)=>{const p=Q.p,w=p.w*k,h=p.h*k,E=Q.E.pic_p,F=(z,c)=>{const r=E.z[z].r,s=E.z[z].s[c],a=r[2]-r[0],b=r[3]-r[1];g.drawImage(I.pic_f,s[0],s[1],a,b,(r[0]-p.w/2)*k,(r[1]-p.h)*k,a*k,b*k);};g.save();g.translate(x,y);g.scale(1,1+.010*Math.sin(P.t*3.1));g.rotate(P.r);im('pic_p',-w/2,-h,w,h);F('o',P.o);F('b',P.b);const A=p.al;g.translate((p.spalla[0]-.5)*w,(p.spalla[1]-1)*h);g.rotate(P.al+.03*Math.sin(P.t*2.3));im('pic_al',-A.pu*A.w*k,-A.pv*A.h*k,A.w*k,A.h*k);g.restore();};
  P.disegna=()=>{g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,W,H);for(const p of P.PI)piuma(p);g.globalAlpha=1;const k=P.k,y=P.base-P.jy;g.save();g.translate(P.x,y);g.scale(P.sx,P.sy);g.translate(-P.x,-y);
    if(P.pose==='volo'){const c=['pic_va','pic_vb','pic_vc','pic_vb'][Math.floor(P.t*13)%4],q=Q.va,C=Q.volo.corpo;g.translate(P.x,y);g.rotate(P.r);im(c,-q.w*k*C[0],-q.h*k*C[1],q.w*k,q.h*k);}
    else if(P.pose==='sp'){const q=Q.sp;g.translate(P.x,y);g.rotate(P.r);im('pic_sp',-q.w*k/2,-q.h*k/2,q.w*k,q.h*k);}
    else if(P.pose==='st'){const q=Q.st;g.translate(P.x,y);g.rotate(P.r+.035*Math.sin(P.t*5.2));im('pic_st',-q.w*k*.70,-q.h*k*1.16,q.w*k*1.35,q.h*k*1.35);}
    else if(P.pose==='ur'||P.pose==='so'){const q=Q[P.pose],z=P.pose==='ur'?.45:.47;g.translate(P.x,y);g.rotate(P.r);im('pic_'+P.pose,-q.w*k*z,-q.h*k*.992,q.w*k,q.h*k);}
    else if(P.pose==='p')inPiedi(P.x,y,k);g.restore();};
  // sobbalzo e schiacciamento a molla: stessi numeri per ogni cambio di posa, così non scatta mai
  const m={s:0,v:0};P.molla=v=>{m.v+=v;};P.salta=v=>{P.jv=v;P.su=1;};
  const giro=n=>{if(P.via)return;const dt=Math.min(.04,Math.max(0,(n-(ul||n))/1000));ul=n;if(!document.hidden){P.t+=dt;m.v+=(-m.s*420-m.v*17)*dt;m.s+=m.v*dt;P.sy=1+m.s;P.sx=1-m.s*.7;P.alv+=((P.alt-P.al)*150-P.alv*15)*dt;P.al+=P.alv*dt;if(P.su){P.jy+=P.jv*dt;P.jv-=H*3.4*dt;if(P.jy<=0){P.jy=0;P.su=0;m.v-=2.4;zTonf(.22);}}for(const p of P.PI){p.t+=dt;p.vx*=1-2.6*dt;p.vy+=(70-p.vy)*2.4*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;}P.PI=P.PI.filter(p=>p.t<p.d);if(P.f)P.f(dt);try{P.disegna();}catch(e){}}requestAnimationFrame(giro);};
  P.fra=(s,f)=>new Promise(ok=>{const t0=P.t;P.f=dt=>{const q=Math.min(1,(P.t-t0)/s);if(f)f(q,dt);if(q>=1){P.f=null;ok();}};});
  P.metti=(p,o)=>{P.pose=p;if(o)Object.assign(P,o);};P.fine=()=>{P.via=1;cv.remove();};requestAnimationFrame(giro);return P;}
// il verso: due note di gola
const zPcVerso=(v,n)=>{for(let i=0;i<(n||2);i++)setTimeout(()=>{zNota(310+i*24,250,.12,.055*(v||1),'triangle');zNota(156,128,.13,.05*(v||1),'sine');},i*150);};
const zPcPausa=ms=>new Promise(r=>setTimeout(r,ZCALM?0:ms));
// la frase: becco a tempo, ala che accompagna
async function zPcParla(P,n){const B=['1','0','2','1','0','1','2','0'];for(let i=0;i<n&&!P.via;i++){P.b=B[i%8];if(i%4===0)P.alt=[.42,.05,.5,-.12][(i/4)%4|0];if(i%3===0)zNota(280+(i*37)%90,230,.06,.028,'triangle');await zPcPausa(105);}P.b='0';P.alt=0;}
async function zPcVivo(P){while(!P.via&&P.pose==='p'){await zPcPausa(1900+Math.random()*900);if(P.via||P.pose!=='p')return;const o=P.o;P.o='C';await zPcPausa(110);if(P.pose!=='p')return;P.o=o;if(Math.random()<.4){P.alt=.22;P.r=0;await zPcPausa(420);P.alt=0;}}}
// l'ingresso intero, sopra la plancia
async function zPcArriva(P){const {W,H}=P;const R=W/390;P.metti('volo',{x:W*.9,base:-H*.02,k:.05*R});for(let i=0;i<8;i++)setTimeout(()=>{if(!P.via){zNota(120,70,.07,.02+i*.007,'triangle');}},i*155);
  await P.fra(1.32,q=>{const e=q*q*(1.5*q-.5+ (1-q)*.9);P.k=(.05+.50*e)*R;P.x=W*(.9-.4*q)+Math.sin(q*11)*(1-q)*W*.10;P.base=H*(-.02+.46*q)+Math.sin(q*16)*H*.02*(1-q);P.r=-.25*(1-q)+Math.sin(q*13)*.12;});
  // contro il vetro
  P.metti('sp',{x:W/2,base:H*.41,k:.50*R,r:-.05});P.molla(-5.2);P.piume(W/2,H*.36,9);zTonf(1);zNota(190,46,.3,.2,'sine');zNota(2600,1700,.07,.05,'triangle');zVib(90);za(stage.querySelector('#ui'),[{transform:'none'},{transform:'translate(5px,-7px)'},{transform:'translate(-5px,5px)'},{transform:'translate(3px,-2px)'},{transform:'none'}],{duration:300});za(zst,[{transform:'none'},{transform:'scale(1.018) translateY(-5px)'},{transform:'none'}],{duration:300});
  await P.fra(.62);let st=0;await P.fra(1.05,q=>{const e=q*q;P.base=H*(.41+.13*e);P.r=-.05+.13*e;P.sy*=1+.05*Math.sin(q*3.1);if(q>st){st+=.14;zNota(900+Math.random()*200-q*260,760-q*260,.09,.022,'sine');}});
  await P.fra(.42,q=>{P.base=H*(.54+.85*q*q);P.r=.08+.7*q*q;});P.pose='';await zPcPausa(120);zTonf(.7);zVib(30);P.piume(P.W/2,P.H*.98,3);await zPcPausa(420);}
const zPcRiga=()=>{const s=UI.querySelector('.zsheet'),e=s&&(s.querySelector('.zem')||s),r=e.getBoundingClientRect(),q=stage.getBoundingClientRect();return r.top+r.height/2-q.top;};
