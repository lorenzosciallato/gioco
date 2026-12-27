// ================= SFIDA · ZAIRE-BRASILE, 22 giugno 1974: si parte dalla punizione, sullo 0-3 =================
// dalle foto di quel giorno: maglie verdi e calzoncini gialli contro giallo e azzurro, pista rossa intorno al campo
var ZSD=null,ZSFQ=0,ZZN={nm:2,cg:'Muepo'};
const ZZK={z:{name:'ZAIRE',shirt:'#177046',shorts:'#f0c531',socks:'#177046',pill:'#177046',txt:'#ffffff',sk:()=>.36},b:{name:'BRASILE',shirt:'#f4d23c',shorts:'#2f66b8',socks:'#f4f1e6',pill:'#e0b91e',txt:'#2b2100',sk:v=>[1,.62,.42][v%3]},a:{name:'',shirt:'#22252c',shorts:'#22252c',socks:'#22252c',sk:()=>1}};
// la pelle dei calciatori: si scurisce solo l'incarnato, il resto della figura non cambia
function zPelle(g,w,h,k){if(k>=1)return;const I=g.getImageData(0,0,w,h),p=I.data;for(let i=0;i<p.length;i+=4){const r=p[i],q=p[i+1],b=p[i+2];if(p[i+3]&&r>78&&r>q+12&&q>b+4){p[i]=r*k*1.06;p[i+1]=q*k*.94;p[i+2]=b*k*.86;}}g.putImageData(I,0,0);}
// pista rossa e cartelloni dietro alle due porte
function zPista(){const C=['#f7f3e3','#2f66b8','#f7f3e3','#d65f39','#f7f3e3','#177046'];for(const [y,s] of [[0,-1],[PL,1]]){const a=wy(y+s*5.2),b=wy(y+s*30);ctx.fillStyle='#a8553c';ctx.fillRect(-W,Math.min(a,b),3*W,Math.abs(b-a));ctx.strokeStyle='rgba(247,236,214,.7)';ctx.lineWidth=Math.max(1,.07*S);for(let i=0;i<6;i++){const q=wy(y+s*(5.5+i*1.22));ctx.beginPath();ctx.moveTo(-W,q);ctx.lineTo(2*W,q);ctx.stroke();}
    const h=.95*S,t=wy(y+s*4.1)-h/2;for(let i=-3;i<14;i++){const x=wx(-3+i*6.2);ctx.fillStyle='rgba(10,30,18,.28)';ctx.fillRect(x+.12*S,t+h*.75,6.1*S,h*.6);ctx.fillStyle=C[(i+6)%6];ctx.fillRect(x,t,6.1*S,h);ctx.fillStyle=(i+6)%2?'rgba(255,255,255,.55)':'rgba(47,64,84,.45)';ctx.fillRect(x+.9*S,t+h*.36,(2.2+((i*7)%3+3)%3*.8)*S,h*.28);}}}
// ---- vecchia televisione: solo una velatura sopra al campo, niente che pesi
function zTv(on){let t=document.getElementById('zTv');if(!on){t&&t.remove();return;}if(t)return;t=document.createElement('div');t.id='zTv';stage.insertBefore(t,zst);}
// ogni sfida ha il suo protagonista, col nome storpiato: non si sceglie niente
function zZaMondo(){ZPV=1;ZSD={perso:0,vinto:0};if(CAR)CAR.cur=null;CATEGORIA='Serie A';REGION='centro';URBAN=false;STADIUM='grande';WEATHER='sereno';HOME=ZZK.z;AWAY=ZZK.b;STRDIFF=0;PLAYER=ZZN.cg;zLandFree();}
function zZaVia(scena){zZaMondo();const vai=()=>{STAT.potenza=15;STAT.tecnica=45;STAT.velocita=60;STAT.visione=45;STAT.punizioni=40;hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}try{buildStrikeBG();}catch(e){}COMM_TOP=null;zTv(1);zZaPartita(scena);};
  if(scena)zCurtain(HOME,AWAY,'<span>22 giugno 1974</span>',vai);else vai();}
// ---- la punizione
function zZaScena(){const D=[],O=[],bx=GX-1.4,by=27,G=Math.PI,P=(L,x,y,k,f)=>{const p=mk(x,y,k);p.face=f;L.push(p);return p;},mio=mk(GX+2.45,17.8,HOME);mio.face=G;
  for(let i=0;i<5;i++)P(D,GX+.2+(i-2)*.75,17.9-(i%2)*.12,HOME,G);P(D,GX+8.5,20,HOME,G+.7);P(D,GX-8.2,19,HOME,G-.6);P(D,GX+4.4,9,HOME,G);
  const br=[[-4.6,5.2],[-3.3,5.7],[-2,5.3],[-.7,5.8]].map(([x,y])=>P(O,bx+x,by+y,AWAY,0));P(O,GX+7.4,33,AWAY,-.5);P(O,GX-9.4,26,AWAY,.9);P(O,GX+7.2,14.5,AWAY,-.2);
  const ar=P(O,GX+7.6,24.5,ZZK.a,-1.4);
  M={ball:{x:bx,y:by,z:0,vx:0,vy:0,vz:0,rot:0,curve:0,ct:0},mates:[mio,...D],defs:O,keeper:Object.assign(mk(GX-.6,.9,{shirt:'#c9382f',shorts:'#23262c',socks:'#23262c',sk:()=>.36}),{react:0,dive:0,diveT:0,lift:0,down:0}),ownKeeper:Object.assign(mk(GX,PL-.9,KEEP),{lift:0,dive:0,down:0}),kicker:null,trail:[],half:'own',type:'A',auto:true,ribPos:'bottom'};
  S=zScala()*ZOOM;camX=GX;camVert();M.zz={t:0,f:0,mio,ar,br,tut:[...D,...O],bx,by,c0:camTop};st='scena';}
function zVaA(p,x,y,v,dt){const dx=x-p.x,dy=y-p.y,d=Math.hypot(dx,dy);if(d<v*dt+.05){p.x=x;p.y=y;p.vx=p.vy=0;p.moving=false;return true;}p.vx=dx/d*v;p.vy=dy/d*v;p.x+=p.vx*dt;p.y+=p.vy*dt;p.moving=true;p.phase+=dt*(v>4.2?15:11);return false;}
const zGira=(p,x,y,dt)=>{const t=Math.atan2(x-p.x,-(y-p.y));p.face+=Math.atan2(Math.sin(t-p.face),Math.cos(t-p.face))*Math.min(1,dt*7);};
function zZaUp(dt){const Z=M.zz,b=M.ball,m=Z.mio;Z.t+=dt;const t=Z.t;
  if(m.kickT!=null)m.kickT+=dt;
  if(Z.f===0){Z.br.forEach((p,i)=>{if(i===2&&t>1.2)zVaA(p,Z.bx-1.7,Z.by+4.4,1.5,dt);});if(t>2){Z.f=1;Z.t1=t;sfx('fischio');zVib(20);}}
  else if(Z.f===1){if(t>Z.t1+.35&&zVaA(m,Z.bx+.25,Z.by-.75,7.4,dt)){Z.f=2;Z.t2=t;m.kickAnim='kick';m.kickT=0;m.face=Math.PI;m.dirS=null;}}
  else if(Z.f===2){if(t>Z.t2+.05){Z.f=3;Z.t3=t;b.vx=3.2;b.vy=25;b.vz=10.5;sfx('tiro');zScossa(.45);zOnda(b.x,b.y,'255,255,255');}}
  if(Z.f>=3){if(b.z>0||b.vz>0){b.vz-=9.8*dt;b.z+=b.vz*dt;if(b.z<0){b.z=0;b.vz=Math.abs(b.vz)*.5;if(b.vz<1)b.vz=0;b.vx*=.72;b.vy*=.72;}}else{b.vx*=1-dt*.9;b.vy*=1-dt*.9;}b.x+=b.vx*dt;b.y+=b.vy*dt;b.rot+=dt*Math.hypot(b.vx,b.vy)*.5;M.trail.push({x:b.x,y:b.y,z:b.z,s:Math.hypot(b.vx,b.vy)});if(M.trail.length>60)M.trail.shift();
    for(const p of Z.tut)if(p!==Z.ar)zGira(p,b.x,b.y,dt);}
  if(Z.f===3&&!Z.d&&t>Z.t3+.5){Z.d=1;pushRibbon('TELECRONACA','Ma perché mai l\'ha fatto?','#f3a93b');}
  if(Z.f===3&&t>Z.t3+1.9){Z.f=4;Z.t4=t;sfx('fischio');}
  if(Z.f===4){const k=zVaA(Z.ar,m.x+1.9,m.y+.1,4,dt);zGira(m,Z.ar.x,Z.ar.y,dt);if(k){Z.f=5;Z.t5=t;Z.ar.face=-Math.PI/2;zTonf(.25);zVib(24);M.ribbons=[];pushRibbon('TELECRONACA','Dev\'essere ammonizione per '+PLAYER,'#f3a93b');}}
  if(Z.f===5&&t>Z.t5+2.6)zZaRiparti();
  // la camera segue il pallone e poi torna sull'arbitro
  const vh=H/S,u=Z.f===3?1:0,v=Math.min(PL+9-vh,Math.max(Z.c0,b.y-vh*.55)),q=Z.c0;camTop+=((u?v:q)-camTop)*Math.min(1,dt*(u?4.2:5));camX=GX;}
function zZaSopra(){const Z=M.zz;if(!Z||Z.f<5)return;const e=Math.min(1,(Z.t-Z.t5)*5),q=toScr(Z.ar.x,Z.ar.y),h=Math.max(18,2.1*S),x=q[0]-h*.16,y=q[1]-h*1.02-h*.34*e;ctx.save();ctx.translate(x,y);ctx.rotate(-.12);ctx.fillStyle='rgba(0,0,0,.25)';ctx.fillRect(2,3,h*.2*e,h*.29*e);ctx.fillStyle='#ffd62e';rrPath(ctx,0,0,h*.2*e,h*.29*e,1.5);ctx.fill();ctx.restore();}
// ---- dieci minuti, tre occasioni
function zZaPartita(scena){M=null;if(ZOOM!==1)setZoom(1);TEST_AWAY=true;newMatch();MATCH.away=false;MATCH.lines=[];score={h:0,a:3};KARMA=0;MATCH.min=80;MATCH.started=true;MATCH.focus=0;MATCH.energy=1;
  const c=(a,n)=>a+((Math.random()*n)|0);MATCH.plan=[c(81,2),c(84,2),c(87,2)];addLine(scena?'Punizione per il Brasile':'La punizione finisce sulla barriera','a',80);
  commSim();ZCS.min=80;ZCS.last=MATCH.lines[MATCH.lines.length-1];ZCS.ev=[{m:12,k:AWAY},{m:66,k:AWAY},{m:79,k:AWAY}];if(scena){MATCH.pending={type:'Z'};MATCH.pendingT=3.6;}else MATCH.hold=1.4;}
// dopo la punizione si torna alla telecronaca e cominciano i dieci minuti
function zZaRiparti(){M=null;st='comm';MATCH.tick=0;if(ZCS)ZCS.ev=ZCS.ev.filter(e=>!e.me);addLine('Ammonito '+PLAYER,'h',80);addLine('La punizione finisce sulla barriera','a',80);MATCH.hold=1.8;zIris();}
// le tre azioni si giocano sempre tutte: un errore non chiude la sfida
function zZaDopo(r){if(!ZSD||!r)return;if(r.sub==='Fallo subito'&&!MATCH.pending&&!(MATCH.chainMin>0))MATCH.chainMin=1;}
function zZaFine(ok){if(document.getElementById('zZa'))return;if(ok){const F=zSfFatte();F.zai1974=1;try{localStorage.setItem('sz_sfide',JSON.stringify(F));}catch(e){}}
  const o=document.createElement('div');o.id='zZa';o.setAttribute('role','dialog');if(UI.style.zoom)o.style.zoom=UI.style.zoom;for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])o.addEventListener(t,e=>e.stopPropagation());
  o.innerHTML='<b class="ta">'+score.h+' - '+score.a+'</b>'+(ok?'<img src="'+ZIC.premio+'" alt="">':'')+'<h2>'+(ok?'Sfida completata':'Sfida fallita')+'</h2><button class="zi-b" id="zzR"><span>Riprova</span></button><button class="zi-b" id="zzB">'+ZI.back+'<span>Bacheca</span></button>';
  stage.appendChild(o);za(o,[{opacity:0},{opacity:1}],{duration:220});
  [...o.children].forEach((e,i)=>za(e,[{opacity:0,transform:'translateY(34px) scale(.95)'},{opacity:1,transform:'none'}],{delay:120+i*80,duration:380,easing:EO}));
  if(ok&&!ZCALM){[0,4,7,12,16].forEach((n,i)=>zTock(n,.26,.45+i*.09));zVib([20,40,20,40,60]);}
  o.querySelector('#zzR').onclick=()=>{SND.tasto(0);o.remove();zZaPulisci();zZaVia(0);};o.querySelector('#zzB').onclick=()=>{SND.tasto(0);o.remove();zZaBacheca();};}
function zZaPulisci(){if(ZRG)st='hub';ZSD=null;ZRG=null;{const e=document.getElementById('zRg');if(e)e.remove();}ZPV=0;zTv(0);if(MATCH)MATCH.over=true;MATCH=null;M=null;res=null;aim=null;toast=null;COMM_TOP=null;ZCS=null;if(ZOOM!==1)setZoom(1);}
function zZaBacheca(){zZaPulisci();st='hub';ZSFQ=1;ZSFP=1;showModePicker();setTimeout(zSfApri,90);}
