# LA PARTITA, ricalcata sul feeling dei video: inquadratura, scia, cross, ritmo, difensori, colpo
# inquadratura: porta al 27% dello schermo come nei video (prima 23%); allenamenti come prima
r("function setZoom(z){ZOOM=z;S=Math.min(W/40,H/66)*z;}","function zScala(){let k=0;try{k=TRIAL&&TRIAL.k;}catch(e){}return k?Math.min(W/40,H/66):Math.min(W/34,H/60);}\nfunction setZoom(z){ZOOM=z;S=zScala()*z;}")
r("  S=Math.min(W/40,H/66)*ZOOM;","  S=zScala()*ZOOM;")
r("camRot=0;setZoom(1);S*=1.28;","camRot=0;setZoom(1);S=Math.min(W/40,H/66)*1.28;")
r("  M=m;\n  camTarget=(bx+GX)/2;","  M=m;S=zScala()*ZOOM;\n  camTarget=(bx+GX)/2;")
# scia: segue il pallone per tre decimi, si assottiglia e sfuma
r("if(M.trail.length>14)M.trail.shift();}\n}\nfunction fail","while(M.trail.length>2&&M.trail[M.trail.length-1].t-M.trail[0].t>.3)M.trail.shift();}\n}\nfunction fail")
r("M.trail.push({x:b.x,y:b.y,z:b.z,s:Math.hypot(b.vx,b.vy)});","M.trail.push({x:b.x,y:b.y,z:b.z,s:Math.hypot(b.vx,b.vy),t:(M.tT=(M.tT||0)+dt)});")
i=b.index("    const tr=M.trail,n=tr.length;\n    for(let i=1;i<n;i++)");j=b.index("  const r=Math.max(3.6,",i)
b=b[:i]+"""    const tr=M.trail,n=tr.length,P=[],k=Math.max(1,Math.floor(n/14));for(let i=n-1;i>=0;i-=k){const p=tr[i];if(p.s<6)break;const a=toScr(p.x,p.y);P.push([a[0],a[1]-p.z*ZK*S]);}
    if(P.length>2){const w0=Math.max(4,.34*S),L=[],R=[],m=P.length-1,f=clamp((tr[n-1].s-6)/8,0,1);for(let i=0;i<=m;i++){const a=P[Math.max(0,i-1)],c=P[Math.min(m,i+1)],d=Math.hypot(c[0]-a[0],c[1]-a[1])||1,w=w0*(1-i/m)*.95+.4,nx=-(c[1]-a[1])/d*w,ny=(c[0]-a[0])/d*w;L.push([P[i][0]+nx,P[i][1]+ny]);R.push([P[i][0]-nx,P[i][1]-ny]);}
      const g=ctx.createLinearGradient(P[0][0],P[0][1],P[m][0]+.01,P[m][1]);g.addColorStop(0,'rgba(255,255,255,'+(.72*f).toFixed(3)+')');g.addColorStop(.45,'rgba(255,255,255,'+(.34*f).toFixed(3)+')');g.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=g;ctx.beginPath();L.concat(R.reverse()).forEach((q,i)=>i?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]));ctx.closePath();ctx.fill();}
  }
"""+b[j:]
# pallone un po' piu' grande, e cresce quando si alza
r("const r=Math.max(3.6,(st==='drib'?.42:.3)*S)*(1+Math.min(bz,12)*0.035);","const r=Math.max(4.4,(st==='drib'?.42:.38)*S)*(1+Math.min(bz,12)*0.07);")
# cross: il campo resta girato mentre il pallone viaggia, poi l'inquadratura cambia
r("  if(camRot){camRot=0;camTarget=(b.x+GX)/2;setCam();camVert();}\n","  M.gira=camRot?.78:0;\n")
r("function passOK(m){\n","""function zDritto(){if(!camRot)return;camRot=0;M.gira=0;camTarget=(M.ball.x+GX)/2;setCam();camVert();}   // la porta torna in alto
function passOK(m){
  zDritto();if(!M.auto)zOnda(m.x,m.y,'120,255,150');
""")
r("function shotFrom(m,sc){\n","function shotFrom(m,sc){\n  zDritto();\n");r("function parry(){\n","function parry(){\n  zDritto();zScossa(.35);\n");r("function goal(){\n","function goal(){\n  zDritto();zScossa(1);\n");r("function clearance(sub){","function clearance(sub){zDritto();");r("function deflect(d){","function deflect(d){zDritto();")
r("function checks(prevY){\n","function checks(prevY){\n  if(camRot&&M.gira&&(M.t>=M.gira||M.type!=='K'&&M.t>.4&&M.ball.y<7))zDritto();\n")
r("  if(offView()){M.outKind='view';return fail('Fuori');}","  if(!camRot&&offView()){M.outKind='view';return fail('Fuori');}")
r("  else if(b.y>camTop+vh+1)return fail('Palla persa');","  else if(!camRot&&b.y>camTop+vh+1)return fail('Palla persa');")
r("if(M&&M.half==='opp'&&(st==='fly'||st==='result')){","if(M&&!camRot&&M.half==='opp'&&(st==='fly'||st==='result')){")
r("function fail(reason){","function fail(reason){zDritto();")
# risposta del campo: un'onda su chi riceve, una piccola scossa su gol, palo e respinta
r("function bigBall(","""const ZF9={on:[],sc:0};const zOnda=(x,y,c)=>ZF9.on.push({x,y,c,t:anim}),zScossa=k=>{ZF9.sc=anim+.32;ZF9.k=k;try{navigator.vibrate&&navigator.vibrate(k>.8?[18,40,28]:14);}catch(e){}};
function zOnde(){ZF9.on=ZF9.on.filter(o=>anim-o.t<.6);for(const o of ZF9.on){const u=(anim-o.t)/.6,q=toScr(o.x,o.y),e=1-(1-u)*(1-u);ctx.strokeStyle='rgba('+o.c+','+(.85*(1-u)).toFixed(3)+')';ctx.lineWidth=Math.max(1.5,.32*S*(1-u));ctx.beginPath();ctx.ellipse(q[0],q[1],S*(.8+2.6*e),S*(.5+1.6*e),0,0,7);ctx.stroke();}}
function bigBall(""")
r("  pitchLayer(()=>{drawPitch();drawOwnGoal();drawDust();});\n","  const zs=ZF9.sc-anim;if(zs>0){const a=zs/.32*S*.42*ZF9.k;ctx.save();ctx.translate(Math.sin(anim*71)*a,Math.cos(anim*59)*a*.7);}\n  pitchLayer(()=>{drawPitch();drawOwnGoal();drawDust();});zOnde();\n")
r("  drawWeatherFX(false);\n\n  drawGate();","  if(zs>0)ctx.restore();\n  drawWeatherFX(false);\n\n  drawGate();")
r("      sfx('palo');M.loose=true;","      zScossa(.7);sfx('palo');M.loose=true;")
# difensori: sul pallone corrono i due piu' vicini, gli altri tengono la posizione; un attimo per capire dove va
r("  for(const d of M.defs){\n    if(d.cd>0)d.cd-=dt;\n","  const zV=M.rebound||M.loose?null:M.defs.map(d=>[Math.hypot(T.x-d.x,T.y-d.y),d]).sort((a,c)=>a[0]-c[0]).slice(0,2).map(q=>q[1]);\n  for(const d of M.defs){\n    if(d.cd>0)d.cd-=dt;\n")
r("    steer(d,T.x,T.y,dd<25?v:v*0.35,dt);","    if(M.t<.16&&!M.auto&&!M.rebound){steer(d,d.x,d.y,0,dt);continue;}\n    steer(d,T.x,T.y,dd<25&&(!zV||zV.includes(d))?v:v*0.3,dt);")
# il pallone da colpire e' gia' in campo quando si apre la schermata: niente attesa a vuoto
r("strike={x:dir>0?W+r:-r,","const zp=head||volley?0:(W*.13+r)/(W+2*r);\n  strike={x:dir>0?W+r-(W+2*r)*zp:-r+(W+2*r)*zp,")
r("ay:volley?2*(H*0.84+r)/(dur*dur):0,rot:0,t:0,","ay:volley?2*(H*0.84+r)/(dur*dur):0,rot:0,t:dur*zp,")
# ritmo: telecronaca piu' svelta tra un'azione e l'altra
r("const MIN_DTS=[0.3,0.14,0.05];","const MIN_DTS=[0.15,0.08,0.04];");r("const LINE_HOLD=[0.95,0.7,0.5];","const LINE_HOLD=[0.78,0.6,0.45];")
b=b.replace("[1.1,0.8,0.5][MATCH.speed-1]","[0.8,0.6,0.45][MATCH.speed-1]")
r("[2.6,2.0,1.4])[MATCH?MATCH.speed-1:0]","[2,1.6,1.2])[MATCH?MATCH.speed-1:0]")

# forza del tiro a inizio carriera: misurata sui video recenti (circa 25 unita' al secondo gia' alla prima partita). 0 = 90%, 62 = 100%, 100 = +25%
r("return Math.sqrt(0.3249+1.2518*(1-Math.exp(-p/80)));","return Math.sqrt(0.81+0.3525*(1-Math.exp(-p/80)));")
r("gl=PF<1?0.78+0.22*(PF-0.45)/0.55:","gl=PF<1?0.828+0.172*(PF-0.9)/0.1:");r("gw=PF<1?0.8+0.2*(PF-0.45)/0.55:","gw=PF<1?0.844+0.156*(PF-0.9)/0.1:")
# la porta resta sempre tutta dentro allo schermo
r("camX=half>=PW/2?PW/2:clamp(camTarget,half,PW-half);","camX=half>=PW/2?PW/2:clamp(camTarget,half,PW-half);let tr_=0;try{tr_=!!TRIAL;}catch(e){}if(!tr_&&M&&M.half==='opp'&&half>POST+2){const l=half-POST-1.6;camX=clamp(camX,GX-l,GX+l);}")

# il compagno servito: se e' libero calcia meglio (angolato e forte), se e' marcato fa quello che puo'. Cosi' il passaggio giusto paga
r("  const tx=GX+(Math.random()<0.5?-1:1)*rand(0.8,POST-0.7)+rand(-1,1);","  const lib=M.nShots>1?0:clamp((Math.min(9,...M.defs.map(d=>Math.hypot(d.x-m.x,d.y-m.y)))-1)/3.5,0,1),lt=lib>.35&&Math.random()<.25+.42*lib?(M.keeper.x>GX+.25?-1:M.keeper.x<GX-.25?1:0):0,tx=GX+(lt||(Math.random()<0.5?-1:1))*rand(0.8+1.6*lib,POST-0.7+.2*lib)+rand(-1,1)*(1-.55*lib);")
r("sp=clamp(14+d*0.35,16,24)*rand(0.95,1.05)","sp=clamp(14+d*0.35,16,24)*rand(0.95,1.05)*(1+.12*lib)")

# scia solo se il pallone si muove davvero
r("if(M.trail&&M.trail.length>2&&(st==='fly'||st==='result'||st==='sched')){","if(M.trail&&M.trail.length>2&&(st==='sched'||(st==='fly'||st==='result')&&Math.hypot(b.vx,b.vy)>4)){")
# niente dribbling e niente interviste in partita
r("return r<.075?'H':r<.1?'K':r<.12?'P':null;}","return r<.03?'K':r<.05?'P':null;}")
r("if(r.rating>=7.5&&Math.random()<.3||r.rating<5&&Math.random()<.25)Q.push(nx=>cpIntervista(C,r,nx));","")
r("function cpObj(C){","for(let i=OBJ.length;i--;)if(/dribbling|intervist/i.test(OBJ[i][1]))OBJ.splice(i,1);   // obiettivi non piu' raggiungibili\nfunction cpObj(C){")

# ---- quante occasioni, quanto attaccano gli altri, quanto pesa l'errore: tarato su 7 partite lette minuto per minuto nei video
r("mean=2+6*CAR.rel.team/100;","mean=1.9+4.4*CAR.rel.team/100;")
r("    const pg=0.22+0.03*mb+0.03*kb;","    const pg=clamp(0.22+0.045*mb+0.04*kb-STRDIFF*0.3,.1,.5);")
r("  if(Math.random()<0.12+0.015*mb+0.01*kb){","  if(Math.random()<0.108+0.016*mb+0.012*kb){")
r("clamp([0.52,0.42,0.32][MATCH.focus]-0.03*mb-0.04*kb+0.02*kg+STRDIFF*0.8,0.15,0.85)","clamp([0.42,0.32,0.23][MATCH.focus]+(CAR&&CAR.cur?.16*(1-CAR.rel.team/100):0)-0.025*mb-0.03*kb+0.02*kg+STRDIFF*0.8,0.1,0.85)")
r("[0.19,0.15,0.11][MATCH.focus]+0.025*mb+0.025*kb-0.012*kg-STRDIFF*0.3,0.04,0.4)","[0.22,0.175,0.13][MATCH.focus]+0.035*mb+0.03*kb-0.012*kg-STRDIFF*0.3,0.04,0.5)")
# ---- capitano: il compagno cammina verso il punto mentre si mira (video: 1,15 unita' al secondo) e continua mentre il pallone viaggia
r("steer(m,c.x,c.y,6.5,dt);}","steer(m,c.x,c.y,zPas(),dt);}\nconst zPas=()=>.36*RUNV[myCat()];")
r("k=Math.min(1,11/Math.max(.1,d));c.x=","k=Math.min(1,8/Math.max(.1,d));c.x=")
r("    else if(M.half==='opp'&&dd<16){steer(m,T.x,T.y,vm*0.45,dt);}","    else if(M.cmd&&M.cmd.m===m&&!M.cmd.on&&!M.cmd.done&&!M.auto){const c=M.cmd;if(Math.hypot(c.x-m.x,c.y-m.y)<.3)c.done=true;steer(m,c.x,c.y,zPas(),dt);}\n    else if(M.half==='opp'&&dd<16){steer(m,T.x,T.y,vm*0.45,dt);}")

# ================= V125 =================
# ---- potenza: 0 = 20 all'ora di gioco, 100 = 40, in linea retta: ogni punto allenato si sente (di testa non conta)
i=b.index("  const p=clamp(x,0,100);if(p<=62)return");j=b.index("}",i);b=b[:i]+"  return (20+.2*clamp(x,0,100))/26.45;"+b[j:]
r("const base=1.036*powF(pot*100)*","const base=1.036*(head?1:powF(pot*100))*")
r("(head?1:Math.pow(powF(pot*100),2))","(head?1:Math.min(1.7,Math.pow(powF(pot*100),2)))")
r("gl=PF<1?0.828+0.172*(PF-0.9)/0.1:1+(PF-1)*2.4,gw=PF<1?0.844+0.156*(PF-0.9)/0.1:1+(PF-1)*1.8;","gl=PF<1?1+(PF-1)*1.25:1+(PF-1)*1.45,gw=1+(PF-1)*.95;")

# ---- annullare il tiro: si riporta il dito dov'era partito e si lascia
r("aim.cx=p.x;aim.cy=p.y;\n  const dx=aim.sx-aim.cx,dy=aim.sy-aim.cy,len=Math.hypot(dx,dy);","aim.cx=p.x;aim.cy=p.y;\n  const dx=aim.sx-aim.cx,dy=aim.sy-aim.cy,len=Math.hypot(dx,dy);if(len>46)aim.far=1;{const n=!!aim.far&&len<28;if(n&&!aim.ann)try{navigator.vibrate&&navigator.vibrate(10);}catch(_){}aim.ann=n;}")
r("  if(aim.power<0.08){aim=null;return;}","  if(aim.power<0.08||aim.ann){aim=null;return;}")
r("  const b=M.ball,q1=toScr(b.x,b.y),sx=q1[0],sy=q1[1];\n  if(!aim","""  const b=M.ball,q1=toScr(b.x,b.y),sx=q1[0],sy=q1[1];
  if(aim&&aim.active&&aim.far){const n=aim.ann,k=aim.kA=(aim.kA||0)+((n?1:0)-(aim.kA||0))*.3,X=(x,y,R,al,l)=>{const d=R*.36;ctx.strokeStyle='rgba(255,255,255,'+al+')';ctx.lineCap='round';ctx.lineWidth=l;ctx.beginPath();ctx.arc(x,y,R,0,7);ctx.stroke();ctx.beginPath();ctx.moveTo(x-d,y-d);ctx.lineTo(x+d,y+d);ctx.moveTo(x+d,y-d);ctx.lineTo(x-d,y+d);ctx.stroke();};
    ctx.save();ctx.fillStyle='rgba(8,30,18,'+(.16+.3*k)+')';ctx.beginPath();ctx.arc(aim.sx,aim.sy,28,0,7);ctx.fill();X(aim.sx,aim.sy,28,.42+.55*k,2+1.2*k);if(n){ctx.fillStyle='rgba(8,30,18,.4)';ctx.beginPath();ctx.arc(sx,sy,1.5*S,0,7);ctx.fill();X(sx,sy,1.5*S,.95,3);}ctx.restore();if(n)return;}
  if(!aim""")

# ---- capitano: freccia di gesso, e nel punto d'arrivo l'ombra del compagno
i=b.index("  if(c&&!c.done){ctx.save();ctx.strokeStyle='#ffcf5c'");j=b.index("ctx.restore();}}",i)+len("ctx.restore();}}")
b=b[:i]+"""  if(!c||c.done)return;const m=c.m,x0=wx(m.x),y0=wy(m.y),x1=wx(c.x),y1=wy(c.y),L=Math.hypot(x1-x0,y1-y0);if(L<S*.9)return;
  const nx=-(y1-y0)/L,ny=(x1-x0)/L,bo=Math.min(L*.13,S*1.3)*(nx*(m.x<GX?1:-1)>0?1:-1),qx=(x0+x1)/2+nx*bo,qy=(y0+y1)/2+ny*bo,B=t=>[(1-t)*(1-t)*x0+2*t*(1-t)*qx+t*t*x1,(1-t)*(1-t)*y0+2*t*(1-t)*qy+t*t*y1],
    w=Math.max(2.2,S*.2),hd=Math.max(9,S*.95),te=Math.max(.2,1-hd*.8/L),N=18,A=[],Z=[],a0=Math.min(.45,S*.75/L);
  for(let i=0;i<=N;i++){const t=a0+(te-a0)*i/N,p=B(t),q=B(Math.min(1,t+.02)),d=Math.hypot(q[0]-p[0],q[1]-p[1])||1,h=w*(.35+.65*i/N),X=-(q[1]-p[1])/d*h,Y=(q[0]-p[0])/d*h;A.push([p[0]+X,p[1]+Y]);Z.push([p[0]-X,p[1]-Y]);}
  const e=B(te),dx=x1-e[0],dy=y1-e[1],D=Math.hypot(dx,dy)||1,ux=dx/D,uy=dy/D,hw=hd*.62,al=c.on?1:.72;
  ctx.save();ctx.globalAlpha=al;ctx.beginPath();A.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.lineTo(e[0]-uy*hw,e[1]+ux*hw);ctx.lineTo(e[0]+ux*hd,e[1]+uy*hd);ctx.lineTo(e[0]+uy*hw,e[1]-ux*hw);Z.reverse().forEach(p=>ctx.lineTo(p[0],p[1]));ctx.closePath();
  ctx.lineJoin='round';ctx.lineWidth=Math.max(2,S*.16);ctx.strokeStyle='rgba(8,34,18,.42)';ctx.stroke();ctx.fillStyle='#fff';ctx.fill();
  ctx.clip();const g=((anim*1.15)%1)*1.5-.25;for(const s of [0]){const p=B(clamp(g,0,1)),G=ctx.createRadialGradient(p[0],p[1],0,p[0],p[1],S*2.2),K=HOME.shirt;G.addColorStop(0,K);G.addColorStop(1,'rgba(255,255,255,0)');ctx.globalAlpha=al*.75;ctx.fillStyle=G;ctx.fillRect(p[0]-S*2.2,p[1]-S*2.2,S*4.4,S*4.4);}
  ctx.restore();
  ctx.save();ctx.globalAlpha=(c.on?.62:.42)+.08*Math.sin(anim*5);try{figure(Object.assign({},m,{x:c.x,y:c.y,vx:0,vy:0,moving:false,bubble:false,kickT:null,tackleS:null,fallS:null}));}catch(_){}ctx.restore();}"""+b[j:]
r("ctx.strokeStyle='rgba(255,207,92,'+(.8*(1-u))+')';","ctx.strokeStyle='rgba(255,255,255,'+(.85*(1-u))+')';")

# ---- suoni veri: pallone, legno, rete, guanti, fischietto e quattro stadi
r("suona:(k,v,r)=>{","get efx(){return efx;},suona:(k,v,r)=>{")
i=b.index("const sfx=()=>{},ambient=()=>{};");j=b.index("\n",i)
b=b[:i]+"""const ambient=()=>{},sfx=(n,a)=>{try{ZTIFO.ev(n,a);}catch(e){}};
const ZTIFO=(()=>{const F={},B={},SHOT=['Conclusioni','Tiri lunghi','Calci piazzati','Colpi di testa'],IN=['comm','aim','strike','hit','fly','result','final'];let lv=-1,pr=0,bed=null,bg=null,bf=null,sw=null,shot=false,ohT=-9,golK='',st0='',hub=0,coro=0,alt=0,M0=null;
  const liv=c=>{const z=ZLV(c);return z<3?0:z<5?1:z<7?2:3;},pieno=()=>ZLV(CATEGORIA)/8;                                  // quale stadio, e quanto e' pieno
  const file=k=>F[k]||(F[k]=new Promise((ok,no)=>{const s=document.createElement('script');s.src='suoni'+k+'.js';s.onload=()=>{ok((window.ZSTAD||{})[k===''?'comuni':k]);s.remove();};s.onerror=()=>{delete F[k];s.remove();no();};document.head.appendChild(s);}));
  const dec=k=>{const C=SND.ctx;if(!C||B[k])return B[k]&&B[k].p||Promise.resolve();const o=B[k]={};return o.p=file(k).then(R=>Promise.all(Object.keys(R).map(n=>{const s=atob(R[n]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Promise((y,z)=>{const q=C.decodeAudioData(u.buffer,y,z);if(q&&q.catch)q.catch(z);}).then(b=>{let a=0;if(k===''){const d=b.getChannelData(0);let m=0;for(let i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));while(a<d.length&&Math.abs(d[a])<m*.12)a++;a=Math.max(0,a/b.sampleRate-.002);}o[n]={b,a};}).catch(()=>{});}))).catch(()=>{delete B[k];});};
  const play=(k,n,v,o)=>{o=o||{};const C=SND.ctx,x=B[k]&&B[k][n];if(!C||!x||!(v>0))return null;const s=C.createBufferSource(),g=C.createGain(),t=C.currentTime+(o.t||0);s.buffer=x.b;s.playbackRate.value=o.r||1;let u=s;if(o.lp){const f=C.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp;s.connect(f);u=f;}u.connect(g);g.connect(SND.efx);
    if(o.in){g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+o.in);}else g.gain.value=v;s.start(t,x.a+(o.da||0));return {s,g};};
  const via=(q,d)=>{if(!q)return;const t=SND.ctx.currentTime;try{q.g.gain.cancelScheduledValues(t);q.g.gain.setTargetAtTime(0,t,d/3);q.s.stop(t+d+.1);}catch(e){}};
  const mio=()=>MATCH&&MATCH.away?.62:1,vg=()=>.62+.38*pieno(),uno=(...a)=>a[Math.floor(Math.random()*a.length)];                      // in trasferta i tuoi sono di meno
  const attesa=da=>{if(sw||TRIAL||!B[lv]||!B[lv].att)return;sw=play(lv,'att',(.5+.45*pieno())*(.6+.4*mio()),{da,in:da?.25:.9});};
  const basta=d=>{via(sw,d||.35);sw=null;};
  const delusi=k=>{const n=SND.ctx?SND.ctx.currentTime:0;basta(.4);if(TRIAL||n-ohT<1.6)return;ohT=n;play(lv,uno('no1','no1','no2'),vg()*mio()*(k||1),{t:.06,r:.97+Math.random()*.06});};
  const segna=me=>{const k=(MATCH?MATCH.min:0)+'|'+score.h+'|'+score.a;if(TRIAL||k===golK)return;golK=k;basta(.8);const aw=MATCH&&MATCH.away;alt^=1;
    if(me){play(lv,alt?'gol1':'gol2',vg()*(aw?.7:1),{t:.05});if(aw)play(lv,'no3',.3,{t:.25});}
    else if(aw)play(lv,alt?'gol2':'gol1',vg()*.8,{t:.05});else{play(lv,lv?'no3':'no2',vg()*.95,{t:.1});if(lv)play(lv,'gol2',.16*vg(),{t:.15,lp:1500});}};
  const ev=(n,a)=>{if(!SND.ctx||!(TRIAL||MATCH))return;
    if(n==='calcio'){const h=M.type==='E',f=Math.min(1,Math.hypot(M.ball.vx,M.ball.vy)/36);if(h)play('','t'+uno(1,3),.9,{r:.82});else{play('',f>.55?uno('k3','k4','k1'):uno('k1','k2'),.32+.68*f,{r:1.06-.16*f+Math.random()*.06});}
      shot=M.half==='opp'&&(SHOT.includes(M.cat)||M.type==='E'&&M.cat!=='Passaggi corti');if(shot)attesa(3.1);else basta(.6);}
    else if(n==='mira'){if(M&&M.half==='opp'&&SHOT.includes(M.cat))attesa(0);}
    else if(n==='tiro'){play('',uno('k1','k3','k4'),.62,{r:.98+Math.random()*.08});shot=true;attesa(3.3);}
    else if(n==='tocco')play('','t'+uno(1,3,5,6),.55,{r:.95+Math.random()*.1});
    else if(n==='parata'){play('','guanto',1);play('','t5',.5,{r:.8});if(shot)delusi();shot=false;}
    else if(n==='palo'){play('','palo',1);play('','t3',.35,{r:.7});delusi(1.1);shot=false;}
    else if(n==='gol'){if(st==='fly')play('','rete',.95);shot=false;segna(true);}
    else if(n==='subito'){play('','rete',.7);segna(false);}
    else if(n==='oh'){if(st==='comm')segna(false);}
    else if(n==='fuori'){if(a==='Fuorigioco'){play('','fb',.5);basta();}else if(shot)delusi(a==='Fuori'?1:.75);else basta(.5);shot=false;}
    else if(n==='fallo')play('','fb',.55);
    else if(n==='fischio'){const over=MATCH&&MATCH.min>=90&&!MATCH.so;play('',over||!MATCH.started?'fl':'fb',.5);if(over){play('','fb',.5,{t:.75});play('','fl',.5,{t:1.3});if(!TRIAL)play(lv,score.h>score.a?'gol2':score.h<score.a?'no3':'app',vg()*mio()*.7,{t:1.7});}else if(MATCH.min===45){play('','fb',.5,{t:.6});if(!TRIAL)play(lv,'app',.6*vg(),{t:.9});}}};
  // il pubblico c'e' solo durante la partita; trattiene il fiato quando stai per calciare
  const segui=()=>{const C=SND.ctx;if(!C||C.state!=='running')return;const n=C.currentTime,ok=MATCH&&!TRIAL&&!ZHUB&&IN.includes(st),dr=TRIAL&&!ZHUB;
    if(ZHUB){if(!hub)hub=n;else if(n-hub>1.5&&hub>0){hub=-1;dec('');if(CAR&&CAR.cat)file(liv(CAR.cat)).catch(()=>{});}}else hub=0;
    if(dr)dec('');
    if(ok){const k=liv(CATEGORIA);if(k!==lv){if(lv>=0)delete B[lv];lv=k;golK='';}dec('');dec(lv);if(MATCH!==M0){M0=MATCH;golK='';shot=false;coro=n+14+Math.random()*12;}
      if(!bed&&B[lv]&&B[lv].fondo){const x=B[lv].fondo.b;bed=C.createBufferSource();bed.buffer=x;bed.loop=true;bed.loopStart=.12;bed.loopEnd=x.duration-.18-(x.duration>17?0:0);bf=C.createBiquadFilter();bf.type='lowpass';bf.frequency.value=16000;bg=C.createGain();bg.gain.value=0;bed.connect(bf);bf.connect(bg);bg.connect(SND.efx);bed.start(n,Math.random()*(x.duration-1));st0='';}
      const tg=st==='strike'||st==='hit'?'fiato':st==='aim'?'mira':st==='comm'||st==='final'?'comm':'gioco';if(bed&&tg!==st0){st0=tg;const a=vg(),q={fiato:[.3,650,.12],mira:[.72,9000,.35],comm:[.85,16000,.5],gioco:[1,16000,.2]}[tg];bg.gain.setTargetAtTime(a*q[0],n,q[2]);bf.frequency.setTargetAtTime(q[1],n,q[2]);}
      if(st==='comm'&&MATCH.started&&!MATCH.halftime&&!MATCH.pending&&n>coro){coro=n+22+Math.random()*20;play(lv,B[lv]&&B[lv].coro&&Math.random()<.6?'coro':'app',(.35+.3*pieno()),{in:.6});}
      if(st!=='strike'&&st!=='hit'&&st!=='fly'&&sw)basta(.5);
    }else if(bed){const s=bed,g=bg;bed=null;basta(.4);g.gain.cancelScheduledValues(n);g.gain.setTargetAtTime(0,n,.25);try{s.stop(n+1.2);}catch(e){}}};
  return {ev,segui,liv,get stato(){return {lv,bed:!!bed,sw:!!sw,shot,st0,B:Object.keys(B).map(k=>k+':'+Object.keys(B[k]).length)};}};})();"""+b[j:]
r("last=now;if(dt>0.033)dt=0.033;zHubSync();","last=now;if(dt>0.033)dt=0.033;zHubSync();try{ZTIFO.segui();}catch(e){}")
r("function startStrike(){\n","function startStrike(){\n  sfx('mira');\n")
r("function shotFrom(m,sc){\n  zDritto();\n","function shotFrom(m,sc){\n  zDritto();sfx('tiro');\n")
r("if(reason==='Parato')sfx('parata');else if(reason==='Fuori')sfx('oh');","if(reason==='Parato')sfx('parata');else sfx('fuori',reason);")
r("  zDritto();if(!M.auto)zOnda(m.x,m.y,'120,255,150');","  zDritto();if(!M.auto){zOnda(m.x,m.y,'120,255,150');sfx('tocco');}")
r("function afterFoul(who,fx,fy){\n","function afterFoul(who,fx,fy){\n  sfx('fallo');\n")
r("MATCH.started=true;addLine(\"Calcio d'inizio\",'n',0);return;","sfx('fischio');MATCH.started=true;addLine(\"Calcio d'inizio\",'n',0);return;")
r("newMatch();sfx('fischio');});}","newMatch();});}")
r("C.shot=true;d.kickT=0;","C.shot=true;sfx('spazza');d.kickT=0;")
r("function endCounter(kind,m,ex){\n","function endCounter(kind,m,ex){\n  sfx(kind==='goal'?'subito':kind==='save'?'nostra':kind==='foul'?'fallo':'spazza');\n")
r("    else if(n==='oh'){if(st==='comm')segna(false);}","    else if(n==='nostra'){play('','guanto',1);play('','t5',.5,{r:.8});if(!TRIAL)play(lv,MATCH.away?'no1':'app',vg()*.8,{t:.15});}\n    else if(n==='spazza')play('',uno('k1','k2'),.6);\n    else if(n==='oh'){if(st==='comm')segna(false);}")

# ================= V126: colonna sonora come nei video: il pubblico non si ferma mai, pochi suoni e forti =================
i=b.index("const ZTIFO=(()=>{");j=b.index("};})();",b.index("get stato(){",i))+len("};})();")
b=b[:i]+"""const ZTIFO=(()=>{const F={},B={},SHOT=['Conclusioni','Tiri lunghi','Calci piazzati','Colpi di testa'],IN=['comm','aim','strike','hit','fly','result','final'];let lv=-1,letto=null,shot=false,ohT=-9,golK='',hub=0,onda=0,alt=0,M0=null,te=0,bT=0,bV=0,mk=0,t0=0;
  const liv=c=>{const z=ZLV(c);return z<3?0:z<5?1:z<7?2:3;},pieno=()=>ZLV(CATEGORIA)/8;
  const file=k=>F[k]||(F[k]=new Promise((ok,no)=>{const s=document.createElement('script');s.src='suoni'+k+'.js';s.onload=()=>{ok((window.ZSTAD||{})[k===''?'comuni':k]);s.remove();};s.onerror=()=>{delete F[k];s.remove();no();};document.head.appendChild(s);}));
  const dec=k=>{const C=SND.ctx;if(!C||B[k])return B[k]&&B[k].p||Promise.resolve();const o=B[k]={};return o.p=file(k).then(R=>Promise.all(Object.keys(R).map(n=>{const s=atob(R[n]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Promise((y,z)=>{const q=C.decodeAudioData(u.buffer,y,z);if(q&&q.catch)q.catch(z);}).then(b=>{let a=0;if(k===''){const d=b.getChannelData(0);let m=0;for(let i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));while(a<d.length&&Math.abs(d[a])<m*.12)a++;a=Math.max(0,a/b.sampleRate-.002);}o[n]={b,a};}).catch(()=>{});}))).catch(()=>{delete B[k];});};
  const play=(k,n,v,o)=>{o=o||{};const C=SND.ctx,x=B[k]&&B[k][n];if(!C||!x||!(v>0))return null;const s=C.createBufferSource(),g=C.createGain();s.buffer=x.b;s.playbackRate.value=o.r||1;let u=s;if(o.lp){const f=C.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp;s.connect(f);u=f;}u.connect(g);g.connect(SND.efx);g.gain.value=v;s.start(C.currentTime+(o.t||0),x.a);return s;};
  const uno=(...a)=>a[Math.floor(Math.random()*a.length)],mio=()=>MATCH&&MATCH.away?.75:1,vg=()=>(TRIAL?.55:.84+.16*pieno()),ora=()=>SND.ctx?SND.ctx.currentTime:0;
  const sale=(v,d)=>{const n=ora();if(n>bT||v>=bV){bV=v;bT=n+(d||1.2);}};                                              // un'ondata del pubblico: sale, poi si scioglie da sola
  const delusi=k=>{const n=ora();if(n-ohT<1.6)return;ohT=n;play(lv,uno('no1','no1','no2'),vg()*mio()*(k||1),{t:.04,r:.97+Math.random()*.06});};
  const segna=me=>{const k=(MATCH?MATCH.min:0)+'|'+score.h+'|'+score.a;if(!TRIAL&&k===golK)return;golK=k;const aw=MATCH&&MATCH.away;alt^=1;
    if(me){play(lv,alt?'gol1':'gol2',vg()*(aw?.85:1),{t:.02});sale(1,3.2);}
    else if(aw){play(lv,alt?'gol2':'gol1',vg()*.9,{t:.02});sale(.9,2.6);}else{play(lv,'no3',vg(),{t:.05});play(lv,'gol2',.2*vg(),{t:.1,lp:1400});}};
  const ev=(n,a)=>{if(!SND.ctx||!(TRIAL||MATCH))return;
    if(n==='colpo'){const h=M.type==='E',f=aim?aim.power:.7,p=(STAT.potenza||0)/100;if(h)play('','t'+uno(1,3),1,{r:.8});else play('',f>.5?uno('k2','k3','k4'):'k1',.56+.34*f,{r:1.1-.14*f-.08*p+Math.random()*.05});mk=ora();}
    else if(n==='calcio'){if(ora()-mk>.9)play('',uno('k1','k2'),.7);else play('','t'+uno(1,3,5),.5,{r:.9});shot=M.half==='opp'&&(SHOT.includes(M.cat)||M.type==='E'&&M.cat!=='Passaggi corti');sale(shot?1:.4,shot?1.5:.6);}
    else if(n==='tiro'){play('',uno('k1','k2','k3'),.75,{r:.98+Math.random()*.08});shot=true;sale(1,1.5);}
    else if(n==='tocco')play('','t'+uno(1,3,5),.6,{r:.95+Math.random()*.1});
    else if(n==='parata'){play('','guanto',1);if(shot)delusi();shot=false;}
    else if(n==='palo'){play('','palo',1);delusi(1.1);shot=false;}
    else if(n==='gol'){if(st==='fly')play('','rete',.8);shot=false;segna(true);}
    else if(n==='subito'){play('','rete',.6);segna(false);}
    else if(n==='nostra'){play('','guanto',1);if(!TRIAL)play(lv,MATCH.away?'no1':'app',vg(),{t:.1});}
    else if(n==='spazza')play('','k1',.6);
    else if(n==='oh'){if(st==='comm')segna(false);}
    else if(n==='fuori'){if(a==='Fuorigioco')play('','fb',.5);else if(shot)delusi(a==='Fuori'?1:.8);shot=false;}
    else if(n==='fallo')play('','fb',.55);
    else if(n==='riga'){if(!a||a==='n')return;sale(a==='h'?.42:.34,1);}
    else if(n==='fischio'){const over=MATCH&&MATCH.min>=90&&!MATCH.so;play('',over||!MATCH.started?'fl':'fb',.55);if(!MATCH.started)sale(.8,2);if(over){play('','fb',.55,{t:.75});play('','fl',.55,{t:1.3});play(lv,score.h>score.a?'gol2':score.h<score.a?'no3':'app',vg()*mio()*.85,{t:1.6});}else if(MATCH.min===45){play('','fb',.55,{t:.6});play(lv,'app',vg(),{t:.8});}}};
  const giro=(n,x)=>{const C=SND.ctx,s=C.createBufferSource(),g=C.createGain();s.buffer=x;s.loop=true;s.loopStart=.12;s.loopEnd=16.12;g.gain.value=0;s.connect(g);g.connect(SND.efx);s.start(n,.12+Math.random()*15);return {s,g};};
  // il brusio e' sempre acceso, dal prima del calcio d'inizio alla fine; il pubblico caldo gli sale sopra con la tensione
  const segui=()=>{const C=SND.ctx;if(!C||C.state!=='running')return;const n=C.currentTime,dt=Math.min(.1,n-t0);t0=n;const ok=(MATCH||TRIAL)&&!ZHUB&&IN.includes(st);
    if(ZHUB){if(!hub)hub=n;else if(hub>0&&n-hub>1.2){hub=-1;dec('');if(CAR&&CAR.cat)file(liv(CAR.cat)).catch(()=>{});}}else hub=0;
    if(!ok){if(letto){const L=letto;letto=null;for(const q of [L.a,L.b]){q.g.gain.cancelScheduledValues(n);q.g.gain.setTargetAtTime(0,n,.45);try{q.s.stop(n+2.4);}catch(e){}}}return;}
    const k=liv(CATEGORIA);if(k!==lv){if(lv>=0)delete B[lv];lv=k;golK='';}dec('');dec(lv);if(MATCH!==M0){M0=MATCH;golK='';shot=false;te=0;bT=0;onda=n+4;}
    if(!letto&&B[lv]&&B[lv].fondo&&B[lv].caldo){letto={k:lv,a:giro(n,B[lv].fondo.b),b:giro(n,B[lv].caldo.b),va:0,vb:0};}
    if(!letto)return;
    if(letto.k!==lv){for(const q of [letto.a,letto.b]){q.g.gain.setTargetAtTime(0,n,.3);try{q.s.stop(n+1.6);}catch(e){}}letto=null;return;}
    if(n>onda){onda=n+5+Math.random()*7;sale(.28+Math.random()*.3,.8+Math.random()*1.2);}
    const opp=M&&M.half==='opp',base=st==='strike'||st==='hit'?(opp?.72:.42):st==='aim'?(opp?.36:.24):st==='fly'?(shot?1:.4):.14,to=Math.max(base,n<bT?bV:0);
    te+=(to-te)*(1-Math.exp(-dt/(to>te?(st==='strike'?.9:.22):1.5)));
    const g=vg(),va=g,vb=g*te*1.35;if(Math.abs(va-letto.va)>.01){letto.va=va;letto.a.g.gain.setTargetAtTime(va,n,.25);}if(Math.abs(vb-letto.vb)>.012){letto.vb=vb;letto.b.g.gain.setTargetAtTime(vb,n,.05);}};
  return {ev,segui,liv,get stato(){return {lv,letto:letto&&[+letto.va.toFixed(2),+letto.vb.toFixed(2)],shot,te:+te.toFixed(2)};}};})();"""+b[j:]
r("mis:false,high:!!(s.volley","mis:false,sn:sfx('colpo'),high:!!(s.volley")
r("function addLine(text,team,min,isGoal){","function addLine(text,team,min,isGoal){if(!isGoal&&MATCH.started)sfx('riga',team);")

# ================= V127 =================
# ---- capitano: freccia dritta e bianca, solo mentre si trascina
i=b.index("  if(!c||c.done)return;const m=c.m,x0=wx(m.x)");j=b.index("catch(_){}ctx.restore();}",i)+len("catch(_){}ctx.restore();}")
b=b[:i]+"""  if(!c||!c.on)return;const x0=wx(c.m.x),y0=wy(c.m.y)-S*.75,x1=wx(c.x),y1=wy(c.y)-S*.75,L=Math.hypot(x1-x0,y1-y0);if(L<S*1.2)return;const w=Math.max(1.8,S*.2),hw=Math.max(6,S*.8),hl=Math.min(L*.6,Math.max(9,S*1.35));
  ctx.save();ctx.translate(x0,y0);ctx.rotate(Math.atan2(y1-y0,x1-x0));ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(0,-w);ctx.lineTo(L-hl,-w);ctx.lineTo(L-hl,-hw);ctx.lineTo(L,0);ctx.lineTo(L-hl,hw);ctx.lineTo(L-hl,w);ctx.lineTo(0,w);ctx.closePath();ctx.fill();ctx.restore();}"""+b[j:]
b=b.replace("if(!(CAR&&CAR.cur&&CAR.cap)||M.cmdN","if(!(ZPV||CAR&&CAR.cur&&CAR.cap)||M.cmdN")
r("function drawCmd(){if(!CAR||!CAR.cur||!CAR.cap||st!=='aim')return;","function drawCmd(){if(!(ZPV||CAR&&CAR.cur&&CAR.cap)||st!=='aim')return;")

# ---- delusione: dopo il lamento il pubblico resta giu' per qualche secondo
r("lv=-1,letto=null,shot=false","lv=-1,letto=null,giu=0,pv=null,shot=false")
r("if(n-ohT<1.6)return;ohT=n;","if(n-ohT<1.6)return;ohT=n;giu=n+4.2;bV=0;bT=0;")
r("else{play(lv,'no3',vg(),{t:.05});play(lv,'gol2',.2*vg(),{t:.1,lp:1400});}","else{giu=n9()+5;bV=0;play(lv,'no3',vg(),{t:.03});play(lv,'gol2',.13*vg(),{t:.1,lp:1200});}")
r("const segna=me=>{","const n9=()=>ora(),segna=me=>{")
r("if(me){play(lv,alt?'gol1':'gol2',vg()*(aw?.85:1),{t:.02});sale(1,3.2);}","if(me){giu=0;play(lv,alt?'gol1':'gol2',vg()*(aw?.9:1.06),{t:0});sale(1,5);}")
r("const g=vg(),va=g,vb=g*te*1.35;","const g=vg()*(n<giu?.66:1),va=g,vb=g*te*(n<giu?.5:1.35);")
# ---- pannello di prova: si sente il pubblico di ogni categoria e si gioca una partita
r("  return {ev,segui,liv,get stato()","""  const zitto=d=>{const P=pv;pv=null;if(!P)return;const n=ora();for(const q of P.g)try{q.gain.cancelScheduledValues(n);q.gain.setTargetAtTime(0,n,(d||.4)/3);}catch(e){}for(const s of P.s)try{s.stop(n+(d||.4)+.3);}catch(e){}clearTimeout(P.t);};
  const prova=async(c,q)=>{zitto(.25);const C=SND.ctx;if(!C)return 0;const k=liv(c),T=pv={g:[],s:[],t:0};for(const x in B)if(x!==''&&+x!==k&&+x!==lv)delete B[x];await Promise.all([dec(''),dec(k)]);if(pv!==T||!B[k]||!B[k].fondo)return 0;
    const n=C.currentTime+.05,v=.84+.16*ZLV(c)/8,A=giro(n,B[k].fondo.b),D=giro(n,B[k].caldo.b),Z=C.createGain();A.g.gain.setTargetAtTime(v,n,.2);D.g.gain.setValueAtTime(.12*v,n);D.g.gain.linearRampToValueAtTime(1.3*v,n+2.3);Z.gain.value=v*1.06;Z.connect(SND.efx);
    const via=(p,m,t)=>{const x=B[p][m],s=C.createBufferSource();s.buffer=x.b;s.connect(Z);s.start(n+t,x.a);T.s.push(s);return x.b.duration;};via('','k3',2.0);let d;if(q==='gol'){via('','rete',2.62);alt^=1;d=via(k,alt?'gol1':'gol2',2.62);D.g.gain.setTargetAtTime(.2,n+7,1.5);}else{via('','guanto',2.55);d=via(k,uno('no1','no2'),2.58);A.g.gain.setTargetAtTime(.62*v,n+2.7,.2);D.g.gain.setTargetAtTime(.05,n+2.6,.15);}
    T.g.push(A.g,D.g,Z);T.s.push(A.s,D.s);T.t=setTimeout(()=>{if(pv===T)zitto(1.2);},(2.6+d)*1000);return 2.6+d;};
  return {ev,segui,liv,prova,zitto,get pv(){return !!pv;},get stato()""")
r("setInterval(()=>SND.scena(UI.style.display==='none'","setInterval(()=>SND.scena(ZTIFO.pv||UI.style.display==='none'")
r("function showCatPicker(){","""var ZPV=0,ZPVC='Terza Categoria',ZPVP=30;
function zPvGioca(){const c=ZPVC,L=LG0[c]||LG0['Terza Categoria'],a=CT_ALL[pick(L)];let o=a;while(o===a)o=CT_ALL[pick(L)];ZTIFO.zitto(.5);ZPV=1;CATEGORIA=c;REGION='centro';URBAN=false;STADIUM=lgi(c)>6?'grande':'piccolo';WEATHER='sereno';HOME=kitOf(a,null);AWAY=kitOf(o,HOME);STRDIFF=ZIMP.dif===0?.07:ZIMP.dif===2?-.07:0;if(lgi(c)>5)zLandFree();zLandOf(a);
    TEST_AWAY=true;zCurtain(a,o,'<span>'+c+'</span>',()=>{STAT.potenza=ZPVP;STAT.tecnica=STAT.velocita=STAT.visione=STAT.punizioni=Math.max(35,ZPVP);hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}try{buildStrikeBG();}catch(e){}newMatch();MATCH.away=false;});}
function zPvFine(){ZPV=0;if(MATCH)MATCH.over=true;MATCH=null;M=null;res=null;aim=null;st='hub';showModePicker();setTimeout(()=>zProvaApri(1),60);}
function zProvaApri(d){const N=UI.querySelector('.zmbtns');if(!N)return;const S0=UI.querySelector('.zimp');if(S0)S0.style.display='none';N.style.display='none';
  const S=document.createElement('section');S.className='zimp zpv';S.setAttribute('aria-label','Prova le categorie');
  S.innerHTML='<div class="zi-c"><h2>Prova le categorie</h2><div class="zp-g" role="radiogroup" aria-label="Categoria">'+LGO.map(c=>'<button role="radio" data-c="'+c+'">'+c.replace(' Categoria','')+'</button>').join('')+'</div><label class="zi-r"><span>Potenza</span><span class="zi-s"><u></u><i></i><img src="'+ZIC.pallone+'" alt=""><input type="range" id="zp_p" min="0" max="100" step="1" value="'+ZPVP+'" aria-label="Potenza"></span><b></b></label><div class="zp-s"><button data-q="gol">Senti il gol</button><button data-q="no">Senti la delusione</button></div></div><button class="zi-b" id="zpGo"><span>Gioca la partita</span></button><button class="zi-b zp-x" id="zpBk">'+ZI.back+'<span>Indietro</span></button>';
  (S0||N).after(S);const pill=()=>S.querySelectorAll('[data-c]').forEach(q=>q.setAttribute('aria-checked',q.dataset.c===ZPVC)),I=S.querySelector('input'),R=S.querySelector('.zi-s'),m=()=>{const v=ZPVP=+I.value;R.style.setProperty('--v',v/100);R.style.setProperty('--g',(v*7.2)+'deg');R.parentNode.querySelector('b').textContent=v;};pill();m();I.oninput=m;
  S.onclick=e=>{const q=e.target.closest('button');if(!q)return;if(q.dataset.c){ZPVC=q.dataset.c;pill();SND.tasto(0);ZTIFO.zitto(.3);S.querySelectorAll('[data-q]').forEach(x=>x.classList.remove('on'));}
    else if(q.dataset.q){S.querySelectorAll('[data-q]').forEach(x=>x.classList.toggle('on',x===q));const t=S.t=(S.t||0)+1;SND.on().then(()=>ZTIFO.prova(ZPVC,q.dataset.q)).then(s=>setTimeout(()=>{if(S.t===t)q.classList.remove('on');},(s||0)*1000));}
    else if(q.id==='zpGo'){SND.tasto(0);zPvGioca();}
    else{SND.tasto(0);ZTIFO.zitto(.4);S.remove();if(S0)S0.style.display='';else showModePicker();}};
  [...S.children].forEach((c,i)=>za(c,[{opacity:0,transform:'translateX(70px) scale(.96)'},{opacity:1,transform:'translateX(-5px)',offset:.7},{opacity:1,transform:'none'}],{delay:i*60,duration:380,easing:EO}));}
{const s=document.createElement('style');s.textContent='#ui .zimp h2{text-align:left}#ui .zp-g{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-bottom:6px}#ui .zpv .zp-g button,#ui .zpv .zp-s button{all:unset;box-sizing:border-box;height:42px;border-radius:10px;background:rgba(0,0,0,.26);color:#cfe0d3;text-align:center;font:700 16px/42px var(--B);cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .2s,color .2s}#ui .zpv .zp-g button[aria-checked=true],#ui .zpv .zp-s button.on{background:var(--terra);color:#fff;box-shadow:inset 0 -3px 0 rgba(0,0,0,.18)}#ui .zpv .zp-s{display:grid;grid-template-columns:1fr 1.35fr;gap:6px}#ui .zpv .zp-s button{background:rgba(255,255,255,.14);color:#fff}#ui .zpv button:active{transform:scale(.97)}#ui .zpv button:focus-visible{outline:3px solid #fff;outline-offset:-3px}#ui .zimp .zp-x,#ui .zimp .zp-a{background:#0f3d25;border:2px solid var(--gess)}@media(max-height:700px){#ui .zpv .zp-g button,#ui .zpv .zp-s button{height:36px;line-height:36px}#ui .zpv.zimp{gap:7px;margin-top:10px}}';document.head.appendChild(s);}
function showCatPicker(){""")
r("+bar('fx','Effetti')+'</div><button class=\"zi-b\" id=\"ziBack\">","+bar('fx','Effetti')+'</div><button class=\"zi-b zp-a\" id=\"ziPv\"><span>Prova le categorie</span></button><button class=\"zi-b\" id=\"ziBack\">")
r("    S.querySelector('#ziBack').onclick=","    S.querySelector('#ziPv').onclick=()=>{SND.tasto(0);zProvaApri();};\n    S.querySelector('#ziBack').onclick=")
r("if(st==='final'){if(MATCH.overT>1){if(CAR&&CAR.cur)carFinish();","if(st==='final'){if(MATCH.overT>1){if(ZPV)zPvFine();else if(CAR&&CAR.cur)carFinish();")
r("&&!MATCH.over&&CAR&&CAR.cur&&!CAR.live&&!document.getElementById('zcur');","&&!MATCH.over&&(ZPV||CAR&&CAR.cur&&!CAR.live)&&!document.getElementById('zcur');")
r("SND.tasto(0);ZDIR='back';CAR.cur=null;CAR.live=null;MATCH.over=true;","SND.tasto(0);ZDIR='back';if(ZPV){zPB.hidden=true;zPvFine();return;}CAR.cur=null;CAR.live=null;MATCH.over=true;")

# ================= V128: delusioni vere a scelta, applausi ai passaggi, pubblico che segue anche la telecronaca =================
r("alt=0,M0=null,te=0","alt=0,appT=-9,M0=null,te=0")
r("play(lv,uno('no1','no1','no2'),vg()*mio()*(k||1),{t:.04,r:.97+Math.random()*.06});","delus((k||1)*mio(),.02);")
r("  const n9=()=>ora(),segna=me=>{","""  const quale=()=>{let v=0;try{v=+localStorage.getItem('z_del')||0;}catch(e){}return v>0&&v<5?v:1;},peso=()=>[.62,.76,.9,1][Math.max(0,lv)];      // quale delusione, e quanta gente c'e'
  const delus=(k,t)=>play('','d'+quale(),k*peso()*vg(),lv<1?{t,lp:5200}:{t});
  const plaudi=(k,t)=>{const n=ora();if(n-appT<2.2)return;appT=n;play(lv,'app',k*vg(),{t:t||0});};
  const n9=()=>ora(),segna=me=>{""")
r("if(aw)play","if(aw)play") if b.count("if(aw)play")==1 else None
b=b.replace("play(lv,'no3',vg(),{t:.03});","delus(1,.03);")
b=b.replace("play(lv,MATCH.away?'no1':'app',vg(),{t:.1});","MATCH.away?delus(.8,.1):plaudi(1.1,.1);")
b=b.replace("play(lv,score.h>score.a?'gol2':score.h<score.a?'no3':'app',vg()*mio()*.85,{t:1.6});","if(score.h<score.a)delus(.9*mio(),1.6);else play(lv,score.h>score.a?'gol2':'app',vg()*mio()*.85,{t:1.6});")
r("    else if(n==='tocco')play('','t'+uno(1,3,5),.6,{r:.95+Math.random()*.1});","""    else if(n==='tocco'){play('','t'+uno(1,3,5),.6,{r:.95+Math.random()*.1});if(!TRIAL){plaudi(mio()*(M.dist>=20||M.type==='B'||M.type==='K'?1.15:.85),.12);sale(.5,1);}}
    else if(n==='attacco'){sale(a==='h'?.8:.6,2.2);}
    else if(n==='sfuma'){if(a==='h')delusi(.7);else if(MATCH.away)delusi(.6);else plaudi(.8,.05);}""")
r("addLine(q.text,q.team,null,q.goal);}","addLine(q.text,q.team,null,q.goal);if(!q.goal)sfx('sfuma',q.team);}")
r("addLine(pick(SIMIN)(name),team,m);","addLine(pick(SIMIN)(name),team,m);sfx('attacco',team);")
r("addLine('Contropiede '+AWAY.name+'!','a',m);","addLine('Contropiede '+AWAY.name+'!','a',m);sfx('attacco','a');")
r("    else if(n==='riga'){if(!a||a==='n')return;sale(a==='h'?.42:.34,1);}","    else if(n==='riga'){if(!a||a==='n')return;sale(a==='h'?.45:.34,1);}")
# pannello
r("const via=(p,m,t)=>{const x=B[p][m],s=C.createBufferSource();","const via=(p,m,t,k)=>{const x=B[p][m],s=C.createBufferSource();")
r("s.buffer=x.b;s.connect(Z);s.start(n+t,x.a);T.s.push(s);","s.buffer=x.b;const w=C.createGain();w.gain.value=k||1;s.connect(w);w.connect(Z);s.start(n+t,x.a);T.s.push(s);")
r("else{via('','guanto',2.55);d=via(k,uno('no1','no2'),2.58);","else if(q==='app'){via('','t3',2.5);d=via(k,'app',2.55);D.g.gain.setTargetAtTime(.25,n+3.4,.6);}else{via('','guanto',2.55);d=via('','d'+q,2.58,[.62,.76,.9,1][k]);")
r("<button data-q=\"gol\">Senti il gol</button><button data-q=\"no\">Senti la delusione</button></div></div>","<button data-q=\"gol\">Senti il gol</button><button data-q=\"app\">Senti gli applausi</button></div><div class=\"zp-d\"><span>Delusione</span>'+[1,2,3,4].map(q=>'<button data-q=\"'+q+'\" aria-label=\"Delusione '+q+'\">'+q+'</button>').join('')+'</div></div>")
r("else if(q.dataset.q){S","else if(q.dataset.q){if(+q.dataset.q)try{localStorage.setItem('z_del',q.dataset.q);}catch(e){}scelta();S")
r("pill();m();I.oninput=m;","const scelta=()=>{let v=1;try{v=+localStorage.getItem('z_del')||1;}catch(e){}S.querySelectorAll('.zp-d button').forEach(q=>q.classList.toggle('sel',+q.dataset.q===v));};pill();m();scelta();I.oninput=m;")
r("#ui .zpv button:active{","#ui .zpv .zp-d{display:grid;grid-template-columns:1.6fr repeat(4,1fr);gap:6px;align-items:center;margin-top:6px;font:600 17px/1 var(--B);color:#fff}#ui .zpv .zp-d button{all:unset;box-sizing:border-box;height:42px;border-radius:10px;background:rgba(255,255,255,.14);color:#fff;text-align:center;font:700 17px/42px var(--B);cursor:pointer;-webkit-tap-highlight-color:transparent}#ui .zpv .zp-d button.sel{box-shadow:inset 0 0 0 2px #fff}#ui .zpv .zp-d button.on{background:var(--terra)}@media(max-height:700px){#ui .zpv .zp-d button{height:34px;line-height:34px}}#ui .zpv button:active{")

# ================= V129: suoni di prova ElevenLabs: coro e tamburi sempre accesi, petardi, palo pieno, delusioni per categoria =================
r("alt=0,appT=-9,","alt=0,appT=-9,petT=0,scop=0,")
r("s.loopStart=.12;s.loopEnd=16.12;","const D=Math.round(x.duration-.3);s.loopStart=.12;s.loopEnd=D+.12;")
r("s.start(n,.12+Math.random()*15);return {s,g};","s.start(n,.12+Math.random()*(D-1));return {s,g};")
i=b.index("  const quale=()=>{let v=0;");j=b.index("  const plaudi=",i)
b=b[:i]+"""  const delus=(k,t)=>{scop^=1;play(lv,scop?'no1':'no2',k*vg(),{t});};
  const caldo=()=>B[lv].caldo2&&Math.random()<.5?B[lv].caldo2.b:B[lv].caldo.b;
  // petardi: qualcuno in Eccellenza, poi sempre di piu' salendo; mai mentre il piede tocca la palla
  const botto=(v,t)=>play('','bum'+uno(1,2,3),v*(.7+.3*Math.random()),{t:t||0,r:.88+Math.random()*.2,lp:2600+Math.random()*5000}),
    ogni=()=>[0,0,0,0,48,30,22,15,11][ZLV(CATEGORIA)]*(.6+Math.random()*.9),
    festa=()=>{const z=ZLV(CATEGORIA);if(z<4)return;for(let i=0,N=z<5?1:z<7?2:z<8?3:4;i<N;i++)botto(.5+.05*z,.7+i*.75+Math.random()*.6);if(z>5)play('','fumo',.35,{t:1.2});};
"""+b[j:]
r("play(lv,alt?'gol1':'gol2',vg()*(aw?.9:1.06),{t:0});","play(lv,alt?'gol1':'gol2',vg()*(aw?.9:1.06),{t:0});if(!TRIAL)festa();")
r("{play('','palo',1);delusi(1.1);shot=false;}","{play('',uno('palo','palo2'),1.25);const n=ora();if(n-ohT>1.6){ohT=n;giu=n+4;bV=0;bT=0;delus(1.05*mio(),.16);}shot=false;}")
r("b:giro(n,B[lv].caldo.b),va:0,vb:0};}","b:giro(n,caldo()),va:0,vb:0};petT=n+3+ogni()*.4;}")
r("    const opp=M&&M.half==='opp',base=","    if(n>petT&&petT){if(ZLV(CATEGORIA)<4)petT=n+9;else if(st!=='hit'){petT=n+ogni();const z=ZLV(CATEGORIA);botto(.3+.055*z);if(z>6&&Math.random()<.45)botto(.3+.05*z,.35+Math.random()*.5);}}\n    const opp=M&&M.half==='opp',base=")
r("vb=g*te*(n<giu?.5:1.35);","vb=g*(n<giu?.22:.5+.8*te);")
# pannello: quattro ascolti
r("D.g.gain.setValueAtTime(.12*v,n);","D.g.gain.setValueAtTime(.5*v,n);")
r("via('','k3',2.0);let d;if(q==='gol'){","via('','k3',2.0);let d;if(q==='palo'){via('',uno('palo','palo2'),2.5,1.2);d=via(k,uno('no1','no2'),2.68);A.g.gain.setTargetAtTime(.62*v,n+2.7,.2);D.g.gain.setTargetAtTime(.2*v,n+2.6,.15);}else if(q==='gol'){const z=ZLV(c);for(let i=0;i<(z<4?0:z<5?1:z<7?2:3);i++)via('','bum'+(1+i%3),3.4+i*.8,.55+.05*z);")
r("D.g.gain.setTargetAtTime(.2,n+7,1.5);","D.g.gain.setTargetAtTime(.5,n+7,1.5);")
r("D.g.gain.setTargetAtTime(.25,n+3.4,.6);","D.g.gain.setTargetAtTime(.55,n+3.4,.6);")
r("d=via('','d'+q,2.58,[.62,.76,.9,1][k]);","d=via(k,uno('no1','no2'),2.58);")
r("D.g.gain.setTargetAtTime(.05,n+2.6,.15);}","D.g.gain.setTargetAtTime(.2*v,n+2.6,.15);}")
i=b.index("<button data-q=\"gol\">Senti il gol</button>");j=b.index("</div></div><button class=\"zi-b\" id=\"zpGo\">",i)
b=b[:i]+"<button data-q=\"gol\">Gol</button><button data-q=\"app\">Applausi</button><button data-q=\"no\">Delusione</button><button data-q=\"palo\">Palo</button></div><p class=\"zp-l\">Suoni di prova: elevenlabs.io</p></div>"+b[j+12:]
i=b.index("const scelta=()=>{");j=b.index("pill();m();scelta();",i);b=b[:i]+b[j:].replace("pill();m();scelta();","pill();m();",1)
r("if(+q.dataset.q)try{localStorage.setItem('z_del',q.dataset.q);}catch(e){}scelta();","")
r("#ui .zpv .zp-s{display:grid;grid-template-columns:1fr 1.35fr;gap:6px}","#ui .zpv .zp-s{display:grid;grid-template-columns:1fr 1fr;gap:6px}#ui .zpv .zp-l{margin:8px 0 0;font:500 14px/1.2 var(--B);color:rgba(255,255,255,.78);text-align:center}")
r("#ui .zpv .zp-l{margin","#ui .zimp.zpv p.zp-l{text-shadow:none;margin");r("color:rgba(255,255,255,.78);text-align:center}","color:#dfeadf!important;text-align:center}")
# i picchi piu' forti si arrotondano invece di gracchiare; sotto l'80% non cambia niente
r("out.connect(A.destination);","{const q=A.createGain(),w=A.createWaveShaper(),c=new Float32Array(4097);for(let i=0;i<4097;i++){const x=(i-2048)/2048*2,a=Math.abs(x);c[i]=a<.8?x:Math.sign(x)*(.8+.18*Math.tanh((a-.8)/.18*.75));}w.curve=c;q.gain.value=.5;out.connect(q);q.connect(w);w.connect(A.destination);}")

# ================= V130: portieri al loro posto, rapporto coi compagni regolabile nelle prove =================
r("{'Terza Categoria':0.05,'Seconda Categoria':0.045,'Prima Categoria':0.04,'Promozione':0.035,'Eccellenza':0.03,'Serie D':0.025,'Serie C':0.02,'Serie B':0.015,'Serie A':0.01}","{'Terza Categoria':.01,'Seconda Categoria':.009,'Prima Categoria':.008,'Promozione':.007,'Eccellenza':.006,'Serie D':.005,'Serie C':.004,'Serie B':.003,'Serie A':.002}")
r("(PMIS[CATEGORIA]||0.025)","(PMIS[CATEGORIA]||.005)")
r("kx=clamp(GX+mir*TPL[3],GX-3,GX+3);","kx=clamp(GX+mir*TPL[3],kx-.5,kx+.5);")
# su un passaggio il portiere accompagna la palla lungo la linea, invece di andare dove il passaggio finirebbe sul fondo
r("    if(k.react<=0&&b.vy<-0.5&&b.y>k.y){\n      const t=(b.y-k.y)/(-b.vy),px=b.x+b.vx*t,pz=b.z+b.vz*t-4.9*t*t;",
"""    const pv=b.vy<-0.5&&b.y>k.y,pxf=pv?b.x+b.vx*(b.y-k.y)/(-b.vy):1e3;
    if(k.react<=0&&!M.rebound&&!M.auto&&Math.abs(pxf-GX)>POST+1.2){const tx=clamp(GX+(b.x-GX)*.1,GX-2,GX+2),dx=tx-k.x;k.x+=Math.sign(dx)*Math.min(Math.abs(dx),2.6*KQ[CATEGORIA]*zDif(.9,1.07)*dt);k.moving=Math.abs(dx)>.05;if(k.moving)k.phase+=dt*16;}
    else if(k.react<=0&&pv){
      const t=(b.y-k.y)/(-b.vy),px=b.x+b.vx*t,pz=b.z+b.vz*t-4.9*t*t;""")
# rapporto coi compagni: lo stesso conto della carriera, ma nelle prove lo decide lui
r("var ZPV=0,","var ZPVR=35;const zRel=()=>ZPV?ZPVR:CAR&&CAR.cur?CAR.rel.team:null;var ZPV=0,")
r("if(CAR&&CAR.cur)mean=1.9+4.4*CAR.rel.team/100;","const zr=zRel();if(zr!=null)mean=1.9+4.4*zr/100;")
r("n=clamp(n,(CAR&&CAR.cur)?1:(team<75?1:3),12);","n=clamp(n,zr!=null?1:(team<75?1:3),12);")
r("(CAR&&CAR.cur?.16*(1-CAR.rel.team/100):0)","(zRel()!=null?.16*(1-zRel()/100):0)")
r("""aria-label="Potenza"></span><b></b></label>""","""aria-label="Potenza"></span><b></b></label><label class="zi-r"><span>Rapporto</span><span class="zi-s"><u></u><i></i><img src="'+ZIC.pallone+'" alt=""><input type="range" id="zp_r" min="0" max="100" step="1" value="'+ZPVR+'" aria-label="Rapporto con i compagni"></span><b></b></label>""")
r(",I=S.querySelector('input'),R=S.querySelector('.zi-s'),m=()=>{const v=ZPVP=+I.value;R.style.setProperty('--v',v/100);R.style.setProperty('--g',(v*7.2)+'deg');R.parentNode.querySelector('b').textContent=v;};",",m=()=>S.querySelectorAll('.zi-s').forEach((R,i)=>{const v=+R.querySelector('input').value;if(i)ZPVR=v;else ZPVP=v;R.style.setProperty('--v',v/100);R.style.setProperty('--g',(v*7.2)+'deg');R.parentNode.querySelector('b').textContent=v;});")
r("pill();m();I.oninput=m;","pill();m();S.oninput=m;")
r("<h2>Prova le categorie</h2>","<h2>Prova le categorie<small>Suoni: elevenlabs.io</small></h2>")
r("<p class=\"zp-l\">Suoni di prova: elevenlabs.io</p>","")
r("#ui .zpv .zp-s{display:grid","#ui .zpv .zi-r{grid-template-columns:76px minmax(0,1fr) 32px}#ui .zpv h2{display:flex;justify-content:space-between;align-items:baseline}#ui .zpv h2 small{font:500 13px/1 var(--B);text-transform:none;letter-spacing:0;color:#dfeadf}@media(max-height:700px){#ui .zpv .zi-r{height:36px}}#ui .zpv .zp-s{display:grid")
# il portiere che si e' appena spostato per il passaggio parte un attimo dopo: il compagno libero resta pericoloso
r("else {k.react=(k.slow+rand(-0.08,0.1))/(KQ[CATEGORIA]*zDif(.88,1.1));k.dive=0;}\n  res=null;st='fly';\n}\n\n// ---------- update","else {k.react=(k.slow+rand(-0.08,0.1))/(KQ[CATEGORIA]*zDif(.88,1.1))+(M.nShots>1?0:.09+.17*lib);k.dive=0;}\n  res=null;st='fly';\n}\n\n// ---------- update")
r("#ui .zpv h2{display:flex","#ui .zpv .zi-r>span:first-child{text-align:left}#ui .zpv h2{display:flex")

# ================= V131: tarato sui video NSS: portiere piu' sveglio da vicino, avversari che segnano, meno occasioni nette =================
r("M.keeper.react=(M.keeper.slow*0.96+rand(-0.08,0.1))/(KQ[CATEGORIA]*zDif(.88,1.1));","{const dk=Math.hypot(b.x-GX,b.y),zk=clamp((1.15-KQ[CATEGORIA])/.28,0,1),vic=clamp((24-dk)/12,0,1)*(M.type==='E'?.45:1);M.keeper.react=(M.keeper.slow*.96+rand(-.08,.1))/(KQ[CATEGORIA]*zDif(.88,1.1))-(M.kMis?0:(.13+.07*zk)*vic);M.keeper.sv=M.kMis?1:1+(.16+.09*zk)*vic;}")
r("k.x+=k.dive*8.5*KQ[CATEGORIA]*zDif(.9,1.07)*f*dt;","k.x+=k.dive*8.5*(M.auto?1:k.sv||1)*KQ[CATEGORIA]*zDif(.9,1.07)*f*dt;")
r("const KQ={'Terza Categoria':0.8,'Seconda Categoria':0.84,'Prima Categoria':0.88,'Promozione':0.92,'Eccellenza':0.96,'Serie D':1.0,","const KQ={'Terza Categoria':.87,'Seconda Categoria':.89,'Prima Categoria':.92,'Promozione':.95,'Eccellenza':.98,'Serie D':1.01,")
# occasioni nette (vicine e con la strada libera): in Terza a inizio carriera ne arrivano molte meno, col rapporto alto quasi tutte
r("if(code)TPL=pickScene(code,type==='C'?24:null);","""if(code){const zq=zRel(),net=q=>q&&q[0][0]==='F'&&Math.hypot(q[1],q[2])<(q[0]==='Fh'?12:19);TPL=pickScene(code,type==='C'?24:null);
      if(zq!=null)for(let k=0;k<4&&net(TPL)&&Math.random()>.35+.55*zq/100;k++)TPL=pickScene(code,type==='C'?24:null);}""")
# gli avversari segnano come nei video
r("if(Math.random()<0.108+0.016*mb+0.012*kb){","if(Math.random()<ZATT+0.016*mb+0.012*kb){")
r("[0.22,0.175,0.13][MATCH.focus]+0.035*mb","[ZGOL+.045,ZGOL,ZGOL-.045][MATCH.focus]+0.035*mb")
r("function planChances(){","var ZATT=.115,ZGOL=.225;\nfunction planChances(){")

# ================= V132: il portiere arriva anche sui palloni alti (salta al momento giusto), occasioni a partita piu' contenute =================
r("k.lift=(k.liftMax||0)*Math.sin(Math.PI*k.diveT/T);}","}if(k.diveT<(k.alto?.5:T))k.lift=(k.liftMax||0)*Math.sin(Math.PI*k.diveT/(k.alto?.5:T));")
r("if(t<0.45&&Math.abs(px-GX)<POST+0.8&&Math.abs(px-k.x)>0.55){k.dive=Math.sign(px-k.x)||1;k.diveT=0;k.liftMax=clamp((pz-0.6)*0.6,0,0.9);}","const alto=pz>1.15&&pz<BAR+.3;if(t<(alto?.3:.45)&&Math.abs(px-GX)<POST+0.8&&Math.abs(px-k.x)>0.55){k.dive=Math.sign(px-k.x)||1;k.diveT=0;k.alto=alto;k.liftMax=alto?clamp(pz-1.3,.35,.95):clamp((pz-0.6)*0.6,0,0.9);}")
r("k.x=clamp(k.x,GX-POST-1,GX+POST+1);\n    if(k.diveT>0.45&&!k.hold)k.down=1.1;","k.x=clamp(k.x,GX-POST-1,GX+POST+1);\n    if(k.diveT>(k.alto?.55:.45)&&!k.hold)k.down=1.1;")
r("let n=Math.round(mean+1.25*g());n=clamp(n,zr!=null?1:(team<75?1:3),12);","let n=Math.round(mean+(zr!=null?.75:1.25)*g());n=clamp(n,zr!=null?1:(team<75?1:3),zr!=null?Math.round(mean)+1:12);")
r("if(zr!=null)mean=1.9+4.4*zr/100;","if(zr!=null)mean=1.7+4.6*zr/100;")
# un'azione costruita bene da dietro anticipa un'occasione gia' prevista, invece di regalarne sempre una in piu'
r("if(MATCH.chainMin===0){const r=Math.random(),","if(MATCH.chainMin===0){const zc=zRel();if(zc!=null&&MATCH.plan&&MATCH.plan.length&&Math.random()>.7*zc/100)MATCH.plan.shift();const r=Math.random(),")
# tetto vero alle occasioni di una partita, contando tutto (azioni che continuano, punizioni, angoli)
r("function planChances(){","const zTetto=()=>{const q=zRel();return q==null?99:3+Math.round(clamp(q-20,0,80)/16);},zPiena=()=>MATCH&&!MATCH.so&&(MATCH.zn||0)>=zTetto();\nfunction planChances(){")
r("function newMoment(type,forceBig){\n","function newMoment(type,forceBig){\n  if(MATCH)MATCH.zn=(MATCH.zn||0)+1;\n")
r("if(zr!=null)mean=1.7+4.6*zr/100;","if(zr!=null)mean=1.6+4.7*zr/100;")
r("if(MATCH.chainMin>0){MATCH.chainMin--;","if(MATCH.chainMin>0&&zPiena())MATCH.chainMin=0;\n  if(MATCH.chainMin>0){MATCH.chainMin--;")
r("  if(due){const type=pickType();const big=false;","  if(due&&zPiena())due=false;\n  if(due){const type=pickType();const big=false;")
r("&&!MATCH.pending&&(M.parried||r.sub==='Parato'","&&!MATCH.pending&&!zPiena()&&(M.parried||r.sub==='Parato'")
r("else if(fy!=null&&fy<38){addLine('Punizione per '","else if(fy!=null&&fy<38&&!zPiena()){addLine('Punizione per '")
# gol degli avversari: 1,8 a partita come nei video, anche a chi non sbaglia niente
r("var ZATT=.115,ZGOL=.225;","var ZATT=.128,ZGOL=.25;")
r("Math.random()<ZATT+0.016*mb+0.012*kb","Math.random()<ZATT+.008*mb+.006*kb")
r("ZGOL-.045][MATCH.focus]+0.035*mb+0.03*kb","ZGOL-.045][MATCH.focus]+.012*mb+.012*kb")
# rigori, punizioni e angoli: li batte lui solo con il rapporto coi compagni da 80 in su; sotto, un compagno
r("const zTetto=()=>","""const zMio=()=>{const q=zRel();return q==null||q>=80;};
function zBatte(t){const n=HOME.name;if(t==='P'){addLine('Rigore per '+n+': lo batte un compagno','h',MATCH.min);MATCH.queued.push(Math.random()<.76?{text:'Rigore a segno: GOL!',team:'h',goal:true}:{text:pick(['Il portiere para il rigore','Rigore calciato fuori']),team:'h'});}
  else if(t==='D'){addLine('Punizione per '+n+': la batte un compagno','h',MATCH.min);MATCH.queued.push(Math.random()<.09?{text:'Punizione perfetta: GOL!',team:'h',goal:true}:{text:pick(['La punizione finisce sulla barriera','Punizione alta sopra la traversa','Il portiere blocca la punizione']),team:'h'});}
  else{addLine('Calcio d\\'angolo per '+n+': lo batte un compagno','h',MATCH.min);MATCH.queued.push(Math.random()<.06?{text:'Colpo di testa sull\\'angolo: GOL!',team:'h',goal:true}:{text:pick(['La difesa spazza sull\\'angolo','Il portiere esce e blocca l\\'angolo']),team:'h'});}}
const zTetto=()=>""")
r("  if(due){const type=pickType();const big=false;","  if(due){const type=pickType();const big=false;if(DEAD[type]&&!zMio()){MATCH.plan.unshift(m+2);zBatte(type);return;}")
r("addLine('Fallo in area: rigore per '+HOME.name+'!','h');MATCH.pending=","addLine('Fallo in area!','h');if(!zMio()){zBatte('P');return;}addLine('Rigore per '+HOME.name+'!','h');MATCH.pending=")
r("else if(fy!=null&&fy<38&&!zPiena()){addLine('Punizione per '","else if(fy!=null&&fy<38&&!zMio())zBatte('D');\\n    else if(fy!=null&&fy<38&&!zPiena()){addLine('Punizione per '".replace('\\n',chr(10)))
r("&&Math.random()<.3){addLine('Calcio d\\'angolo: lo batte '+PLAYER,'h');","&&Math.random()<.3){if(!zMio()){zBatte('K');cpLive();return;}addLine('Calcio d\\'angolo: lo batte '+PLAYER,'h');")

# ================= V133: cinque sfondi nuovi (vettoriale caldo, stadi veri) da provare nelle categorie =================
r("var ZPVR=35;","""var ZPVR=35,ZSF=0;
const ZSFI={},ZSFN=['','Campo di paese','Tribunetta','Stadio in citt\\u00e0','Stadio di provincia','Grande stadio'],ZSFT=[null,['#7a9e5e','#719656'],['#7f9f5a','#769753'],['#7e9f5c','#759755'],['#7d9c59','#749452'],['#7a9a56','#71924f']];
const zsfOn=()=>ZPV&&ZSF>0,zsfImg=n=>ZSFI[n]||(ZSFI[n]=(()=>{const i=new Image();i.onload=()=>{i.ok=1;if(zsfOn()&&ZSF===n&&st!=='strike'&&st!=='hit'){try{buildStrikeBG();}catch(e){}}};i.src='sfondo'+n+'.jpg';return i;})());
""")
# lo sfondo: immagine fino al bordo del campo, poi il prato
r("  const art=zArtNow();ensureBG(art);\n","""  if(zsfOn()){const I=zsfImg(ZSF),bd=Math.min(dpr,2),c=document.createElement('canvas');c.width=Math.round(W*bd);c.height=Math.round(H*bd);const g=c.getContext('2d');g.scale(bd,bd);g.fillStyle='#a4cbe8';g.fillRect(0,0,W,H);const GY=H*.763;
    if(I.ok){const iw=I.naturalWidth,ih=I.naturalHeight,sc=Math.max(W/iw,GY/ih);g.imageSmoothingQuality='high';g.drawImage(I,(W-iw*sc)/2,GY-ih*sc,iw*sc,ih*sc);}
    STRIKE_GY=GY;PG=null;g.fillStyle=ZSFT[ZSF][0];g.fillRect(0,GY,W,H-GY);strikeBG=c;return;}
  const art=zArtNow();ensureBG(art);
""")
# il prato: stesse righe del campo vero nello stesso punto, ma a tinte piatte
r("D_=C.data,tw=C.cw,th=C.ch,kp=tw/C.wm,p=q.img.data,t0=performance.now();","D_=C.data,tw=C.cw,th=C.ch,kp=tw/C.wm,p=q.img.data,t0=performance.now(),VT=zsfOn()?ZSFT[ZSF].map(hexToRgb):null;")
r("      if(near>0){const gr=","""      if(VT){const t=VT[Math.floor(wy_/5.25)&1],w=Math.max(0,Math.min(1,(Math.min(r,b)-88)/70)),dk=.93+.07*Math.min(1,d*3);r=t[0]*dk*(1-w)+245*w;gg=t[1]*dk*(1-w)+241*w;b=t[2]*dk*(1-w)+226*w;}
      else if(near>0){const gr=""")
r("g.fillStyle='rgba(0,0,0,0.12)';g.fillRect(0,GY,W,Math.max(2,H*0.005));   // ombra del cartellone\n","""g.fillStyle='rgba(0,0,0,0.12)';g.fillRect(0,GY,W,Math.max(2,H*0.005));   // ombra del cartellone
  if(zsfOn())zCiuffi(g,GY,bx,by);
""")
r("function projectPitch(g,GY,bx,by){","""function zCiuffi(g,GY,bx,by){let s=Math.abs(Math.round(bx*97+by*31))+7;const R=()=>{s=(s*16807)%2147483647;return s/2147483647;};
  for(let i=0;i<15;i++){const u=Math.pow(R(),.7),y=GY+(H-GY)*(.07+.9*u),x=W*R(),k=W*(.007+.02*u);
    if(i<9){g.strokeStyle='#5f8756';g.lineWidth=Math.max(1,k*.2);g.lineCap='round';g.beginPath();g.moveTo(x-k*.5,y);g.quadraticCurveTo(x-k*.6,y-k*.5,x-k*.9,y-k*.8);g.moveTo(x,y);g.lineTo(x,y-k*1.15);g.moveTo(x+k*.5,y);g.quadraticCurveTo(x+k*.6,y-k*.5,x+k*.85,y-k*.85);g.stroke();}
    else{const q=k*.27;g.fillStyle='#f6f1e2';for(let a=0;a<5;a++){g.beginPath();g.arc(x+Math.cos(a*1.257)*q,y+Math.sin(a*1.257)*q*.75,q*.72,0,7);g.fill();}g.fillStyle='#e6b04a';g.beginPath();g.arc(x,y,q*.5,0,7);g.fill();}}}
function projectPitch(g,GY,bx,by){""")
# scelta nella schermata di prova
r("""<button data-q="palo">Palo</button></div>""","""<button data-q="palo">Palo</button></div><div class="zp-f" role="radiogroup" aria-label="Sfondo"><span>Sfondo</span>'+[0,1,2,3,4,5].map(n=>'<button role="radio" data-f="'+n+'" aria-label="'+(n?ZSFN[n]:'Sfondo di adesso')+'">'+(n||'Ora')+'</button>').join('')+'</div>""")
r("pill();m();S.oninput=m;","pill();m();const sfo=()=>S.querySelectorAll('[data-f]').forEach(q=>q.setAttribute('aria-checked',+q.dataset.f===ZSF));sfo();if(ZSF)zsfImg(ZSF);S.oninput=m;")
r("if(!q)return;if(q.dataset.c){ZPVC=q.dataset.c;","if(!q)return;if(q.dataset.f){ZSF=+q.dataset.f;if(ZSF)zsfImg(ZSF);SND.tasto(0);sfo();}\n    else if(q.dataset.c){ZPVC=q.dataset.c;")
r("#ui .zpv button:active{","#ui .zpv .zp-f{display:grid;grid-template-columns:auto repeat(6,minmax(0,1fr));gap:5px;align-items:center;margin-top:7px;font:600 17px/1 var(--B);color:#fff}#ui .zpv .zp-f span{padding-right:5px}#ui .zpv .zp-f button{all:unset;box-sizing:border-box;height:40px;border-radius:10px;background:rgba(0,0,0,.26);color:#cfe0d3;text-align:center;font:700 16px/40px var(--B);cursor:pointer;-webkit-tap-highlight-color:transparent}#ui .zpv .zp-f button[aria-checked=true]{background:var(--terra);color:#fff}@media(max-height:700px){#ui .zpv .zp-f{margin-top:5px}#ui .zpv .zp-f button{height:32px;line-height:32px}#ui .zpv .zi-r{height:31px}}#ui .zpv button:active{")
# inquadratura piu' larga: si vede tutto lo stadio, il cielo si allunga in alto
r("sc=Math.max(W/iw,GY/ih);g.imageSmoothingQuality='high';","sc=Math.max(W*1.05/iw,GY*.74/ih),tp=GY-ih*sc;g.imageSmoothingQuality='high';if(tp>0)g.drawImage(I,0,0,iw,3,(W-iw*sc)/2,0,iw*sc,tp+2);")
r("@media(max-height:700px){#ui .zpv .zp-f{margin-top:5px}","@media(max-height:700px){#ui .zpv .zp-s{grid-template-columns:.7fr 1.15fr 1.25fr .8fr;gap:5px}#ui .zpv .zp-s button{font-size:14px}#ui .zpv .zp-f{margin-top:5px}")
# ===== V134: pagina del giocatore: via le presenze, Snack in alto che respira quando sei stanco, Scarpe con il suo posto in basso =====
r("""+'</span><span>'+C.apps+(C.apps===1?' presenza':' presenze')+' · '+C.gol+' gol</span></div>'""","""+'</span><button class="hxsn'+(e<50?' giu':'')+'" id="hNrg" style="--k:'+zECol(e)+'" aria-label="Snack">'+ZL.snack+(nrgN(C)?'<b>'+nrgN(C)+'</b>':'')+'</button></div>'""")
r("""act('hNeg','shop','Negozio')+act('hNrg','snack','Snack',nrgN(C)||'')+'</div>'""","""act('hNeg','shop','Negozio')+act('hSca','boot','Scarpe').replace('</button>',cpBoot(C)?'<em aria-label="'+plur(C.bt.m,'partita rimasta','partite rimaste')+'">'+C.bt.m+'</em></button>':'</button>')+'</div>'""")
r("""zOn('hNrg',carNrg);zOn('hNeg',""","""zOn('hNrg',()=>carNrg(carHome));zOn('hSca',()=>cpScarpe(carHome));zOn('hNeg',""")
r("""  sk:zSvg('<path d="M5 20V13""","""  boot:zSvg('<path d="M4 5.500c1.700.8 3.700.6 5.200-.5l2.800 4.300c1.500 1.700 3.700 2.200 5.900 2.700 1.900.5 3.100 1.500 3.100 3.500H4c-.6-3.300-.6-6.700 0-10z"/><path d="M12.200 8.700l-2.200 1.500M14.200 10.500l-1.700 1.900M6.500 15.500V19M10.500 15.500V19M15 15.500V19M18.700 15.500V19"/>'),
  sk:zSvg('<path d="M5 20V13""")
r("""+r('gSc','sc1','Scarpe',b?b[0]+' · '+plur(C.bt.m,'partita','partite'):'Alzano velocità, potenza e tecnica')""","")
r("""zOn('gSc',()=>cpScarpe(me));""","")
r("#ui .hxch .cap{","""#ui .hxch{align-items:center}#ui .hx .hxsn{position:relative;width:40px;height:40px;margin:-6px 0 -6px 2px;border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,.22);color:#fff}#ui .hx .hxsn::before,#ui .hx .hxsn::after{content:"";position:absolute;border-radius:50%;opacity:0;pointer-events:none}#ui .hx .hxsn::before{inset:0;background:var(--k)}#ui .hx .hxsn::after{inset:-7px;background:radial-gradient(circle,var(--k) 52%,transparent 72%)}#ui .hx .hxsn svg{position:relative;z-index:1;width:23px;height:23px}#ui .hx .hxsn b{position:absolute;z-index:2;right:-3px;top:-3px;min-width:17px;height:17px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:var(--terra);font:700 12px/17px var(--B);text-align:center}#ui .hx .hxsn.giu::before{opacity:.35;animation:zfame 2.6s ease-in-out infinite}#ui .hx .hxsn.giu::after{opacity:.12;animation:zfame2 2.6s ease-in-out infinite}@keyframes zfame{0%,100%{opacity:.08}50%{opacity:.92}}@keyframes zfame2{0%,100%{opacity:0;transform:scale(.8)}50%{opacity:.42;transform:scale(1.08)}}#ui .hxch .cap{""")
r("@keyframes zfame{0%","#ui .hx .hxa{position:relative}#ui .hx .hxa em{position:absolute;left:calc(50% + 6px);top:3px;min-width:18px;height:18px;padding:0 4px;box-sizing:border-box;border-radius:9px;background:#fff;color:#0f3d25;font:700 12px/18px var(--B);font-style:normal;text-align:center}#ui .hx .hxsn.giu svg{animation:zfame3 2.6s ease-in-out infinite}#ui .hxch>span.rt{padding:0 12px}@keyframes zfame3{0%,30%,70%,100%{color:#fff}50%{color:#0f3d25}}@keyframes zfame{0%")
# ===== V135: via i doppioni: Snack non sta piu' in Negozio, Scarpe non sta piu' in Abilita' =====
r("""r('gSn','panino','Snack',nrgN(C)?plur(nrgN(C),'pronto','pronti')+' da mangiare':'Ricaricano l\\'energia')+""","")
r("""zOn('gSn',()=>carNrg(me));""","")
r("""<div class="zg3 zdr3">'+[['sSc','sc1','Scarpe',b?plur(C.bt.m,'partita','partite'):'Niente'],['sVo'""","""<div class="zg3 zdr3" style="grid-template-columns:1fr 1fr">'+[['sVo'""")
r("""zOn('sSc',()=>cpScarpe(carSkills));""","")
# ===== V136: pagina Contratto con procuratore e coach a bordo campo, nel paesaggio della categoria =====
b=b.replace("'Preparatore'","'Coach'").replace("<b>Preparatore</b>","<b>Coach</b>").replace("Preparatore:'sgambetti'","Coach:'sgambetti'").replace('Ingaggia procuratore e preparatore insieme','Ingaggia procuratore e coach insieme').replace('Preparatore esperto','Coach esperto')
# il negozio torna a essere solo un negozio
r("let ZTAB='Gioco',ZSEL=null;","let ZTAB=null,ZSEL=null;")
r("st='hub';const C=zPro(zFix(CAR)),own=k=>C.own[k]!=null,L=ZSHOP[ZTAB]||[],xt_=ZTAB==='Extra'||ZTAB==='Gioco';","st='hub';ZTAB=ZTAB||Object.keys(ZSHOP)[0];const C=zPro(zFix(CAR)),own=k=>C.own[k]!=null,L=ZSHOP[ZTAB]||[],xt_=ZTAB==='Extra';")
r("""'<div class="ztb q5">'+['Gioco'].concat(Object.keys(ZSHOP),'Extra')""","""'<div class="ztb q4">'+Object.keys(ZSHOP).concat('Extra')""")
r("(ZTAB==='Gioco'?cpGioco(C):cpExtra())","cpExtra()")
i=b.index("function cpGioco(C){");j=b.index("\n",b.index("function cpGiocoOn(){"));b=b[:i]+b[j+1:]
r("cpGiocoOn();zOn('zBack'","zOn('zBack'")
# la pagina
i=b.index("function zPgCt(C){");j=b.index("\nconst cpCont=",i)
import base64
PER=json.dumps({n:'data:image/webp;base64,'+base64.b64encode(open('g102/pub/st_%s.webp'%n,'rb').read()).decode() for n in 'nando pistacchi lupi tullio sgambetti ferri'.split()})
b=b[:i]+r"""const ZSQC={'Terza Categoria':1,'Seconda Categoria':1,'Prima Categoria':2,'Promozione':2,'Eccellenza':3,'Serie D':3,'Serie C':4,'Serie B':4,'Serie A':5};let ZSQN=null;const ZPEI={};
const ZPER=__PER__;
const zSqBg=C=>'sfondo'+(ZSQC[C.cat]||1)+'.jpg',zSqI=(t,k)=>ZPER[SIC[t][k]];
function zPgCt(C){const c=ctNow(C),r=(l,v)=>'<div><span>'+l+'</span>'+v+'</div>',q=(l,v)=>'<div><span>'+l+'</span>'+agP(C,v)+'</div>',
    st=(t,id)=>{const s=C[t]&&STF[t][C[t].k]?C[t]:null,m=s?STF[t][s.k][2]:1;return '<button id="'+id+'" class="zqp '+t+(s?'':' vuoto')+'"><span class="zqi"><img decoding="sync" src="'+zSqI(t,s?s.k:0)+'" alt=""></span><span class="zqn"><b>'+STN[t]+'</b><small>'+(s?plur(s.m,'partita','partite'):'Ingaggia')+'</small><i'+(s&&s.m<=5?' class="po"':'')+'><u style="width:'+(s?Math.max(4,Math.min(100,s.m/m*100)):0)+'%"></u></i></span></button>';};
  return '<div class="zpc zcq"><div class="zhx"><h2>Contratto</h2><button class="zcv" id="ctR">Rinnova</button></div><div class="zcn">'+r('Club','<b>'+cpNm(C.club)+'</b>')+r('Campionato','<b>'+C.cat+'</b>')+r('Valore di trasferimento',zCoin('<b>'+zValue(C)+'</b>'))+'</div><div class="zcm">'+q('Stipendio',c[0])+q('Bonus gol',c[1])+q('Bonus assist',c[2])+'</div>'
   +'<div class="zsq"><i class="zqb" style="background-image:url('+zSqBg(C)+')"></i>'+st('ag','ctA')+st('pr','ctP')+'</div></div>';}
// appena ingaggiato, l'ombra a bordo campo prende colore
function zSqFit(){for(const e of UI.querySelectorAll('.hxpg>.zpc:not(.zcq)')){e.style.zoom='';e.style.maxHeight='none';const H=e.parentElement.clientHeight-4,n=e.offsetHeight;e.style.maxHeight='';if(H>50&&n>H){const z=Math.max(.6,H/(n+2));e.style.zoom=z;e.style.maxHeight=H/z+'px';}}const e=UI.querySelector('.zcq');if(e){const pg=e.parentElement,H=pg.clientHeight-4,q=e.querySelector('.zsq'),pl=()=>Math.max(...[...e.querySelectorAll('.zqn')].map(x=>x.offsetHeight));if(H<50)return;e.classList.remove('cq1');e.style.zoom='';
    e.style.maxHeight='';const nat=()=>[...e.children].filter(x=>x!==q).reduce((s,x)=>s+x.offsetHeight+(parseFloat(getComputedStyle(x).marginBottom)||0),16)+pl();
    if(H-nat()<120)e.classList.add('cq1');const z=Math.max(.6,Math.min(1,H/(nat()+80)));if(z<1){e.style.zoom=z;e.style.maxHeight=H/z+'px';}}
  const T=UI.querySelector('.zsq.tre');if(T){const s=UI.querySelector('.scroll'),r=T.closest('.panel')||UI;r.classList.remove('td1');T.style.height='';const D=document.getElementById('zsD'),G=document.getElementById('zsG'),ov=()=>Math.max(s.scrollHeight-s.clientHeight,(()=>{const li=D&&D.querySelector('li:last-child'),z=D&&D.closest('.zbd');return li&&G?li.getBoundingClientRect().bottom-(z?Math.min(z.getBoundingClientRect().bottom+z.scrollTop,G.getBoundingClientRect().top-4):G.getBoundingClientRect().top-4):0;})());if(ov()>1)r.classList.add('td1');const o=ov();if(o>1)T.style.height=Math.max(84,T.offsetHeight-o-2)+'px';}}
if(!window.ZSQR){window.ZSQR=1;addEventListener('resize',()=>setTimeout(zSqFit,60));if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>zSqFit());}
function zSqOn(){zSqFit();requestAnimationFrame(zSqFit);setTimeout(zSqFit,400);const t=ZSQN;ZSQN=null;if(!t||ZCALM)return;const e=UI.querySelector('.zqp.'+t),i=e&&e.querySelector('img');if(!i)return;const k=t==='pr'?'scaleX(-1) ':'';
  za(i,[{filter:'brightness(0)',opacity:.66,transform:k+'scale(.94)'},{filter:'brightness(0)',opacity:.66,transform:k+'scale(.94)',offset:.4},{filter:'brightness(1.25)',opacity:1,transform:k+'scale(1.07)',offset:.68},{filter:'none',opacity:1,transform:k+'scale(1)'}],{duration:1250,easing:'ease-out'});
  za(e.querySelector('.zqn u'),[{transform:'scaleX(0)'},{transform:'scaleX(0)',offset:.5},{transform:'none'}],{duration:1500});}""".replace('__PER__',PER)+b[j:]
r("zOn('ctR',cpRinnovo);zOn('ctA'","zSqOn();zOn('ctR',cpRinnovo);zOn('ctA'")
# la scelta: i tre candidati in fila a bordo campo
i=b.index("function cpStaff(t,back){");j=b.index("\n// ---------- snack: si comprano",i)
b=b[:i]+r"""function cpStaff(t,back){st='hub';const C=zPro(zFix(CAR)),B=back||cpCont,h=C[t]&&STF[t][C[t].k]?C[t]:null;let k=h?h.k:0;
  const dt=()=>{const s=STF[t][k],me=h&&h.k===k;return '<div class="zqd"><h2>'+s[0]+'</h2><p>'+(me?'Ancora '+plur(h.m,'partita','partite'):'Durata: '+s[2]+' partite')+'</p><ul>'+STD[t](k).map(x=>'<li>'+x+'</li>').join('')+'</ul></div>';},
    ct=()=>{const s=STF[t][k],no=C.stars<s[1];return '<b>'+(h&&h.k===k?'Rinnova':'Ingaggia')+'</b><small>'+zCoin(s[1])+'</small>';};
  frame(zHead(STN[t],zCoin(C.stars),'zBack')+'<div class="zsq tre '+t+'"><i class="zqb" style="background-image:url('+zSqBg(C)+')"></i>'+STF[t].map((s,i)=>'<button class="zqp" data-st="'+i+'" aria-label="'+s[0]+'"><img decoding="sync" src="'+zSqI(t,i)+'" alt=""></button>').join('')+'</div><div id="zsD">'+dt()+'</div><button class="zp" id="zsG"></button>');
  const E=[...UI.querySelectorAll('[data-st]')],G=document.getElementById('zsG'),D=document.getElementById('zsD'),up=()=>{E.forEach((e,i)=>{e.classList.toggle('on',i===k);e.setAttribute('aria-pressed',i===k);});G.innerHTML=ct();G.disabled=C.stars<STF[t][k][1];};up();
  E.forEach((e,i)=>{za(e,[{opacity:0,translate:'0 26px'},{opacity:1,translate:'0 0'}],{delay:200+i*90,duration:480});e.onclick=()=>{if(i===k)return;k=i;D.innerHTML=dt();zSqFit();za(D.firstChild,[{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:260});up();};});
  zSqFit();requestAnimationFrame(zSqFit);setTimeout(zSqFit,420);zOn('zBack',B);G.onclick=()=>{const s=STF[t][k];if(C.stars<s[1])return;C.stars-=s[1];C[t]={k,m:s[2]};cpObj(C);carSave();ZSQN=t;B();};}"""+b[j:]
r("#ui .hxch .cap{","""#ui .hxhd h1{padding:.1em 0 .06em;margin-top:-.1em;margin-bottom:-.06em}#ui .hx .zcq{padding-bottom:0;overflow:hidden;display:flex;flex-direction:column;max-height:100%}#ui .zcq>*{flex:none}#ui .hx .zcq .zsq{flex:0 1 236px;min-height:0;height:auto}#ui .zcq .zcm{display:grid;grid-template-columns:repeat(3,1fr);margin:0 -14px;padding:8px 4px 9px;background:rgba(255,255,255,.085);text-align:center;color:#fff}#ui .zcq .zcn>:nth-child(odd){background:none!important}#ui .zcq .zcn>:nth-child(even){background:rgba(255,255,255,.085)!important}#ui .zcq .zcm>div{display:flex;flex-direction:column;align-items:center;gap:6px}#ui .zcq .zcm>div+div{border-left:1px solid rgba(255,255,255,.16)}#ui .zcq .zcm span{font:600 15px/1 var(--B)}#ui .zcq .zcm .zcoin b{font:400 21px/1 var(--T)}#ui .zcq .zcm u{text-decoration:none;color:var(--green);font-size:17px}
#ui .zsq{position:relative;overflow:hidden;height:clamp(150px,27vh,236px);background:#9cc8e4}#ui .zcq .zsq{margin:0 -14px;border-top:2px solid var(--gess);display:grid;grid-template-columns:1fr 1fr}#ui .zqb{position:absolute;inset:0 0 40px;background-size:cover;background-position:50% 100%;pointer-events:none}#ui .zsq .zqp{all:unset;box-sizing:border-box;position:relative;cursor:pointer;min-width:0;height:100%;-webkit-tap-highlight-color:transparent}#ui .zcq .zqp{display:flex;flex-direction:column}#ui .zqi{position:relative;flex:1;min-height:0}#ui .zsq .zqp img{position:absolute;bottom:0;left:50%;height:calc(100% - 12px);width:auto;max-width:none;translate:-50% 0;transform-origin:50% 100%;transition:transform .22s cubic-bezier(.16,1,.3,1),filter .3s,opacity .3s}#ui .zcq .zqp.ag img{left:44%}#ui .zcq .zqp.pr img{left:56%;transform:scaleX(-1)}#ui .zcq .zqp.ag:active img{transform:scale(1.05)}#ui .zcq .zqp.pr:active img{transform:scaleX(-1) scale(1.05)}#ui .zcq .zqp.vuoto img{filter:brightness(0);opacity:.66}
#ui .zqn{position:relative;flex:none;box-sizing:border-box;padding:9px 12px 10px;background:#0f3d25;border-top:2px solid var(--gess);display:grid;grid-template-columns:auto 1fr;align-items:baseline;align-content:start;gap:7px 10px;color:#fff}#ui .zqp.pr .zqn{border-left:2px solid var(--gess)}#ui .zqn b{grid-column:1/-1;font:400 17px/1 var(--T);letter-spacing:.03em;text-transform:uppercase}#ui .zqn small{font:600 14px/1 var(--B);white-space:nowrap;opacity:.88}#ui .zqn i{align-self:center;height:4px;border-radius:2px;background:rgba(255,255,255,.18);overflow:hidden}#ui .zqn u{display:block;height:100%;border-radius:2px;background:var(--green);transform-origin:0 50%}#ui .zqn .po u{background:var(--red)}#ui .zqp.vuoto .zqn i{visibility:hidden}#ui .zqp.vuoto .zqn small{color:var(--gold);opacity:1}
#ui .zsq.tre{display:grid;grid-template:minmax(0,1fr)/repeat(3,1fr);height:clamp(150px,27vh,230px);margin:0 -16px;border-bottom:2px solid var(--gess)}#ui .zsq.tre .zqb{inset:0}#ui .zsq.tre .zqp img{bottom:0;height:calc(100% - 26px);filter:brightness(.5) saturate(.55);transform:scale(.8)}#ui .zsq.tre .zqp:first-of-type img{left:56%}#ui .zsq.tre .zqp:last-of-type img{left:43%}#ui .zsq.tre .zqp.on{z-index:2}#ui .zsq.tre .zqp.on img{filter:none;transform:scale(.96)}#ui .zqd{padding:13px 16px 2px;color:#fff}#ui .zqd h2{margin:0;font:400 27px/1 var(--T);letter-spacing:.03em;text-transform:uppercase}#ui .zqd p{margin:6px 0 0!important;font:600 16px/1.2 var(--B)!important;color:var(--gold)!important}#ui .zqd ul{list-style:none;margin:10px 0 0;padding:0}#ui .zqd li{position:relative;padding:6px 0 6px 24px;font:600 16px/1.25 var(--B);color:#fff}#ui .zqd li::before{content:"";position:absolute;left:3px;top:10px;width:11px;height:5px;border:solid var(--green);border-width:0 0 2.500px 2.500px;transform:rotate(-45deg)}
#ui .cq1 .zhx{margin-bottom:0}#ui .hx .cq1{padding-top:6px}#ui .hx .cq1 .zcv{min-height:34px}#ui .cq1 .zcn>div{padding-top:2px;padding-bottom:2px}#ui .cq1 .zcm{padding:5px 4px}#ui .cq1 .zcm>div{gap:3px}#ui .cq1 .zqn{padding:6px 12px 7px;row-gap:5px}
#ui .td1 .zqd{padding-top:8px}#ui .td1 .zqd h2{font-size:23px}#ui .td1 .zqd p{margin-top:3px!important}#ui .td1 .zqd ul{margin-top:3px}#ui .td1 .zqd li{padding:3px 0 3px 24px;font-size:15px}#ui .td1 .zqd li::before{top:7px}
#ui .hxch .cap{""")
r("  zSwInit(C);zPgOn(C);","  for(const s of ['ag','pr'])for(let k=0;k<3;k++){const i=ZPEI[s+k]||(ZPEI[s+k]=new Image());if(!i.src){i.src=zSqI(s,k);if(i.decode)i.decode().catch(()=>{});}}{const i=new Image();i.src=zSqBg(C);}\n  zSwInit(C);zPgOn(C);")
# ===== V138: partita: intervallo, maglie, comandi, tempo, nomi lunghi; via la X =====
r("panchina:['Sostituto','#ffc94a']","panchina:['In panchina','#ffc94a']")
# la X non si vede piu': riportando il dito li' il tiro si annulla come prima (la freccia sparisce)
i=b.index("  if(aim&&aim.active&&aim.far){const n=aim.ann,k=aim.kA=");j=b.index("  if(!aim||!aim.active||aim.dPow<0.03||aim.dAng==null){",i)
b=b[:i]+"  if(!aim||!aim.active||aim.ann||aim.dPow<0.03||aim.dAng==null){"+b[j+len("  if(!aim||!aim.active||aim.dPow<0.03||aim.dAng==null){"):]
# ognuno cambia solo la sua maglia
r("if(!dir&&cdist(K.shirt,O.shirt)<160)cpMaglia(O,K,1);","")
r("zCSide(),key=[W,H,dpr,","zCSide(),HT=!!(MATCH&&MATCH.halftime),key=[HT,(()=>{try{return document.fonts.check('400 20px Anton')}catch(e){return 1}})(),W,H,dpr,")
r("let s=21;g.textAlign='center';g.textBaseline='middle';do{g.font='400 '+s+'px '+AFONT;}while(g.measureText(t.name).width>W*.37&&--s>11);g.fillStyle='#fff';g.fillText(t.name,x,ty+cr*1.14+17);","g.fillStyle='#fff';zNomeSq(g,t.name,x,ty+cr*1.14+17,Math.min(W*.4,2*Math.min(x,W-x)-20),21);")
r("(w.length>1&&g.measureText(CATEGORIA)","if(!HT)(w.length>1&&g.measureText(CATEGORIA)")
r("let COMM_TOP=null,","""// nome della squadra: su una riga finche' ci sta, poi su due, mai oltre il bordo
function zNomeSq(g,n,x,y,mw,f0){g.textAlign='center';g.textBaseline='middle';const F=f=>{g.font='400 '+f+'px '+AFONT;},w=t=>g.measureText(t).width;let f=f0;F(f);while(w(n)>mw&&f>f0*.76)F(--f);if(w(n)<=mw){g.fillText(n,x,y);return;}
  const p=n.split(/\\s+/);let A=n,B='';if(p.length>1){let d=1e9;F(16);for(let i=1;i<p.length;i++){const a=p.slice(0,i).join(' '),c=p.slice(i).join(' '),m=Math.max(w(a),w(c));if(m<d){d=m;A=a;B=c;}}}f=Math.round(f0*.82);F(f);while(Math.max(w(A),B?w(B):0)>mw&&f>8)F(--f);if(B){g.fillText(A,x,y-f*.2);g.fillText(B,x,y+f*.98);}else g.fillText(A,x,y);}
let COMM_TOP=null,""")
# intervallo: risultato in alto, al centro Snack e Secondo tempo
r("  return {R,cx,cy,y0,bWR:c(0)","""  if(MATCH&&MATCH.halftime&&st!=='final'){const sk=cpHtSk(),q=Math.min(W*.205,H*.115,88),d=sk?q+9:0,rr=sk?q:Math.min(R*.8,q*1.2),ty=Math.max(12,H*.022)+zCl(H*.05,30,42)*1.05;return {R,cx,cy,y0,ty,q:rr,bWR:c(0),bFO:c(1),energy:c(2),mb:c(3),say:{y:top,h:y0-12-top},cbtn:{x:cx+d-rr,y:cy-rr,w:2*rr,h:2*rr},snk:sk?{x:cx-d-rr,y:cy-rr,w:2*rr,h:2*rr+30}:{x:-99,y:-99,w:0,h:0}};}
  return {R,cx,cy,y0,bWR:c(0)""")
r("function commLayout(){","""const cpHtSk=()=>!!(CAR&&CAR.cur&&!MATCH.off);
const ZBUR=['M4 11.5a8 5.5 0 0 1 16 0z','M3.500 14.500h17','M5 17.500h14l-1 2.500H6z'].map(d=>new Path2D(d));
function zPausa(Lo,sL,sR,n){const C=CAR,ink='#f7f3e3',S_=ZCS,q=Lo.q;if(S_.ht0==null||n-(S_.ht1||0)>600)S_.ht0=n;S_.ht1=n;const t=(n-S_.ht0)/1000,E=d=>ZCALM?1:1-Math.pow(1-zCl((t-d)*2.6,0,1),3);
  // il risultato sale tra gli stemmi
  {const e=E(0),y=Lo.cy+(Lo.ty-4-Lo.cy)*e,f=Math.round(Math.min(W*.125,50));ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='400 '+f+'px '+AFONT;ctx.fillStyle='#fff';ctx.fillText(sL+' - '+sR,W/2,y);ctx.globalAlpha=e;ctx.font='600 15px '+CFONT;ctx.fillStyle='#ffd65a';ctx.fillText('Intervallo',W/2,y+f*.5+12);ctx.globalAlpha=1;}
  const disco=(b,col,d,fn)=>{const e=E(d),x=b.x+b.w/2,y=b.y+b.w/2;ctx.save();ctx.translate(x,y+(1-e)*30);ctx.globalAlpha=e;ctx.scale(.7+.3*e,.7+.3*e);fn(0);ctx.fillStyle='rgba(6,24,14,.34)';ctx.beginPath();ctx.arc(0,7,q,0,7);ctx.fill();ctx.fillStyle=col;ctx.beginPath();ctx.arc(0,0,q,0,7);ctx.fill();ctx.save();ctx.clip();ctx.fillStyle='rgba(0,0,0,.18)';ctx.beginPath();ctx.rect(-q-2,-q-2,2*q+4,2*q+4);ctx.arc(0,-q*.075,q,0,6.2832);ctx.fill('evenodd');ctx.restore();fn(1);ctx.restore();};
  disco(Lo.cbtn,'#d65f39',.12,k=>{if(!k){const u=(n/2400)%1;ctx.fillStyle='rgba(214,95,57,'+(.4*(1-u))+')';ctx.beginPath();ctx.arc(0,0,q*(1+u*.22),0,7);ctx.fill();return;}ctx.fillStyle=ink;ctx.beginPath();ctx.moveTo(-q*.1,-q*.6);ctx.lineTo(q*.15,-q*.45);ctx.lineTo(-q*.1,-q*.3);ctx.closePath();ctx.fill();zFitText('SECONDO',q*1.55,Math.round(q*.37),'400',AFONT);ctx.fillText('SECONDO',0,q*.02);ctx.fillText('TEMPO',0,q*.42);});
  if(!cpHtSk())return;const no=MATCH.energy>=.995,h=C.sn&&C.sn[0]||0,br=no||ZCALM?0:.5-.5*Math.cos(n/2600*6.2832);S_.hen=S_.hen==null||t<.05?0:S_.hen+(MATCH.energy-S_.hen)*.085;const ev=S_.hen,kc=zECol(Math.round(MATCH.energy*100)),qi=q*.79,qr=q*.93;
  disco(Lo.snk,'#0f3d25',.04,k=>{if(!k){ctx.scale(qi/q,qi/q);if(br>0){const g=ctx.createRadialGradient(0,0,q*.8,0,0,q*1.42);g.addColorStop(0,kc);g.addColorStop(1,'rgba(255,255,255,0)');ctx.save();ctx.globalAlpha*=.55*br;ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,q*1.42,0,7);ctx.fill();ctx.restore();}return;}
    if(br>0){ctx.save();ctx.globalAlpha*=.92*br;ctx.fillStyle=kc;ctx.beginPath();ctx.arc(0,0,q,0,7);ctx.fill();ctx.restore();}
    const cl=br>.5?'#0f3d25':ink,s=q*1/24;ctx.save();ctx.globalAlpha*=no?.55:1;ctx.save();ctx.translate(-12*s,-q*.76);ctx.scale(s,s);ctx.lineWidth=2;ctx.lineCap=ctx.lineJoin='round';ctx.strokeStyle=cl;for(const p of ZBUR)ctx.stroke(p);ctx.restore();ctx.fillStyle=cl;ctx.font='400 '+Math.round(q*.42)+'px '+AFONT;ctx.fillText('SNACK',0,q*.44);ctx.restore();
    ctx.scale(q/qi,q/qi);ctx.lineWidth=q*.115;ctx.lineCap='round';ctx.strokeStyle='rgba(8,30,18,.55)';ctx.beginPath();ctx.arc(0,0,qr,0,7);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.2)';ctx.beginPath();ctx.arc(0,0,qr,0,7);ctx.stroke();if(ev>.01){ctx.strokeStyle=kc;ctx.beginPath();ctx.arc(0,0,qr,-Math.PI/2,-Math.PI/2+6.2832*Math.min(1,ev));ctx.stroke();}
    if(h){const x=q*.7,y=-q*.7;ctx.fillStyle='#d65f39';ctx.beginPath();ctx.arc(x,y,13,0,7);ctx.fill();ctx.fillStyle=ink;ctx.font='700 16px '+CFONT;ctx.fillText(h,x,y+1);}});
  const e=E(.2),x=Lo.snk.x+q,y=Lo.cy+q+22;ctx.globalAlpha=e;const pt=Math.round(ev*100)+'%',pz=no||h?'':''+nrgP(C,0);ctx.font='400 23px '+AFONT;const w1=ctx.measureText(pt).width;ctx.fillStyle=kc;ctx.fillText(pt,x,y);
  if(pz){const Y=y+27;ctx.font='700 17px '+CFONT;const w=ctx.measureText(pz).width+22;ctx.fillStyle='#b9812a';ctx.beginPath();ctx.arc(x-w/2+8,Y+.6,8.600,0,7);ctx.fill();ctx.fillStyle='#f1bd4a';ctx.beginPath();ctx.arc(x-w/2+8,Y,8,0,7);ctx.fill();ctx.fillStyle='#8a5a14';ctx.font='400 9.5px '+AFONT;ctx.fillText('Z',x-w/2+8,Y+.6);ctx.fillStyle='#fff';ctx.font='700 17px '+CFONT;ctx.textAlign='left';ctx.fillText(pz,x-w/2+22,Y+.6);ctx.textAlign='center';}ctx.globalAlpha=1;}
function commLayout(){""")
r("  ctx.save();ctx.translate(cx,cy);ctx.scale(K,K);\n","  if(!ht){ctx.save();ctx.translate(cx,cy);ctx.scale(K,K);\n")
r("m*.9+n/900);ctx.textBaseline='middle';}\n  ctx.restore();","m*.9+n/900);ctx.textBaseline='middle';}\n  ctx.restore();}else zPausa(Lo,sL,sR,n);")
i=b.index("  else if(ht||fin){ctx.font='600 19px '+CFONT;");j=b.index("const b=Lo.cbtn;rrPath(ctx,b.x,b.y",i)
b=b[:i]+"  else if(ht){}\n  else if(fin){ctx.font='600 19px '+CFONT;ctx.fillStyle='#fff';ctx.fillText(gol+' gol · '+assist+' assist per '+PLAYER,cx,(S.y+Lo.cbtn.y)/2-2);"+b[j:]
# comandi: quattro tasselli
i=b.index("  const lab=(b,t)=>{ctx.font='600 15px '+CFONT;");j=b.index("\n}\n// dal cerchio si entra nell'azione",i)
b=b[:i]+"""  zComandi(Lo,pre);"""+b[j:]
import base64
SIM={k:"data:image/webp;base64,"+base64.b64encode(open("g102/ic_%s.webp"%k,"rb").read()).decode() for k in "fu1 fu2 fu3 lam por gua cro lun tar gal lep cuo pan".split()}
SIM["lav"]=re.search(r"[{,]mister:\"(data:image/webp;base64,[^\"]+)",b).group(1)
r("// dal cerchio si entra nell'azione","""const ZSM=__SIM__,ZSMI={};for(const k in ZSM){const i=new Image();i.src=ZSM[k];ZSMI[k]=i;}
const zSim=(k,x,y,s)=>{const i=ZSMI[k];if(!i.complete||!i.naturalWidth)return;const q=ctx.imageSmoothingQuality;ctx.imageSmoothingQuality='high';ctx.drawImage(i,x-s/2,y-s/2,s,s);ctx.imageSmoothingQuality=q;};
function zComandi(Lo,pre){const g=5,H_=Lo.bWR.h,box=(x,y,w,h)=>{rrPath(ctx,x,y+2.500,w,h,14);ctx.fillStyle='rgba(4,20,11,.4)';ctx.fill();rrPath(ctx,x,y,w,h,14);ctx.fillStyle='#24603d';ctx.fill();},cel=b=>{const x=Math.max(8,b.x+g/2),x2=Math.min(W-8,b.x+b.w-g/2);box(x,b.y,x2-x,b.h);return x+(x2-x)/2;},lab=(x,b,t)=>{ctx.fillStyle='#fff';ctx.textAlign='center';ctx.textBaseline='middle';zFitText(t,b.w-14,15,'600',CFONT);ctx.fillText(t,x,b.y+b.h-13);},tac=(x,y,n)=>{for(let i=0;i<3;i++){ctx.fillStyle=i<n?'#ffd65a':'rgba(4,20,11,.4)';ctx.beginPath();ctx.arc(x,y+(1-i)*9,3,0,7);ctx.fill();}},vy=Lo.y0+23;ctx.textBaseline='middle';
  if(pre&&MATCH.bench||cpSeduto()){const t=MATCH.off?'SOSTITUITO':'IN PANCHINA',x=8,w=Lo.mb.x-g/2-x,y=Lo.y0,im=ZSMI.pan;box(x,y,w,H_);ctx.save();rrPath(ctx,x,y,w,H_,14);ctx.clip();if(im.naturalWidth){const k=Math.max(w/im.naturalWidth,H_/im.naturalHeight);ctx.drawImage(im,x,y+H_-im.naturalHeight*k,im.naturalWidth*k,im.naturalHeight*k);}const G=ctx.createLinearGradient(x+w*.3,0,x+w*.62,0);G.addColorStop(0,'rgba(15,61,37,0)');G.addColorStop(1,'rgba(15,61,37,.95)');ctx.fillStyle=G;ctx.fillRect(x,y,w,H_);ctx.restore();ctx.textAlign='right';zFitText(t,w*.5,26,'400',AFONT);ctx.fillStyle='#ffd65a';ctx.fillText(t,x+w-16,y+H_/2+1);ctx.textAlign='center';}
  else{let x=cel(Lo.bWR);{const n=MATCH.wr,s=[27,32,38][n-1];zSim('fu'+n,x-5,vy+(38-s)/2-1,s);tac(x+23,vy,n);}lab(x,Lo.bWR,'Impegno');
    x=cel(Lo.bFO);{const f=MATCH.focus;if(f===1){const i=ZSMI.lav;if(i.complete&&i.naturalWidth)ctx.drawImage(i,x-18,vy-19,37,37);}else zSim(f?'gua':'por',x,vy-1,f?38:44);}lab(x,Lo.bFO,FOCUS[MATCH.focus]);
    x=cel(Lo.energy);{const v=Math.round(MATCH.energy*100);ctx.font='400 18px '+AFONT;const w=ctx.measureText(v+'%').width,x0=x-(w+24)/2;zSim('lam',x0+8,vy-1,29);ctx.textAlign='left';ctx.fillStyle=zECol(v);ctx.fillText(v+'%',x0+24,vy);}lab(x,Lo.energy,'Energia');}
  {const x=cel(Lo.mb),n=MATCH.speed;zSim(['tar','gal','lep'][n-1],x-5,vy-1,[42,38,44][n-1]);tac(x+27,vy,n);lab(x,Lo.mb,'Velocità');}}
// dal cerchio si entra nell'azione""".replace('__SIM__',json.dumps(SIM)))
# prima del via: divise disegnate, il tempo col suo simbolo
i=b.index("const ZMG=new Path2D(");j=b.index("// ---------- energia finita: ti cambiano",i)
b=b[:i]+"""const ZDV={m:'M124 5C142 38 233 40 248 6L262 15 364 80Q370 84 367 90L330 166Q326 173 319 169L289 149V358Q289 366 281 366H97Q89 366 89 358V149L59 170Q51 174 47 167L10 92Q7 85 13 81L112 15Z',
 c:'M124 5C142 38 233 40 248 6L262 15C240 66 134 66 112 15Z',sx:'M0 0H189V380H0Z',lu:'M243 45L262 15 364 80Q370 84 367 90L352 121Z',
 ms:'M10 92Q7 85 13 81L20 77 66 165 59 170Q51 174 47 167Z',as:'M89 149L59 170 53 160 90 134Z',ad:'M289 149L319 169 326 158 289 133Z',cs:'M89 149L98 143V205L89 226Z',cd:'M289 149L280 143V198L289 216Z',
 fs:'M36 123L66 102 77 119 45 142Z',fd:'M307 101L347 128 338 146 297 118Z',or:'M89 352H289V366H89Z'};
for(const k in ZDV)ZDV[k]=new Path2D(ZDV[k]);
// la maglia dei disegni del gioco (quella di Vita) nei colori della squadra: campiture piatte, luce da destra
const zCaldo=h=>{const a=hexToRgb(h),b=[214,176,122],k=lum(h)>.85?.16:.07;return 'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*k)).join(',')+')';};
function zDivisa(g,x,y,s,K){const c2=cdist(K.shirt,K.shorts)<70?(lum(K.shirt)>.55?'#27507c':'#f3ead6'):K.shorts,A=zCaldo(K.shirt),B=zCaldo(c2),nero=lum(K.shirt)<.2,D=o=>'rgba(20,16,40,'+o+')',L=o=>'rgba(255,240,214,'+(nero?o*.55:o)+')',F=(p,c)=>{g.fillStyle=c;g.fill(p);};
  g.save();g.translate(x,y);g.scale(s/376,s/376);F(ZDV.m,A);g.save();g.clip(ZDV.m);F(ZDV.lu,L(.24));F(ZDV.sx,D(.1));F(ZDV.cs,D(.16));F(ZDV.cd,D(.16));F(ZDV.or,D(.07));F(ZDV.fs,B);F(ZDV.fd,B);F(ZDV.ms,D(.26));F(ZDV.as,D(.3));F(ZDV.ad,D(.26));g.restore();
  F(ZDV.c,B);g.save();g.clip(ZDV.c);F(ZDV.sx,D(.16));g.restore();g.restore();}
// il tempo, disegnato come il cielo degli sfondi
function zTempo(g,x,y,s,w){g.save();g.translate(x,y);g.scale(s/40,s/40);const CR='#f7f3e3',sole=(a,b,r)=>{g.fillStyle='rgba(255,201,74,.3)';g.beginPath();g.arc(a,b,r*1.45,0,7);g.fill();g.fillStyle='#ffc94a';g.beginPath();g.arc(a,b,r,0,7);g.fill();g.save();g.clip();g.fillStyle='rgba(214,95,57,.3)';g.beginPath();g.arc(a+r*.45,b+r*.45,r*1.02,0,7);g.rect(a+3*r,b-3*r,-6*r,6*r);g.fill('evenodd');g.restore();},nu=(a,b,k,c,o)=>{g.save();g.translate(a,b);g.scale(k,k);g.fillStyle=c;g.beginPath();g.moveTo(-15,7);g.arc(-10,1.500,5.500,1.9,4.7);g.arc(-2,-3,8,3.6,5.900);g.arc(8,0,6.500,4.6,7.900);g.lineTo(14,7);g.closePath();g.fill();g.save();g.clip();g.fillStyle=o;g.fillRect(-20,2.500,40,8);g.restore();g.restore();};
  if(w==='sereno'||w==='estate')sole(0,0,11);
  else if(w==='nuvoloso'){sole(8,-7,7.500);nu(6,-1,.72,'#c9d6dc','#aebfc8');nu(-3,5,1,CR,'#d9dfda');}
  else{nu(0,-5,1.050,w==='neve'?CR:'#c9d6dc',w==='neve'?'#d9dfda':'#9fb3bf');if(w==='neve'){g.fillStyle='#fff';for(const [a,b] of [[-9,9],[0,13],[9,9]]){g.beginPath();g.arc(a,b,2.400,0,7);g.fill();}}else{g.strokeStyle='#7cc0ee';g.lineWidth=2.600;g.lineCap='round';g.beginPath();for(const [a,b] of w==='fango'?[[-6,6],[5,6]]:[[-9,7],[0,9],[9,7]]){g.moveTo(a+1.500,b);g.lineTo(a-1,b+5);}g.stroke();if(w==='fango'){g.fillStyle='#8a5b34';g.beginPath();g.ellipse(0,17,16,3.600,0,0,7);g.fill();g.fillStyle='rgba(124,192,238,.55)';g.beginPath();g.ellipse(-3,16.600,7,1.500,0,0,7);g.fill();}}}g.restore();}
function drawPre(Lo){const [L,R]=zCSide(),q=cpPreBox(Lo);[[L,q.L],[R,q.R]].forEach(([k,b])=>{zDivisa(ctx,b.x,b.y,b.s,k);const cx=b.x+b.s/2,cy=b.y+b.s+17;rrPath(ctx,cx-32,cy-12,64,24,12);ctx.fillStyle='rgba(255,255,255,.13)';ctx.fill();ctx.font='600 15px '+CFONT;ctx.fillStyle='#fff';ctx.textAlign='center';ctx.fillText('Cambia',cx,cy+.5);});
  const t=(WXNAME[WEATHER]||'').split(', '),mw=q.R.x-(q.L.x+q.L.s)-26,ic=46,gp=9;let f=20;ctx.textAlign='left';const mis=()=>{ctx.font='400 '+f+'px '+AFONT;return Math.max(...t.map(a=>ctx.measureText(a.toUpperCase()).width));};let w=mis();while(w+ic+gp>mw&&f>11){f--;w=mis();}const x=W/2-(w+ic+gp)/2;zTempo(ctx,x+ic/2,q.c,ic,WEATHER);ctx.fillStyle='#fff';ctx.textBaseline='middle';t.forEach((a,i)=>ctx.fillText(a.toUpperCase(),x+ic+gp,q.c+(i-(t.length-1)/2)*f*1.25+1));ctx.textAlign='center';}
function cpPreBox(Lo){const S_=Lo.say,s=zCl(S_.h-36,50,100),y=S_.y+Math.max(0,(S_.h-s-34)/2);return {L:{x:W*.17-s/2,y,s},R:{x:W*.83-s/2,y,s},c:y+s/2};}
function cpPreTap(p,Lo){const q=cpPreBox(Lo),[L,R]=zCSide(),inS=b=>p.x>b.x-14&&p.x<b.x+b.s+14&&p.y>b.y-10&&p.y<b.y+b.s+34;if(inS(q.L)){cpMaglia(L,R);return true;}if(inS(q.R)){cpMaglia(R,L);return true;}return p.y>Lo.say.y&&p.y<Lo.y0;}
"""+b[j:]
# sipario: il nome si misura davvero, mai oltre il bordo
r("stage.appendChild(c);\n  const [A,B]=c.querySelectorAll('.zh2')","stage.appendChild(c);{const mw=c.clientWidth-34;for(const e of c.querySelectorAll('.zh2 b')){e.style.padding='0';const w=e.offsetWidth,f=parseFloat(getComputedStyle(e).fontSize);if(w>mw){let k=f*mw/w;if(k<28&&/\\s/.test(e.textContent)){e.style.whiteSpace='normal';e.style.width=mw+'px';e.style.textAlign='center';k=Math.min(34,f);e.style.fontSize=k+'px';while((e.scrollWidth>mw+1||e.offsetHeight>k*2.3)&&k>14){k--;e.style.fontSize=k+'px';}}else e.style.fontSize=k+'px';}}}\n  const [A,B]=c.querySelectorAll('.zh2')")
# abilita': niente scarpe e niente tiri liberi
r(""",['tFr','cono','Tiri liberi','Dieci palloni']].map(""","""].map(""")
r("""<div class="zg3 zdr3" style="grid-template-columns:1fr 1fr">'""","""<div class="zg3 zdr3" style="grid-template-columns:1fr">'""")
r("""zOn('tFr',()=>cpDrill({free:10,left:10,ok:0,back:carSkills},null));""","")
r("'Abilità':'scarpe'","'Abilità':'cono'")
r("% · ogni prova −'+trE(C)+'%'","% · prova −'+trE(C)+'%'")

r("ctrl=62,","ctrl=66,")
r("sereno:'Sereno',nuvoloso:'Nuvoloso',pioggia:'Pioggia',fango:'Campo pesante',estate:'Caldo, campo secco'","sereno:'Soleggiato',nuvoloso:'Nuvoloso',pioggia:'Pioggia',fango:'Fango',estate:'Soleggiato'")
# la pioggia delle schermate e' la stessa della partita: gocce sottili, quasi dritte, stessa quantita' e velocita'
r("const n=k==='rain'?256:220,","const n=k==='rain'?512:220,")
r("g.strokeStyle='rgba(225,240,250,.55)';g.lineWidth=1.3;g.lineCap='round';for(let i=0;i<34;i++){const x=R()*n,y=R()*(n-30);g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+16+R()*10);g.stroke();}","g.strokeStyle='rgba(220,230,238,.38)';g.lineWidth=1.1;g.beginPath();for(let i=0;i<50;i++){const x=2+R()*(n-6),y=R()*(n-22);g.moveTo(x,y);g.lineTo(x+1.5,y+10+R()*10);}g.stroke();")
r("#zst .zwx.rain i{animation:zwr .62s linear infinite}","#zst .zwx.rain i{inset:-520px -10px 0;animation:zwr2 .52s linear infinite}@keyframes zwr2{to{transform:translate3d(0,512px,0)}}")
r("#zst .zwx.rain i+i{opacity:.55;animation-duration:.86s}","#zst .zwx.rain i+i{animation-duration:.42s;background-position:210px 130px}")
# ===== V139: croccante: resoconto dei soldi, contratto, statistiche, passaggi tra pagine, intervallo =====
r("const zSqBg=C=>'sfondo'+(ZSQC[C.cat]||1)+'.jpg'","const zSqBg=C=>'sq'+(ZSQC[C.cat]||1)+'.webp'")
# ---- suoni e piccoli colpi ----
r("// ---------- settimana ----------\n","""// ---------- la mano croccante: suoni brevi, scatti a molla, monete che volano ----------
const zNota=(f0,f1,d,v,ty,t)=>{try{const A=SND.ctx;if(!A||A.state!=='running')return;const n=A.currentTime+(t||0),o=A.createOscillator(),g=A.createGain();o.type=ty||'sine';o.frequency.setValueAtTime(f0,n);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,n+d);g.gain.setValueAtTime(.0001,n);g.gain.exponentialRampToValueAtTime(v,n+.004);g.gain.exponentialRampToValueAtTime(.0001,n+d);o.connect(g);g.connect(SND.efx);o.start(n);o.stop(n+d+.02);}catch(e){}};
const zTin=(k,t)=>{const f=1976*Math.pow(2,Math.min(k||0,14)/12);zNota(f,f,.09,.10,'triangle',t);zNota(f*1.335,f*1.335,.42,.13,'sine',(t||0)+.055);zNota(f*3.02,f*3.02,.08,.035,'sine',(t||0)+.055);};   // moneta
const zTock=(k,v,t)=>{const f=300*Math.pow(2,(k||0)/12);zNota(f*1.9,f,.085,v||.2,'sine',t);};     // tocco
const zTonf=(v,t)=>{zNota(170,46,.26,v||.55,'sine',t);zNota(900,120,.05,(v||.55)*.25,'triangle',t);};   // botta
const zVib=m=>{try{navigator.vibrate&&navigator.vibrate(m);}catch(e){}};
const zPop=(e,d,o)=>{if(!e)return;o=o||{};za(e,[{opacity:0,transform:'scale('+(o.s||.4)+') translateY('+(o.y==null?18:o.y)+'px)'},{opacity:1,transform:'scale(1.12) translateY(-3px)',offset:.52},{transform:'scale(.965) translateY(0)',offset:.76},{opacity:1,transform:'none'}],{delay:d||0,duration:o.d||430,easing:'ease-out',fill:'backwards'});};
const zConta=(e,a,b,ms,f)=>{if(!e)return;if(ZCALM||a===b){e.textContent=f?f(b):b;return;}const t0=performance.now(),g=n=>{if(!e.isConnected)return;const u=Math.min(1,(n-t0)/ms),q=1-Math.pow(1-u,3);e.textContent=f?f(Math.round(a+(b-a)*q)):Math.round(a+(b-a)*q);if(u<1)requestAnimationFrame(g);};requestAnimationFrame(g);};
const ZMON='<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#b9812a"/><circle cx="12" cy="11.3" r="10.2" fill="#f1bd4a"/><circle cx="12" cy="11.3" r="7.6" fill="none" stroke="#c98f2c" stroke-width="1.2"/><text x="12" y="15.6" text-anchor="middle" font-family="Anton,Arial Narrow,sans-serif" font-size="12" fill="#8a5a14">Z</text></svg>';
// ---------- settimana ----------
""")
# ---- resoconto ----
i=b.index("  // due colonne: quanto prendi da solo e quanto aggiunge");j=b.index("  const nx=()=>{const f=Q.shift();if(f)f(nx);else carHome();};zOn('bk',nx);}",i)
b=b[:i]+r"""  const xg=[wage,gb,ab,sp].map(v=>C.ag?agB(C,v):0),G=o.goals||0,A_=o.ass||0,nc=ZSHOP.Case.filter(x=>C.own[x[0]]!=null).length,spot=!C.pr&&C.energy<100,per=(t,on)=>'<img class="'+(on?'':'om')+'" src="'+zSqI(t,on?C[t].k:0)+'" alt="">',
    rw=(ic,l,s,v,x)=>'<div class="rw"><span class="ic">'+zIco(ic,44)+'</span><span class="l"><b>'+l+'</b>'+(s?'<small>'+s+'</small>':'')+'</span><span class="v">+<b>0</b></span><span class="p">+<b>0</b></span></div>',
    en=(ic,l,v)=>'<div class="en" data-v="'+v+'">'+ic+'<b>+'+v+'</b><small>'+l+'</small></div>',ZI2=k=>'<img src="'+ZSM[k]+'" alt="">';
  frame(zHead('Resoconto','Settimana '+(C.week-1)+' · anno '+C.year,null)+'<div class="zrk"><div class="pr"><span></span>'+per('ag',C.ag)+'</div>'+rw('busta','Stipendio','',wage,xg[0])+rw('pallone',G+' gol','',gb,xg[1])+rw('sc1',A_+' assist','',ab,xg[2])+rw('sponsor','Sponsor','',sp,xg[3])
   +'<div class="eb"><img src="'+ZSM.lam+'" alt=""><div class="br"><i class="a" style="width:'+e0+'%"></i><i class="b" style="left:0;width:'+e0+'%"></i></div><b id="rsE" hidden></b></div><div class="es">'+en(ZI2('lun'),'Riposo',rec)+en(per('pr',C.pr),'Coach',pr)+en(zIco('casale',40),'Case',casa)+(love?en(zIco('ragazza',40),rln(C,'gf'),love):'')+'</div></div>'
   +'<div class="zbs'+(spot?' due':'')+'">'+(spot?'<button class="zbt zoro" id="wAd" aria-label="Spot"><img src="'+ZIC.spot+'" alt=""><img class="fr" src="'+ZSM.lam+'" alt=""></button>':'')+'<button class="zbt" id="bk"><span><b>Continua</b></span></button></div>');
  const sh=UI.querySelector('.zsheet'),R=[...UI.querySelectorAll('.zrk .rw')],E_=[...UI.querySelectorAll('.zrk .en')],hT=UI.querySelector('.zht h1');let tt=0,vv=.85,skip=ZCALM,fine=false,kk=0;hT.innerHTML='<span class="zrc">'+ZMON+'+<b id="rsT">0</b></span>';const T_=document.getElementById('rsT'),BS=UI.querySelector('.zbs'),bar=UI.querySelector('.zrk .br .a'),bas=UI.querySelector('.zrk .br .b'),eT=document.getElementById('rsE');
  const W_=ms=>new Promise(k=>{if(skip||!sh.isConnected)return k();let t0=performance.now(),el=0;const f=()=>{const n=performance.now();el+=(n-t0)*vv;t0=n;if(skip||!sh.isConnected||el>=ms)k();else requestAnimationFrame(f);};requestAnimationFrame(f);});
  // le monetine saltano fuori dalla riga, restano un attimo in aria e piombano sul monetone, che si schiaccia, scintilla e cresce
  const gr=hT.querySelector('svg');let big=1;
  const colpo=()=>{if(!gr.isConnected)return;za(gr,[{transform:'scale('+big+')'},{transform:'scale('+big*1.34+','+big*.74+')',offset:.18},{transform:'scale('+big*.88+','+big*1.2+')',offset:.45},{transform:'scale('+big*1.07+','+big*.95+')',offset:.7},{transform:'scale('+big+')'}],{duration:260,easing:'ease-out'});gr.style.transform='scale('+big+')';
    const q=sh.getBoundingClientRect(),z=gr.getBoundingClientRect(),X=z.left-q.left+z.width/2,Y=z.top-q.top+z.height/2,an=document.createElement('i');an.className='zan2';sh.appendChild(an);const w=za(an,[{transform:'translate('+(X-30)+'px,'+(Y-30)+'px) scale(.7)',opacity:.95},{transform:'translate('+(X-30)+'px,'+(Y-30)+'px) scale(1.75)',opacity:0}],{duration:330,easing:'ease-out',fill:'both'});setTimeout(()=>an.remove(),340);
    for(let k=0;k<4;k++){const s=document.createElement('i'),g=Math.random()*6.283,l=34+Math.random()*34;s.className='zsc';sh.appendChild(s);za(s,[{transform:'translate('+(X-3)+'px,'+(Y-3)+'px) scale(1)',opacity:1},{transform:'translate('+(X-3+Math.cos(g)*l)+'px,'+(Y-3+Math.sin(g)*l)+'px) scale(.2)',opacity:0}],{duration:300+Math.random()*140,easing:'ease-out',fill:'both'});setTimeout(()=>s.remove(),460);}};
  const vola=async(el,v,num,da)=>{if(!v){zTock(-7,.09);return;}const n=Math.max(5,Math.min(16,v+3)),q=sh.getBoundingClientRect(),a=(da||el).getBoundingClientRect(),s0=tt;let f=0;
    for(let i=0;i<n;i++){if(skip)break;const z=gr.getBoundingClientRect(),d=[24,30,20,27][i%4],m=document.createElement('i');m.className='zmo';m.innerHTML=ZMON;m.style.cssText='width:'+d+'px;height:'+d+'px';m.firstChild.style.cssText='width:100%;height:100%';sh.appendChild(m);
      const x0=a.left-q.left+a.width/2-d/2,y0=a.top-q.top+a.height/2-d/2,x1=z.left-q.left+z.width/2-d/2,y1=z.top-q.top+z.height/2-d/2,hx=x0+(Math.random()*120-60)+(x1-x0)*.12,hy=y0-40-Math.random()*46,D=680;
      const mo=za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(.2) rotateY(0deg)',easing:'cubic-bezier(.1,.8,.3,1)'},{transform:'translate('+hx+'px,'+hy+'px) scale(1.3) rotateY(360deg)',offset:.42,easing:'cubic-bezier(.6,0,.9,.4)'},{transform:'translate('+x1+'px,'+y1+'px) scale(.85) rotateY(900deg)'}],{duration:D,fill:'both'});if(i%2===0)zNota(520+i*22,900+i*30,.05,.05,'sine');
      if(mo){mo.playbackRate=vv;mo.onfinish=()=>{m.remove();if(!T_.isConnected||skip)return;f++;big=Math.min(1.28,big+.012);colpo();zTin(kk++%15);zNota(150,70,.05,.12,'sine');if(f%2)zVib(7);T_.textContent=s0+Math.round(v*f/n);za(T_,[{transform:'scale(1)'},{transform:'scale(1.22)',offset:.3},{transform:'none'}],{duration:190});};}else m.remove();
      num.textContent=Math.round(v*(i+1)/n);await W_(78);}
    num.textContent=v;tt=s0+v;await W_(700);T_.textContent=tt;};
  // tanti gol: niente scritte, solo botta, scossa e monete che scoppiano dalla riga
  const botto=(r,k)=>{if(skip)return;const q=sh.getBoundingClientRect(),a=r.querySelector('.ic').getBoundingClientRect(),x0=a.left-q.left+a.width/2-13,y0=a.top-q.top+a.height/2-13;zTonf(.4+.1*k);zVib([18,20,26+8*k]);za(r.querySelector('.ic'),[{transform:'scale(1)'},{transform:'scale(1.55) rotate(-14deg)'},{transform:'scale(.9) rotate(6deg)'},{transform:'none'}],{duration:380});const d=2+k*1.6;za(UI.querySelector('.zrk'),[{transform:'none'},{transform:'translate('+-d+'px,'+d*.6+'px)'},{transform:'translate('+d+'px,'+-d*.5+'px)'},{transform:'translate('+-d*.4+'px,'+d*.3+'px)'},{transform:'none'}],{duration:240});
    const n=6+k*5;for(let i=0;i<n;i++){const m=document.createElement('i'),g=Math.random()*6.283,l=60+Math.random()*(70+k*34),x=x0+Math.cos(g)*l+40,y=y0+Math.sin(g)*l*.8;m.className='zmo';m.innerHTML=ZMON;sh.appendChild(m);za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(.3)',opacity:1},{transform:'translate('+x+'px,'+(y-24)+'px) scale(1.05) rotateY(360deg)',opacity:1,offset:.42},{transform:'translate('+(x+(x-x0)*.25)+'px,'+(y+130)+'px) scale(.75) rotateY(900deg)',opacity:0}],{duration:640+Math.random()*320,easing:'cubic-bezier(.15,.7,.5,1)',fill:'both'});setTimeout(()=>m.remove(),1000);}for(let i=0;i<Math.min(6,2+k);i++)zTin(i*2+k,.04+i*.055);};
  const conto=[wage,gb,ab,sp],finale=()=>{fine=true;R.forEach((r,i)=>{r.style.opacity=1;r.classList.toggle('z',!conto[i]);r.querySelector('.v b').textContent=conto[i];r.querySelector('.p b').textContent=xg[i];r.querySelector('.p').classList.toggle('si',xg[i]>0);const l=r.querySelector('.pl');if(l)l.remove();});E_.forEach(e=>{e.style.opacity=1;e.classList.toggle('z',!+e.dataset.v);});T_.textContent=tot;bar.style.width=C.energy+'%';eT.textContent=Math.round(C.energy)+'%';eT.style.color=bar.style.background=zEnergyCol(C.energy);BS.classList.add('si');[...BS.children].forEach((x,i)=>zPop(x,i*70,{s:.7}));sh.querySelectorAll('.zmo').forEach(m=>{if(skip)m.remove();});};
  bas.style.background=zEnergyCol(e0);bar.style.background=zEnergyCol(e0);eT.style.color=zEnergyCol(e0);
  // dito premuto: va piu' svelto; dito alzato: torna con calma
  const vel=v=>{if(vv===v)return;vv=v;if(sh.getAnimations)for(const a of sh.getAnimations({subtree:true}))try{a.updatePlaybackRate(v);}catch(e){}},su=()=>vel(.85);sh.addEventListener('pointerdown',()=>{if(!fine)vel(2);});for(const k of ['pointerup','pointercancel','pointerleave'])sh.addEventListener(k,su);sh.style.touchAction='manipulation';sh.addEventListener('contextmenu',e=>e.preventDefault());
  (async()=>{R.concat(E_).forEach(x=>x.style.opacity=0);await W_(420);
    for(let i=0;i<4;i++){const r=R[i],v=conto[i];if(!sh.isConnected)return;r.style.opacity=1;r.classList.toggle('z',!v);zPop(r,0,{s:.86,y:14,d:340});zTock(i*2,.2);await W_(170);
      const nb=i===1?G:i===2?A_:0;if(nb){const l=r.querySelector('.l b');const pl=document.createElement('span');pl.className='pl';for(let k=0;k<Math.min(nb,6);k++){if(skip)break;l.innerHTML=(k+1)+(i===1?' gol':' assist');zPop(l,0,{s:.6,y:0,d:260});zTock(4+k*3,.26);zVib(12);await W_(190);}l.innerHTML=nb+(i===1?' gol':' assist');}
      await vola(r.querySelector('.v'),v,r.querySelector('.v b'),r.querySelector('.ic'));const p=r.querySelector('.p');if(xg[i]){p.classList.add('si');zPop(p,0,{s:.5,y:0,d:280});await vola(p,xg[i],p.querySelector('b'));}
      if((i===1||i===2)&&nb>1&&v){botto(r,Math.min(nb,5)-1);await W_(560);}await W_(90);}
    let ee=e0;for(let i=0;i<E_.length;i++){if(!sh.isConnected)return;const e=E_[i],v=+e.dataset.v;e.style.opacity=1;e.classList.toggle('z',!v);zPop(e,0,{s:.5,d:340});if(v){const n=Math.min(100,ee+v);bar.style.width=n+'%';bar.style.background=zEnergyCol(n);eT.style.color=zEnergyCol(n);zConta(eT,Math.round(ee),Math.round(n),380,x=>x+'%');ee=n;for(let k=0;k<4;k++)zTock(i*4+k*2,.13,k*.07);}else zTock(-7,.09);await W_(v?400:190);}
    if(sh.isConnected)finale();})();
  zOn('wAd',()=>adShow(()=>{const a=C.energy;C.energy=Math.min(100,C.energy+5);carSave();const b=document.getElementById('wAd');if(!b)return;zConta(eT,Math.round(a),Math.round(C.energy),450,x=>x+'%');bar.style.width=C.energy+'%';eT.style.color=bar.style.background=zEnergyCol(C.energy);for(let k=0;k<5;k++)zTock(k*3,.2,k*.07);b.remove();BS.classList.remove('due');},true));
"""+b[j:]
# ---- statistiche ----
i=b.index("function zPgStat(C){");j=b.index("function zPgOn(C){",i)
b=b[:i]+r"""const ZTB=['Stagione','Carriera','Nazionale','Anni','Trofei'];
function zPgStat(C){const b=C.hb||{},m=v=>v?Math.round(v)+' m':'–',S_=ZSTV===0?C.ss:ZSTV===1?C.tot:C.nz||ZSTAT0(),av=S_.rn?S_.rs/S_.rn:0;let h;
  if(ZSTV<3){const rg=ZSTV===1?C.rec&&C.rec.gol:S_.rg,rp=ZSTV===1?C.rec&&C.rec.pas:S_.rp,big=(ic,v,l)=>'<div class="bg">'+zIco(ic,46)+'<b data-n="'+(v||0)+'">'+(v||0)+'</b><small>'+l+'</small></div>',sm=(v,l)=>'<div><b'+(typeof v==='number'?' data-n="'+v+'"':'')+'>'+v+'</b><small>'+l+'</small></div>',col=v=>v>=7?'var(--green)':v>=6?'var(--gold)':'var(--red)';
    h='<div class="zs3">'+big('squadra',S_.apps,'Presenze')+big('pallone',S_.gol,'Gol')+big('sc1',S_.ass,'Assist')+'</div><div class="zsv"><div class="vt" style="--c:'+(av?col(av):'rgba(255,255,255,.3)')+';--q:'+(av*10).toFixed(0)+'"><b>'+(av?av.toFixed(1).replace('.',','):'–')+'</b></div><div class="fo"><small>Media voto</small><span>'+[0,1,2,3,4].map(i=>{const v=C.form[C.form.length-5+i];return v==null?'<i></i>':'<i style="height:'+Math.round(14+Math.max(0,Math.min(1,(v-4)/6))*22)+'px;background:'+col(v)+'"></i>';}).join('')+'</span></div><div class="up">'+zIco('coppa',38)+'<b data-n="'+(S_.best||0)+'">'+(S_.best||0)+'</b><small>Uomo partita</small></div></div><div class="zs4">'+sm(S_.tri||0,'Triplette')+sm(S_.pas||0,'Passaggi')+sm(m(rg),'Gol più lontano')+sm(m(rp),'Passaggio più lungo')+'</div>';}
  else if(ZSTV===3){const Q=C.ss,L=(C.hist||[]).slice(),d=k=>Q[k]-(b[k]||0);L.push([C.year,C.club,C.cat,d('apps'),d('gol'),d('ass'),d('best')]);
    h='<div class="zvw zan">'+L.reverse().map(r=>'<div><em>'+r[0]+'</em><span><b>'+cpNm(r[1])+'</b><small>'+r[2]+'</small></span><i>'+zIco('pallone',24)+'<b>'+r[4]+'</b></i><i>'+zIco('sc1',26)+'<b>'+r[5]+'</b></i></div>').join('')+'</div>';}
  else{const P=(C.pal||[]).slice().reverse();h=P.length?'<div class="zvw zbh">'+P.map(p=>'<div>'+zIco(troI(p[2]),64)+'<b>'+esc(p[2])+'</b><small>'+cpNm(p[1])+' · anno '+p[0]+'</small></div>').join('')+'</div>':'<div class="zvu">'+zIco('coppa',92)+'</div>';}
  return '<div class="zpc zst2" id="zSt"><div class="zsg">'+ZTB.map((t,i)=>'<button data-sv="'+i+'"'+(i===ZSTV?' class="on"':'')+'>'+t+'</button>').join('')+'</div>'+h+'</div>';}
// ogni pagina entra col suo scatto
function zPagIn(i){if(ZCALM||!document.getElementById('hSw'))return;const q=s=>[...UI.querySelectorAll(s)];
  if(i===0){q('#zSt .zsg button').forEach((e,k)=>zPop(e,k*28,{s:.7,y:-10,d:320}));q('#zSt .bg,#zSt .zan>div,#zSt .zbh>div,#zSt .zvu').slice(0,8).forEach((e,k)=>{zPop(e,70+k*85,{s:.35,y:26,d:470});zTock(k*4,.2,.1+k*.085);const n=e.querySelector(':scope>b[data-n]');if(n)setTimeout(()=>zConta(n,0,+n.dataset.n,520),120+k*85);});q('#zSt .zsv>*').forEach((e,k)=>zPop(e,330+k*70,{s:.5,y:16}));q('#zSt .fo i').forEach((e,k)=>za(e,[{transform:'scaleY(0)'},{transform:'scaleY(1.25)',offset:.6},{transform:'none'}],{delay:470+k*55,duration:320,fill:'backwards'}));q('#zSt .zs4>div').forEach((e,k)=>zPop(e,470+k*45,{s:.7,y:14,d:360}));if(q('#zSt .zsv').length)zTock(14,.16,.4);}
  else if(i===2){q('.zcq .zcm>div').forEach((e,k)=>{zPop(e,40+k*75,{s:.4,y:22,d:440});zTock(k*3,.18,.06+k*.075);});zPop(q('.zcq .zbt')[0],250,{s:.7,y:14});q('.zcq .zqi').forEach((e,k)=>{za(e,[{transform:'translateY(112%) scale(.94,1.06)'},{transform:'translateY(-5%) scale(1.03,.97)',offset:.5},{transform:'translateY(1.5%) scale(.985,1.02)',offset:.74},{transform:'none'}],{delay:170+k*150,duration:620,easing:'cubic-bezier(.3,.7,.4,1)',fill:'backwards'});zTonf(.2,.36+k*.15);});q('.zcq .zqn').forEach((e,k)=>{[...e.children].forEach((x,z)=>za(x,[{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{delay:330+k*150+z*45,duration:260,fill:'backwards'}));const u=e.querySelector('u');if(u)za(u,[{transform:'scaleX(0)'},{transform:'none'}],{delay:520+k*150,duration:520,fill:'backwards'});});}
  else{const g=q('.hxr')[0];za(g,[{transform:'scale(.86)'},{transform:'scale(1.05)',offset:.5},{transform:'scale(.985)',offset:.75},{transform:'none'}],{duration:420});zPop(q('.hxst')[0],110,{s:.7,y:10,d:360});zTonf(.18,.08);}}
"""+b[j:]
i=b.index("function zPgOn(C){zOn('stV',");j=b.index("  zSqOn();zOn('ctR'",i)
b=b[:i]+"""function zPgOn(C){for(const e of UI.querySelectorAll('[data-sv]'))e.onclick=()=>{const v=+e.dataset.sv;if(v===ZSTV)return;ZSTV=v;const o=document.getElementById('zSt');if(!o)return;const d=document.createElement('div');d.innerHTML=zPgStat(C);const n=d.firstChild;o.replaceWith(n);zPgOn(C);zPagIn(0);};
"""+b[j:]
r("let cur=-1,tk=0;","let cur=-1,tk=0,via=false;setTimeout(()=>via=true,700);")
r("if(i===cur)return;cur=ZPG=i;","if(i===cur)return;const pv=cur;cur=ZPG=i;if(via&&pv>=0)zPagIn(i);")
# ---- contratto: poche cose, grandi ----
i=b.index("  return '<div class=\"zpc zcq\"><div class=\"zhx\"><h2>Contratto</h2>");j=b.index("+'<div class=\"zsq\"><i class=\"zqb\"",i)
b=b[:i]+"""  const tz=(ic,l,v)=>'<div>'+zIco(ic,42)+'<span class="nu"><b>'+v+'</b>'+(C.ag&&agB(C,v)?'<u>+'+agB(C,v)+'</u>':'')+'</span><small>'+l+'</small></div>';
  return '<div class="zpc zcq"><div class="zhx"><h2>Contratto</h2><span class="vl">Valore '+zCoin('<b>'+zValue(C)+'</b>')+'</span></div><div class="zcm">'+tz('busta','Stipendio',c[0])+tz('pallone','Bonus gol',c[1])+tz('sc1','Bonus assist',c[2])+'</div><div class="zrn"><button class="zbt" id="ctR"><img src="'+ZIC.penna+'" alt=""><span><b>Rinnova</b></span></button></div>'
   """+b[j:]
# ---- scelta del procuratore: niente filtri animati, tutti presenti subito ----
r("""aria-label="'+s[0]+'"><img decoding="sync" src="'+zSqI(t,i)+'" alt="">""","""aria-label="'+s[0]+'"><img class="sc" decoding="sync" src="'+zSqI(t,i)+'" alt=""><img class="lu" decoding="sync" src="'+zSqI(t,i)+'" alt="">""")
r("E.forEach((e,i)=>{za(e,[{opacity:0,translate:'0 26px'},{opacity:1,translate:'0 0'}],{delay:200+i*90,duration:480});e.onclick=()=>{if(i===k)return;k=i;","E.forEach((e,i)=>{za(e,[{transform:'translateY(60%)'},{transform:'translateY(-4%)',offset:.55},{transform:'none'}],{delay:i*55,duration:400,easing:'ease-out',fill:'backwards'});e.onclick=()=>{if(i===k)return;k=i;zTock(i*4,.24);zVib(10);za(e,[{transform:'translateY(5%) scale(1.02,.96)'},{transform:'translateY(-5%) scale(.98,1.04)',offset:.45},{transform:'none'}],{duration:320});")
r("cpObj(C);carSave();ZSQN=t;B();};}","cpObj(C);carSave();ZSQN=t;for(let q=0;q<5;q++)zTin(q*2,q*.06);zVib(30);B();};}")
r("  za(i,[{filter:'brightness(0)',opacity:.66,","  setTimeout(()=>{zTonf(.5);for(let q=0;q<4;q++)zTin(q*4,.05+q*.06);zVib([20,30,40]);},640);za(i,[{filter:'brightness(0)',opacity:.66,")
# ---- intervallo: i due dischi arrivano dai lati, si toccano e rimbalzano ----
r("const e=E(d),x=b.x+b.w/2,y=b.y+b.w/2;ctx.save();ctx.translate(x,y+(1-e)*30);ctx.globalAlpha=e;ctx.scale(.7+.3*e,.7+.3*e);","const x=b.x+b.w/2,y=b.y+b.w/2,sg=x<W/2-4?-1:x>W/2+4?1:0,tt=Math.max(0,t-.1),o=ZCALM?0:Math.exp(-6.2*tt)*Math.cos(10.5*tt),sq=ZCALM?0:Math.exp(-5.5*Math.max(0,tt-.15))*Math.sin(Math.max(0,tt-.15)*19)*.11;if(!ZCALM&&t<.1)return;if(!S_.htk&&tt>.15){S_.htk=1;zTonf(.6);zTock(7,.2,.02);zVib(35);}ctx.save();ctx.translate(x+(sg?sg*W*.62*o:0),y-(sg?0:H*.5*o));ctx.globalAlpha=1;ctx.scale(1-sq,1+sq);")
r("if(S_.ht0==null||n-(S_.ht1||0)>600)S_.ht0=n;","if(S_.ht0==null||n-(S_.ht1||0)>600){S_.ht0=n;S_.htk=0;}")
r("{const e=E(0),y=Lo.cy+(Lo.ty-4-Lo.cy)*e,f=Math.round(Math.min(W*.125,50));","{const e=E(0),q_=ZCALM?1:1-Math.exp(-6.5*t)*Math.cos(8.5*t),y=Lo.cy+(Lo.ty-4-Lo.cy)*q_,f=Math.round(Math.min(W*.125,50)*(1+.5*(1-e)));")
# ---- vesti ----
r("#ui .hxch .cap{","""#ui .zbt{all:unset;box-sizing:border-box;position:relative;display:flex;align-items:center;justify-content:center;gap:10px;min-height:58px;padding:6px 16px 11px;border-radius:18px;background:#d65f39;color:#fff;cursor:pointer;text-align:center;box-shadow:inset 0 -6px 0 #a9431f,inset 0 2px 0 rgba(255,226,196,.45),0 6px 0 rgba(4,20,11,.35);transition:transform .09s,box-shadow .09s;-webkit-tap-highlight-color:transparent}#ui .zbt:active{transform:translateY(5px);box-shadow:inset 0 -2px 0 #a9431f,inset 0 2px 0 rgba(255,226,196,.3),0 1px 0 rgba(4,20,11,.35)}#ui .zbt span{display:block}#ui .zbt b{display:block;font:400 25px/1.15 var(--T);letter-spacing:.03em;text-transform:uppercase}#ui .zbt small{display:block;font:600 13px/1.1 var(--B);color:inherit;white-space:nowrap}#ui .zbt img{width:50px;height:50px;object-fit:contain;margin:-14px 0 -8px -6px}#ui .zbt.zoro img{width:58px;height:58px;margin:-18px 0 -8px}#ui .zbt.zoro .fr{width:40px;height:40px;margin:-6px 0 -2px;filter:drop-shadow(0 0 0 #a9431f)}#ui .zbt.zoro{background:#2f6796;box-shadow:inset 0 -6px 0 #1f4668,inset 0 2px 0 rgba(200,228,248,.45),0 6px 0 rgba(4,20,11,.35)}#ui .zbt.zoro:active{box-shadow:inset 0 -2px 0 #1f4668,0 1px 0 rgba(4,20,11,.35)}
#ui .zbs{display:grid;gap:12px;padding-bottom:8px;opacity:0;pointer-events:none}#ui .zbs.si{opacity:1;pointer-events:auto}#ui .zbs.due{grid-template-columns:1fr 1fr}
#ui .zrc{display:inline-flex;align-items:center;justify-content:center;gap:4px;color:#ffd65a;font:400 clamp(44px,8.4vh,62px)/1 var(--T)}#ui .zrc svg{width:.82em;height:.82em;margin-right:6px}#ui .zrc b{font:inherit}
#ui .zrk{margin:0 -16px;user-select:none;-webkit-user-select:none}#ui .zrk .pr{display:flex;justify-content:flex-end;padding:0 18px;height:38px;overflow:hidden}#ui .zrk .pr img{width:52px;height:46px;object-fit:cover;object-position:50% 0}#ui .zrk img.om{filter:brightness(0);opacity:.5}#ui .zrk .rw{display:grid;grid-template-columns:48px 1fr auto 52px;align-items:center;gap:10px;padding:clamp(1px,.55vh,6px) 18px;color:#fff}#ui .zrk .rw:nth-child(even){background:rgba(255,255,255,.07)}#ui .zrk .ic .zim{width:clamp(36px,5.6vh,46px)!important;height:clamp(36px,5.6vh,46px)!important}#ui .zrk .l b{display:inline-block;font:400 22px/1.15 var(--T);letter-spacing:.02em;text-transform:uppercase}#ui .zrk .l small{display:block;font:600 14px/1.1 var(--B);opacity:.75}#ui .zrk .v{font:400 27px/1 var(--T);color:#ffd65a;text-align:right}#ui .zrk .p{font:400 19px/1 var(--T);text-align:center;color:rgba(255,255,255,.42)}#ui .zrk .p.si{color:var(--green)}#ui .zrk .v b,#ui .zrk .p b{font:inherit}#ui .zrk .rw.z .v{color:rgba(255,255,255,.42)}#ui .zrk .rw.z .l{opacity:.62}
#ui .zrk .eb{display:grid;grid-template-columns:30px 1fr;align-items:center;gap:8px;padding:clamp(8px,1.6vh,16px) 18px 6px}#ui .zrk .eb img{width:34px;height:34px}#ui .zrk .eb>b{font:400 24px/1 var(--T);text-align:right}#ui .zrk .br{position:relative;height:20px;border-radius:10px;background:rgba(4,20,11,.5);overflow:hidden;box-shadow:inset 0 2px 0 rgba(0,0,0,.25)}#ui .zrk .br i{position:absolute;left:0;top:0;bottom:0;border-radius:10px;transition:width .38s cubic-bezier(.3,1.5,.5,1),background .3s;box-shadow:inset 0 -5px 0 rgba(0,0,0,.13)}#ui .zrk .es{display:flex;gap:8px;padding:4px 16px 0}#ui .zrk .en{flex:1;min-width:0;display:grid;grid-template-columns:auto 1fr;column-gap:6px;align-items:center;background:#24603d;border-radius:14px;padding:4px 6px 5px;color:#fff}#ui .zrk .en img{grid-row:1/3;width:38px!important;height:38px!important;object-fit:contain}#ui .zrk .en b{font:400 18px/1.1 var(--T);color:var(--green)}#ui .zrk .en small{font:600 13px/1.1 var(--B);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#ui .zrk .en.z b{color:rgba(255,255,255,.45)}#ui .zrk .es:has(.en:nth-child(4)) .en{grid-template-columns:1fr;justify-items:center}#ui .zrk .es:has(.en:nth-child(4)) .en img{grid-row:auto;width:30px!important;height:30px!important}
#ui .zmo{position:absolute;left:0;top:0;width:26px;height:26px;z-index:9;pointer-events:none;will-change:transform}#ui .zmo svg{display:block;width:26px;height:26px}#ui .zan2{position:absolute;left:0;top:0;width:60px;height:60px;border-radius:50%;border:5px solid #ffe59a;box-sizing:border-box;z-index:8;pointer-events:none}#ui .zsc{position:absolute;left:0;top:0;width:7px;height:7px;border-radius:50%;background:#fff3c4;z-index:9;pointer-events:none}#ui .zrc b{display:inline-block}
#ui .zcq .vl{display:inline-flex;align-items:center;gap:6px;font:600 16px/1 var(--B);color:#fff}#ui .zcq .vl .zcoin b{font:400 21px/1 var(--T)}#ui .zcq .zcm{background:none;padding:2px 12px 0;gap:8px}#ui .zcq .zcm>div,#ui .zcq .zcm>div+div{border:0;background:#24603d;border-radius:14px;padding:8px 2px 8px;gap:3px}#ui .zcq .zcm .nu{display:flex;align-items:baseline;gap:4px;font:400 28px/1 var(--T)}#ui .zcq .zcm .nu b{font:inherit;color:#ffd65a}#ui .zcq .zcm u{font:400 17px/1 var(--T)}#ui .zcq .zcm small{font:600 14px/1 var(--B);color:#fff;opacity:.9}#ui .hx .zrn{padding:10px 0 14px}#ui .hx .zbt{display:flex;width:100%;box-sizing:border-box;position:relative;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:5px 16px 10px;border-radius:18px;background:#d65f39;color:#fff;text-align:center;box-shadow:inset 0 -6px 0 #a9431f,inset 0 2px 0 rgba(255,226,196,.45),0 6px 0 rgba(4,20,11,.35);transition:transform .09s,box-shadow .09s}#ui .hx .zbt:active{transform:translateY(5px);box-shadow:inset 0 -2px 0 #a9431f,0 1px 0 rgba(4,20,11,.35)}#ui .cq1 .zcm .zim{width:32px!important;height:32px!important}#ui .cq1 .zcm>div{padding:5px 2px 6px!important}#ui .hx .cq1 .zrn{padding:8px 0 11px}#ui .hx .cq1 .zbt{min-height:46px}
#ui .zsq.tre .zqp img.sc{filter:brightness(.5) saturate(.55);transform:scale(.8);transition:none}#ui .zsq.tre .zqp img.lu{filter:none;opacity:0;transform:scale(.8);transition:transform .24s cubic-bezier(.3,1.6,.5,1),opacity .12s;will-change:transform,opacity}#ui .zsq.tre .zqp.on img.lu{opacity:1;transform:scale(.96)}#ui .zsq.tre .zqp.on img.sc{filter:brightness(.5) saturate(.55);transform:scale(.8);visibility:hidden}#ui .zsq.tre .zqp:first-of-type img{left:56%}
#ui .hx .zst2{padding:12px 12px 13px}#ui .zsg{display:grid;grid-template-columns:repeat(5,auto);gap:3px;padding:3px;border-radius:13px;background:rgba(4,20,11,.42);margin-bottom:10px}#ui .hx .zsg button{padding:9px 1px;min-width:0;border-radius:10px;font:600 13px/1 var(--B);color:rgba(255,255,255,.8);text-align:center}#ui .hx .zsg .on{background:#f7f3e3;color:#0f3d25}
#ui .zs3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#ui .zs3 .bg{display:flex;flex-direction:column;align-items:center;gap:3px;background:#24603d;border-radius:16px;padding:9px 2px 10px;color:#fff}#ui .zs3 b{font:400 34px/1 var(--T)}#ui .zs3 small,#ui .zs4 small,#ui .up small,#ui .fo small{font:600 14px/1.1 var(--B);color:#fff;opacity:.85}
#ui .zsv{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:12px;margin:10px 4px}#ui .vt{width:62px;height:62px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,#0f3d25 61%,transparent 62%),conic-gradient(var(--c) calc(var(--q)*1%),rgba(4,20,11,.5) 0)}#ui .vt b{font:400 23px/1 var(--T);color:#fff}#ui .fo{display:grid;gap:6px;color:#fff}#ui .fo span{display:flex;align-items:flex-end;gap:5px;height:36px}#ui .fo i{width:15px;height:8px;border-radius:5px;background:rgba(4,20,11,.5);transform-origin:50% 100%}#ui .up{display:grid;grid-template-columns:auto auto;align-items:center;justify-items:start;column-gap:5px;color:#fff}#ui .up b{font:400 26px/1 var(--T)}#ui .up small{grid-column:1/-1;justify-self:center}
#ui .zs4{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;text-align:center;color:#fff}#ui .zs4>div{display:flex;flex-direction:column;align-items:center;gap:4px}#ui .zs4 b{font:400 19px/1 var(--T);color:#ffd65a}#ui .zs4 small{font-size:12.5px;text-wrap:balance}
#ui .zvw.zan,#ui .zvw.zbh{margin:0;-webkit-mask:none;mask:none;display:grid;gap:7px}#ui .zan>div{display:grid;grid-template-columns:30px 1fr auto auto;align-items:center;gap:10px;background:#24603d;border-radius:14px;padding:8px 12px;color:#fff}#ui .zan em{font:400 24px/1 var(--T);font-style:normal;color:#ffd65a}#ui .zan span b{display:block;font:700 17px/1.15 var(--B)}#ui .zan small{font:600 13.5px/1.1 var(--B);opacity:.8}#ui .zan i{display:inline-flex;align-items:center;gap:4px;font-style:normal;font:400 20px/1 var(--T)}#ui .zvw.zbh{grid-template-columns:repeat(3,1fr)}#ui .zbh>div{display:flex;flex-direction:column;align-items:center;text-align:center;gap:3px;background:#24603d;border-radius:14px;padding:9px 4px;color:#fff}#ui .zbh b{font:700 14px/1.1 var(--B)}#ui .zbh small{font:600 12.5px/1.1 var(--B);opacity:.8}#ui .zvu{display:grid;justify-items:center;padding:16px 0 10px;color:#fff}#ui .zvu .zim{filter:brightness(0);opacity:.35}#ui .zvu p{margin:8px 0 0;font:600 17px/1.2 var(--B)}
#ui .hxch .cap{""")


# ===================== V140 =====================
# ---- premi personali: via ----
i=b.index("    if(s.apps>=e*.4&&av>=7){P.push(['Giocatore dell\\'anno del club'");j=b.index("    C.endK=C.year;C.endP=pos;",i);b=b[:i]+b[j:]
r("function zMigra(C){if(!C.nz)C.nz=ZSTAT0();if(!C.sn)C.sn={};","function zMigra(C){if(!C.nz)C.nz=ZSTAT0();if(!C.sn)C.sn={};if(C.pal&&C.pal.some(p=>ZNOP.test(p[2])))C.pal=C.pal.filter(p=>!ZNOP.test(p[2]));zAnni(C);")
# ---- anni: l'anno si archivia prima di promozioni e trasferimenti; le carriere gia' cominciate si raddrizzano ----
r("function cpHist(C){","""const ZNOP=/dell'anno|Miglior giocatore|Idolo della piazza|Miglior giovane|Re del girone|Pallone di platino/;
function zAnni(C){if(C.hv)return;C.hv=1;const H_=C.hist||[];if(!H_.length)return;const Q=H_.map(x=>x.slice()),ul=y=>{let k=-1;Q.forEach((x,i)=>{if(x[0]===y)k=i;});return k;};
  for(const x of H_){const k=ul(x[0]);if(Q.filter(z=>z[0]===x[0]).length>1)continue;const p=ul(x[0]-1);if(p>=0){x[1]=Q[p][1];x[2]=Q[p][2];}else if(x[0]===1)x[2]='Terza Categoria';if(k<0)continue;}}
function cpHist(C){""")
r("function cpMove(){const C=CAR,i=lgi(C.cat),old=C.cat;","function cpMove(){const C=CAR,i=lgi(C.cat),old=C.cat;if(C.mvK!==C.year&&C.hsK!==C.year){C.hsK=C.year;cpHist(C);}")
# ---- giornale: via, finche' non lo riscrive Lorenzo ----
r("Q.push(nx=>cpGiornale(C,r,nx));","")
# ---- pioggia e neve: sempre ----
r("  // gol: fascia nel colore di chi segna\n","  drawWeatherFX(false);\n  // gol: fascia nel colore di chi segna\n")
# ---- pagine: prima il vuoto, poi si compongono; una volta sola, finche' non si gioca ----
r("function zPagIn(i){if(ZCALM||!document.getElementById('hSw'))return;const q=s=>[...UI.querySelectorAll(s)];","""let ZVIS={};
const zPK=i=>i===0?'s'+ZSTV:'p'+i,zPel=i=>{const w=document.getElementById('hSw');return w&&w.children[i]&&w.children[i].firstElementChild;};
function zAtt(){for(const i of [0,2]){const e=zPel(i);if(e)e.classList.toggle('zatt',!ZCALM&&!ZVIS[zPK(i)]);}}
function zPagIn(i){if(ZCALM||!document.getElementById('hSw'))return;const pe=zPel(i),kk=zPK(i),gia=ZVIS[kk];ZVIS[kk]=1;if(pe)pe.classList.remove('zatt');if(gia)return;const q=s=>[...UI.querySelectorAll(s)];if(i===2)zPop(q('.zcq .zhx')[0],0,{s:.8,y:8,d:320});""")
r("if(via&&pv>=0)zPagIn(i);","if(pv<0){zAtt();if(i===1)ZVIS.p1=1;else if(!ZVIS[zPK(i)])requestAnimationFrame(()=>zPagIn(i));}else if(via)zPagIn(i);else{const e=zPel(i);if(e)e.classList.remove('zatt');ZVIS[zPK(i)]=1;}")
r("carWeekly(o){const C=zPro(zFix(CAR)),","carWeekly(o){ZVIS={};const C=zPro(zFix(CAR)),")
# ---- procuratore e coach entrano dai lati, con calma ----
r("za(e,[{transform:'translateY(112%) scale(.94,1.06)'},{transform:'translateY(-5%) scale(1.03,.97)',offset:.5},{transform:'translateY(1.5%) scale(.985,1.02)',offset:.74},{transform:'none'}],{delay:170+k*150,duration:620,easing:'cubic-bezier(.3,.7,.4,1)',fill:'backwards'});zTonf(.2,.36+k*.15);",
  "const s_=k?1:-1;za(e,[{transform:'translateX('+s_*125+'%) rotate('+s_*5+'deg)',easing:'cubic-bezier(.16,.7,.3,1)'},{transform:'translateX('+-s_*5+'%) rotate('+-s_*2.4+'deg)',offset:.62,easing:'ease-in-out'},{transform:'translateX('+s_*1.6+'%) rotate('+s_*.9+'deg)',offset:.82,easing:'ease-in-out'},{transform:'none'}],{delay:260+k*420,duration:1250,fill:'backwards'});zTonf(.2,.26+k*.42+.72);")
r("for(const x of e.children)" if False else "{delay:330+k*150+z*45,duration:260,fill:'backwards'}","{delay:820+k*420+z*70,duration:320,fill:'backwards'}")
r("{delay:520+k*150,duration:520,fill:'backwards'}","{delay:1050+k*420,duration:620,fill:'backwards'}")
r("za(e,[{transform:'translateY(60%)'},{transform:'translateY(-4%)',offset:.55},{transform:'none'}],{delay:i*55,duration:400,easing:'ease-out',fill:'backwards'});",
  "{const s_=i?1:-1,d=[60,420,240][i];za(e,[{transform:'translateX('+s_*(i===1?230:130)+'%)',easing:'cubic-bezier(.16,.7,.3,1)'},{transform:'translateX('+-s_*4+'%)',offset:.66,easing:'ease-in-out'},{transform:'none'}],{delay:d,duration:1000,fill:'backwards'});zTonf(.13,(d+640)/1000);}")
# ---- scelta: misura giusta dal primo istante ----
r("ov=()=>Math.max(s.scrollHeight-s.clientHeight,(()=>{const li=D&&D.querySelector('li:last-child'),z=D&&D.closest('.zbd');return li&&G?li.getBoundingClientRect().bottom-(z?Math.min(z.getBoundingClientRect().bottom+z.scrollTop,G.getBoundingClientRect().top-4):G.getBoundingClientRect().top-4):0;})());",
  "ov=()=>{const z=D&&D.closest('.zbd'),li=D&&D.querySelector('li:last-child');return z&&li?li.getBoundingClientRect().bottom-z.getBoundingClientRect().bottom+4:0;};")
r("  zSqFit();requestAnimationFrame(zSqFit);setTimeout(zSqFit,420);zOn('zBack',B);G.onclick","  T0.classList.add('z0');zSqFit();requestAnimationFrame(()=>requestAnimationFrame(()=>T0.classList.remove('z0')));zOn('zBack',B);G.onclick")
r("G=document.getElementById('zsG'),D=document.getElementById('zsD'),up=","G=document.getElementById('zsG'),D=document.getElementById('zsD'),T0=UI.querySelector('.zsq.tre'),up=")
# ---- logo: niente scoperta a tendina ricalcolata a ogni fotogramma, immagini gia' pronte ----
r("za(zL('d'),[{opacity:0,clipPath:'inset(0 100% 0 0)'},{opacity:1,clipPath:'inset(0 0 0 0)'}],{delay:h+220,duration:420,easing:'linear'});","zL('d').style.transformOrigin='0 50%';za(zL('d'),[{opacity:0,transform:'translateX(-60px) scaleX(.2)'},{opacity:1,transform:'scaleX(1.05)',offset:.7},{opacity:1,transform:'none'}],{delay:h+220,duration:420,easing:'ease-out'});")
r("  const Qc=Q.cloneNode();","  for(const i of zLg.querySelectorAll('img'))if(i.decode)i.decode().catch(()=>{});\n  const Qc=Q.cloneNode();")
# ---- riposo, coach e case: ogni pezzo si vede salire ----
i=b.index("    let ee=e0;for(let i=0;i<E_.length;i++)");j=b.index("    if(sh.isConnected)finale();})();",i)
b=b[:i]+r"""    let ee=e0;const lamp=UI.querySelector('.zrk .eb img'),nu=UI.querySelector('.zrk .br .n');
    for(let i=0;i<E_.length;i++){if(!sh.isConnected)return;const e=E_[i],v=+e.dataset.v;e.style.opacity=1;e.classList.toggle('z',!v);zPop(e,0,{s:.5,d:340});zTock(v?i*3:-7,v?.16:.09);await W_(v?360:190);if(!v)continue;
      const n=Math.min(100,ee+v),su=n-ee,col=zEnergyCol(n);if(su<=0)continue;
      // i fulmini partono dalla casella e vanno sulla barra: a ogni arrivo la barra cresce di un pezzo
      const k_=Math.max(3,Math.min(12,Math.round(su/4))),q=sh.getBoundingClientRect(),a=(e.querySelector('img')||e).getBoundingClientRect(),br=bar.parentElement.getBoundingClientRect();let ar=0;
      nu.style.left=ee+'%';nu.style.width='0%';nu.style.opacity=1;
      const cre=()=>{ar++;const w=su*ar/k_;nu.style.width=w+'%';za(lamp,[{transform:'scale(1)'},{transform:'scale(1.35) rotate(-8deg)',offset:.35},{transform:'none'}],{duration:200});zNota(300+ (ee+w)*7,360+(ee+w)*8,.09,.13,'triangle');if(ar%2)zVib(6);};
      for(let k=0;k<k_;k++){if(skip)break;const m=document.createElement('i');m.className='zmo';m.innerHTML='<img src="'+ZSM.lam+'" alt="">';sh.appendChild(m);const x0=a.left-q.left+a.width/2-13,y0=a.top-q.top+a.height/2-13,x1=br.left-q.left+br.width*(ee+su*(k+1)/k_)/100-13,y1=br.top-q.top+br.height/2-13;
        const mo=za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(.3)',easing:'cubic-bezier(.1,.8,.3,1)'},{transform:'translate('+(x0+(Math.random()*60-30))+'px,'+(y0-34-Math.random()*20)+'px) scale(1.25)',offset:.45,easing:'cubic-bezier(.6,0,.9,.4)'},{transform:'translate('+x1+'px,'+y1+'px) scale(.7)'}],{duration:520,fill:'both'});
        if(mo){mo.playbackRate=vv;mo.onfinish=()=>{m.remove();if(!skip&&sh.isConnected)cre();};}else{m.remove();cre();}await W_(75);}
      await W_(620);bar.style.width=n+'%';bar.style.background=col;eT.textContent=Math.round(n)+'%';nu.style.width=su+'%';await W_(60);nu.style.opacity=0;za(bar.parentElement,[{transform:'none'},{transform:'scale(1.025,1.35)',offset:.3},{transform:'scale(.995,.9)',offset:.6},{transform:'none'}],{duration:300});zTonf(.2);ee=n;await W_(330);}
"""+b[j:]
r("""<i class="b" style="left:0;width:'+e0+'%"></i></div>""","""<i class="b" style="left:0;width:'+e0+'%"></i><i class="n"></i></div>""")
# ---- secondo tempo: il pallino prende la rincorsa, schiaccia Snack e torna in mezzo ----
r("if(MATCH.halftime){if(CAR&&CAR.cur&&inR(Lo.snk)){cpSnkGo();return;}if(inR(Lo.cbtn)){MATCH.halftime=false;addLine('Inizia il secondo tempo','n',45);}return;}",
  "if(MATCH.halftime){if(ZCS.hx)return;if(CAR&&CAR.cur&&inR(Lo.snk)){if(!MATCH.off)zSnack(1);return;}if(inR(Lo.cbtn)){ZCS.hx=performance.now();ZCS.hk=0;ZCS.hb=[];zTock(5,.22);zVib(12);}return;}")
i=b.index("  const disco=(b,col,d,fn)=>{");j=b.index("fn(0);ctx.fillStyle='rgba(6,24,14,.34)'",i)
b=b[:i]+r"""  const sk_=cpHtSk(),u=S_.hx?(ZCALM?9:(n-S_.hx)/1000):-1,X0=Lo.cbtn.x+Lo.cbtn.w/2-Lo.cx,eo=x=>1-Math.pow(1-zCl(x,0,1),3),ei=x=>Math.pow(zCl(x,0,1),2.4);
  // rincorsa .0-.2, colpo a .36, lo snack scoppia, il pallino rimbalza e si ferma in mezzo a .95
  const dx=u<0?0:!sk_?0:u<.2?q*.34*eo(u/.2):u<.36?q*.34-(q*.34+q*.62)*ei((u-.2)/.16):-q*.62+(q*.62-X0)*(1-Math.exp(-7*(u-.36))*Math.cos(13*(u-.36))),sx=u<0?1:u<.2?1-.1*eo(u/.2):u<.36?1.14:1+.2*Math.exp(-9*(u-.36))*Math.cos(26*(u-.36)),sg_=u<0?1:1+zCl((u-.72)/.26,0,1)*(Lo.R/q-1)*eo((u-.72)/.26);
  if(u>=.36&&!S_.hk){S_.hk=1;if(sk_){zTonf(.9);zCrok(.5);zTin(6,.05);zVib([30,20,45]);const x=Lo.snk.x+q,y=Lo.cy;for(let k=0;k<26;k++){const g=2.2+Math.random()*2.6+(k%3?0:Math.random()*3),v=180+Math.random()*420;S_.hb.push([x,y,Math.cos(g)*v,Math.sin(g)*v*.8-120,3+Math.random()*q*.13,['#0f3d25','#f7f3e3','#e9b23c','#d65f39','#6fa04f'][k%5],Math.random()*6,Math.random()*14-7]);}}else zTonf(.5);}
  if(u>=1.02){S_.hx=0;S_.hb=[];S_.ht0=null;MATCH.halftime=false;addLine('Inizia il secondo tempo','n',45);return;}
  const disco=(b,col,d,fn)=>{const ar=b===Lo.cbtn;const x=b.x+b.w/2+(ar?dx:0),y=b.y+b.w/2,sg=x<W/2-4?-1:x>W/2+4?1:0,tt=Math.max(0,t-.1),o=ZCALM||u>=0?0:Math.exp(-6.2*tt)*Math.cos(10.5*tt),sq=ZCALM||u>=0?0:Math.exp(-5.5*Math.max(0,tt-.15))*Math.sin(Math.max(0,tt-.15)*19)*.11;if(!ZCALM&&t<.1)return;if(!S_.htk&&tt>.15){S_.htk=1;zTonf(.6);zTock(7,.2,.02);zVib(35);}ctx.save();ctx.translate(x+(sg?sg*W*.62*o:0),y-(sg?0:H*.5*o));ctx.globalAlpha=1;ctx.scale(1-sq,1+sq);if(u>=0){if(ar)ctx.scale(sx*sg_,sg_/sx);else{if(u>=.44)  {ctx.restore();return;}const k=zCl((u-.31)/.13,0,1);ctx.translate(-q*k,0);ctx.scale(Math.max(.05,1-k),1+k*.55);}}"""+b[j:]
r("  const e=E(.2),x=Lo.snk.x+q,y=Lo.cy+q+22;ctx.globalAlpha=e;","  if(u>=0){for(const p of S_.hb||[]){const a=u-.36,l=zCl(1-a/.6,0,1);if(a<0)continue;ctx.save();ctx.translate(p[0]+p[2]*a*(1.4-a*.7),p[1]+p[3]*a+900*a*a);ctx.rotate(p[6]+p[7]*a);ctx.scale(l,l);ctx.fillStyle=p[5];rrPath(ctx,-p[4],-p[4]*.7,p[4]*2,p[4]*1.4,p[4]*.5);ctx.fill();ctx.restore();}return;}\n  const e=E(.2),x=Lo.snk.x+q,y=Lo.cy+q+22;ctx.globalAlpha=e;")
# il pallino arancione deve stare sopra allo snack mentre lo schiaccia
b=b.replace("ctx.fillText(gol+' gol","ctx.fillText(gol+' gol")
# prezzo sotto al disco: ora si sceglie nel menu
i=b.index("pz=no||h?'':''+nrgP(C,0);");b=b.replace("pz=no||h?'':''+nrgP(C,0);","pz='';",1)
# ---- snack: il menu ----
i=b.index("function carNrg(back){");j=b.index("// in partita, prima del via e all'intervallo",i)
b=b[:i]+r"""function carNrg(back){zSnack(0,typeof back==='function'?back:carHome);}
const zCrok=(v,t)=>{try{const A=SND.ctx;if(!A||A.state!=='running')return;for(let k=0;k<4;k++){const n=A.currentTime+(t||0)+k*.028+Math.random()*.01,L=A.sampleRate*.04|0,B=A.createBuffer(1,L,A.sampleRate),d=B.getChannelData(0);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,3);const s=A.createBufferSource(),f=A.createBiquadFilter(),g=A.createGain();s.buffer=B;f.type='bandpass';f.frequency.value=1500+Math.random()*2200;f.Q.value=.8;g.gain.value=(v||.5)*(1-k*.17);s.connect(f);f.connect(g);g.connect(SND.efx);s.start(n);}}catch(e){}};
let ZSNI=0;
function zSnack(inP,back){if(stage.querySelector('.zpz'))return;const C=zPro(zFix(CAR)),o=document.createElement('section'),EN=()=>inP?MATCH.energy*100:C.energy,pie=()=>EN()>=99.5,RI={boss:'mister',team:'squadra',fans:'tifosi',gf:'ragazza',spons:'sponsor'};C.sn=C.sn||{};let busy=false;
  const ef=(ic,n,l)=>'<span class="ef">'+ic+'<b>'+n+'</b><small>'+l+'</small></span>',lam='<img src="'+ZSM.lam+'" alt="">',efs=i=>{const f=NRG[i][3];return '<span class="ef so">'+lam+'<small>Energia</small></span>'+(f.sk?ef(zIco('cono',34),'+'+f.sk,'Abilità'):'')+(f.rel?ef(zIco('ragazza',34),'+'+5*f.rel,'Rapporti'):'');};
  o.className='zpz';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label','Snack');
  o.innerHTML='<div class="ta"><div class="tp"><button class="bk" aria-label="Indietro">'+ZI.back+'</button><h1>Snack</h1><span class="mo">'+ZMON+'<b></b></span></div><div class="pi"></div><div class="nm"></div></div><div class="sc"></div><div class="gi"><div class="eb">'+lam+'<div class="br"><i></i></div></div><div class="cta"></div></div>';
  for(const t of ['pointerdown','mousedown','touchstart','touchend','pointerup','click'])o.addEventListener(t,e=>e.stopPropagation());stage.appendChild(o);
  const $=s=>o.querySelector(s),pi=$('.pi'),nm=$('.nm'),sc=$('.sc'),cta=$('.cta'),mo=$('.mo b'),bar=$('.br i'),ene=()=>{const e=EN();bar.style.width=e+'%';bar.style.background=zEnergyCol(e);};mo.textContent=C.stars;ene();
  const chiudi=()=>{if(busy==='via')return;busy='via';za(o,[{transform:'none'},{transform:'translateY(102%)'}],{duration:300,easing:'cubic-bezier(.5,0,.75,.2)',fill:'both'});setTimeout(()=>o.remove(),ZCALM?0:300);if(back)back();};
  const fit=()=>{const x=$('.gi');o.style.setProperty('--z',1);const s=o.scrollHeight-o.clientHeight;if(s>1)o.style.setProperty('--z',Math.max(.7,1-s/260));};
  const tiles=()=>{sc.className='sc';sc.innerHTML=NRG.map((n,i)=>{const p=nrgP(C,i),q=C.sn[i]||0;return '<button data-sn="'+i+'" class="'+(i===ZSNI?'on':'')+(C.stars<p&&!q?' no':'')+'" aria-label="'+n[0]+'"><span class="fo">'+zIco(n[4],56)+'</span><span class="pr">'+ZMON+p+'</span>'+(q?'<em>'+q+'</em>':'')+'</button>';}).join('');for(const e of sc.children)e.onclick=()=>vai(+e.dataset.sn);};
  const bott=()=>{const q=C.sn[ZSNI]||0,p=nrgP(C,ZSNI),f=NRG[ZSNI][3],no=pie()&&!f.sk&&!f.rel,pu=C.stars>=p,cm=k=>'<button class="zbt co'+k+'"'+(pu?'':' disabled')+'><b>Compra</b><span>'+ZMON+p+'</span></button>',sp=!inP&&C.adW!==C.year+'.'+C.week&&!pie();
    cta.innerHTML=(q?cm(' pc')+'<button class="zbt ma"'+(no?' disabled':'')+'><b>Mangia</b></button>':cm(''))+(sp?'<button class="zbt zoro spt" aria-label="Spot"><img src="'+ZIC.spot+'" alt=""><img class="fr" src="'+ZSM.lam+'" alt=""></button>':'');cta.className='cta'+(q?' due':'')+(sp?' sp':'');
    const a=$('.co'),m=$('.ma'),s=$('.spt');if(a)a.onclick=compra;if(m)m.onclick=mangia;if(s)s.onclick=()=>{o.remove();cpSpotE(()=>zSnack(0,back));if(!UI.querySelector('.zad'))zSnack(0,back);};};
  const mostra=d=>{const n=NRG[ZSNI];pi.innerHTML='<i class="om"></i><span class="ci">'+zIco(n[4],240)+'</span>';nm.innerHTML='<h2>'+n[0]+'</h2><div class="es">'+efs(ZSNI)+'</div>';
    if(d!=null){za(pi.querySelector('.ci'),[{transform:'translateX('+(d>=0?60:-60)+'%) translateY(-20%) rotate('+(d>=0?16:-16)+'deg) scale(.7)',opacity:0},{transform:'translateY(4%) scale(1.09,.92)',opacity:1,offset:.5},{transform:'translateY(-3%) scale(.97,1.05)',offset:.75},{transform:'none'}],{duration:460,easing:'ease-out'});za(pi.querySelector('.om'),[{transform:'translateX(-50%) scale(.3)',opacity:0},{transform:'translateX(-50%) scale(1.12)',opacity:1,offset:.5},{transform:'translateX(-50%)'}],{duration:460});zPop(nm.firstChild,60,{s:.86,y:8,d:300});[...nm.querySelectorAll('.ef')].forEach((e,k)=>zPop(e,120+k*60,{s:.5,y:10,d:320}));}};
  const vai=i=>{if(busy||i===ZSNI)return;const d=i-ZSNI;ZSNI=i;zTock(i*3,.24);zTonf(.14,.12);zVib(10);for(const e of sc.children)e.classList.toggle('on',+e.dataset.sn===i);zPop(sc.children[i].querySelector('.fo'),0,{s:.8,y:0,d:280});mostra(d);bott();};
  let sx=null;pi.addEventListener('pointerdown',e=>{sx=e.clientX;});pi.addEventListener('pointerup',e=>{if(sx==null)return;const d=e.clientX-sx;sx=null;if(Math.abs(d)>34)vai(Math.max(0,Math.min(NRG.length-1,ZSNI+(d<0?1:-1))));});
  // le monete volano dal portamonete al cibo
  const compra=()=>{const p=nrgP(C,ZSNI);if(busy||C.stars<p)return;const da=C.stars;C.stars-=p;C.sn[ZSNI]=(C.sn[ZSNI]||0)+1;carSave();busy=true;const q=o.getBoundingClientRect(),a=$('.mo svg').getBoundingClientRect(),z=pi.getBoundingClientRect(),n=Math.max(4,Math.min(12,p));zConta(mo,da,C.stars,n*50+200);const ci=pi.querySelector('.ci');
    for(let k=0;k<n;k++){const m=document.createElement('i');m.className='mz';m.innerHTML=ZMON;o.appendChild(m);const x0=a.left-q.left,y0=a.top-q.top,x1=z.left-q.left+z.width/2-13+Math.random()*50-25,y1=z.top-q.top+z.height*.5+Math.random()*30-15,w=za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(1)'},{transform:'translate('+(x0*.6+x1*.4)+'px,'+(y0+20)+'px) scale(1.25) rotateY(360deg)',offset:.4},{transform:'translate('+x1+'px,'+y1+'px) scale(.5) rotateY(800deg)'}],{delay:k*46,duration:420,fill:'both',easing:'ease-in'});const f=()=>{m.remove();zTin(k);za(ci,[{transform:'scale(1)'},{transform:'scale(1.06,.95)'},{transform:'none'}],{duration:130});};if(w)w.onfinish=f;else f();}
    setTimeout(()=>{if(!o.isConnected)return;busy=false;zTonf(.3);zVib(18);za(ci,[{transform:'scale(1)'},{transform:'scale(1.16,.86)',offset:.3},{transform:'scale(.95,1.08)',offset:.6},{transform:'none'}],{duration:320});tiles();bott();zPop(sc.children[ZSNI].querySelector('em'),0,{s:.2,y:0});zPop($('.ma'),0,{s:.7,y:6});},ZCALM?0:n*46+440);};
  const mangia=()=>{if(busy||!C.sn[ZSNI])return;const f=NRG[ZSNI][3];if(pie()&&!f.sk&&!f.rel)return;busy=true;C.sn[ZSNI]--;C.snk=(C.snk||0)+1;if(inP){MATCH.energy=1;MATCH.snk=1;cpLive();}else{C.energy=100;cpObj(C);}carSave();const ci=pi.querySelector('.ci'),mor=[[84,26],[50,44],[20,62],[58,92]],br=pi.getBoundingClientRect(),q=o.getBoundingClientRect(),g=['#c98a45','#e9b23c','#f3e3c0','#d65f39'];
    mor.forEach((m,k)=>setTimeout(()=>{if(!o.isConnected)return;const v=mor.slice(0,k+1).map(z=>'radial-gradient(circle at '+z[0]+'% '+z[1]+'%,transparent 27%,#000 28%)').join(',');ci.style.webkitMaskImage=ci.style.maskImage=v;ci.style.webkitMaskComposite='source-in';ci.style.maskComposite='intersect';zCrok(.8);zTonf(.22);zVib(22);za(ci,[{transform:'none'},{transform:'scale(.93) rotate('+(k%2?5:-5)+'deg)'},{transform:'none'}],{duration:180});
      for(let z=0;z<9;z++){const c=document.createElement('i'),r=5+Math.random()*8,x=br.left-q.left+br.width/2+(m[0]-50)*1.8,y=br.top-q.top+br.height*m[1]/100,w=Math.random()*150-75;c.className='mz bc';c.style.cssText='width:'+r+'px;height:'+r*.8+'px;background:'+g[z%4];o.appendChild(c);const h=za(c,[{transform:'translate('+x+'px,'+y+'px)'},{transform:'translate('+(x+w*.7)+'px,'+(y-26-Math.random()*30)+'px) rotate(180deg)',offset:.35,easing:'ease-in'},{transform:'translate('+(x+w)+'px,'+(y+150)+'px) rotate(420deg) scale(.4)',opacity:0}],{duration:560+Math.random()*200,easing:'ease-out',fill:'both'});if(h)h.onfinish=()=>c.remove();else c.remove();}
      if(k===3){ci.style.opacity=0;za(pi.querySelector('.om'),[{opacity:1,transform:'translateX(-50%)'},{opacity:0,transform:'translateX(-50%) scale(.2)'}],{duration:200,fill:'forwards'});ene();for(let z=0;z<7;z++)zNota(380+z*90,430+z*100,.1,.12,'triangle',.1+z*.06);za($('.br'),[{transform:'none'},{transform:'scale(1.03,1.4)',offset:.6},{transform:'none'}],{delay:380,duration:320});setTimeout(()=>scelte(f.sk||0,f.rel||0),ZCALM?0:820);}},ZCALM?0:k*230));};
  // quello che da' in piu' si sceglie qui
  const scelte=(sk,rel)=>{if(!o.isConnected)return;if(!sk&&!rel){busy=false;if(inP){chiudi();return;}tiles();mostra(0);bott();return;}
    const L=sk?CAR_SK.map(([k,l])=>[k,l,C.sk[k]]):cpRl(C);pi.innerHTML='<span class="ci gd">'+zIco(sk?'cono':'ragazza',150)+'</span>';nm.innerHTML='<h2>'+(sk?'Abilità':'Rapporti')+'</h2><div class="es"><span class="ef gr"><b>+'+(sk?1:5)+'</b></span></div>';cta.innerHTML='';sc.className='sc sl';sc.innerHTML=L.map(x=>'<button data-k="'+x[0]+'"><small>'+(sk?x[1]:esc(x[1]))+'</small><b>'+Math.round(x[2])+'</b><i><u style="width:'+x[2]+'%"></u></i></button>').join('');zPop(pi.firstChild,0,{s:.5});let gi=false;
    [...sc.children].forEach((e,k)=>{zPop(e,60+k*45,{s:.6,y:12,d:340});e.onclick=()=>{if(gi)return;gi=true;const K=e.dataset.k,T=sk?C.sk:C.rel,a=T[K];T[K]=Math.min(100,a+(sk?1:5));if(sk){C.skW[K]=C.week;carApplySkills();}carSave();e.classList.add('on');zConta(e.querySelector('b'),Math.round(a),Math.round(T[K]),260);e.querySelector('u').style.width=T[K]+'%';za(e,[{transform:'none'},{transform:'scale(1.12)',offset:.35},{transform:'none'}],{duration:320});for(let z=0;z<4;z++)zTin(z*3,z*.05);zVib(20);setTimeout(()=>sk?scelte(sk-1,rel):scelte(0,rel-1),ZCALM?0:620);};});};
  $('.bk').onclick=()=>{if(busy)return;zTock(-3,.2);chiudi();};
  if(!(ZSNI in NRG))ZSNI=0;tiles();mostra();bott();fit();
  za(o,[{transform:'translateY(100%)'},{transform:'none'}],{duration:420,easing:EO});za(pi.querySelector('.ci'),[{transform:'translateY(-160%) rotate(-18deg)'},{transform:'translateY(6%) scale(1.12,.86)',offset:.55},{transform:'translateY(-4%) scale(.96,1.07)',offset:.78},{transform:'none'}],{delay:240,duration:620,easing:'ease-in'});za(pi.querySelector('.om'),[{transform:'translateX(-50%) scale(.2)',opacity:0},{transform:'translateX(-50%)',opacity:1}],{delay:240,duration:340});zTonf(.4,.58);
  [...sc.children].forEach((e,k)=>{zPop(e,360+k*70,{s:.4,y:26});zTock(k*3,.16,.4+k*.07);});}
"""+b[j:]
# ---- scelta della carriera: le maglie stese sul filo ----
i=b.index("function showCareerMenu(){");j=b.index("let CPF={fem:0,hard:0};",i)
b=b[:i]+r"""function zPanno(c,w,h,s,k){const d=Math.min(3,window.devicePixelRatio||1),ok=s&&s.club&&!s.fine;c.width=w*d;c.height=h*d;c.style.cssText='width:'+w+'px;height:'+h+'px';const g=c.getContext('2d');g.scale(d,d);const m=w*.98,x=(w-m)/2,y=12,K=ok?kitOf(carTeam(s.club),null):{shirt:'#f7f3e3',shorts:'#e2d8bd'};
  g.save();g.globalAlpha=.16;g.translate(5,7);zDivisa(g,x,y,m,{shirt:'#0c2442',shorts:'#0c2442'});g.restore();zDivisa(g,x,y,m,K);
  if(!ok){const X=w/2,Y=y+m*.53,R=m*.15;g.fillStyle='#d65f39';g.beginPath();g.arc(X,Y,R,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=R*.24;g.lineCap='round';g.beginPath();g.moveTo(X-R*.45,Y);g.lineTo(X+R*.45,Y);g.moveTo(X,Y-R*.45);g.lineTo(X,Y+R*.45);g.stroke();}
  // mollette
  for(const u of [.3,.7]){const X=x+m*u;g.fillStyle='#8f5f35';rrPath(g,X-3.5,1,8,25,3);g.fill();g.fillStyle='#d9a566';rrPath(g,X-4.5,0,8,25,3);g.fill();g.fillStyle='#8f5f35';g.fillRect(X-4.5,11,8,2.4);}
  // cartellino
  const ty=y+m*.86,th=h-ty-6;g.textAlign='center';g.textBaseline='middle';const F=(t,Y,f,fa,co,we)=>{g.fillStyle=co;do{g.font=(we||400)+' '+f+'px '+fa;f-=.5;}while(g.measureText(t).width>w-16&&f>8);g.fillText(t,w/2,Y);};
  g.fillStyle='rgba(12,36,66,.2)';rrPath(g,3,ty+4,w-4,th,11);g.fill();g.fillStyle='#0f3d25';rrPath(g,1,ty,w-2,th,11);g.fill();g.strokeStyle='#f7f3e3';g.lineWidth=2;g.stroke();
  if(ok){const nm=[(s.first||'').trim(),(s.last||'').trim()].filter(Boolean),u=nm.length>1?.2:.27,a=ty+th*.17;if(nm.length>1){F(nm[0],ty+th*.155,th*.155,CFONT,'#f7f3e3',600);F(nm[1].toUpperCase(),ty+th*.355,th*.24,AFONT,'#fff');}else F((nm[0]||'').toUpperCase(),ty+th*.27,th*.27,AFONT,'#fff');
    g.fillStyle='rgba(255,255,255,.18)';g.fillRect(12,ty+th*.5,w-24,1.5);F(zTitleCase(s.club),ty+th*.625,th*.165,CFONT,'#ffd65a',700);F((s.cat||'Terza Categoria'),ty+th*.79,th*.14,CFONT,'#fff',600);F('Anno '+s.year,ty+th*.92,th*.125,CFONT,'rgba(255,255,255,.75)',600);}
  else{F('NUOVA',ty+th*.36,th*.25,AFONT,'#fff');F('CARRIERA',ty+th*.65,th*.25,AFONT,'#fff');}}
function showCareerMenu(){let N=UI.querySelector('.zmbtns'),subito=false;if(!N){ZST0=ZMSC||0;showModePicker();N=UI.querySelector('.zmbtns');subito=true;}if(!N||N.dataset.x)return;N.dataset.x=1;N.style.pointerEvents='none';ZBG=1;st='hub';
  const S=[1,2,3].map(carLoad),Bt=[...N.children],W_=Math.min(stage.clientWidth,480),lib=()=>stage.clientHeight-N.getBoundingClientRect().top+stage.getBoundingClientRect().top;
  const go=()=>{const top=N.offsetTop,av=N.parentNode.clientHeight-top;for(const x of Bt)x.getAnimations().forEach(a=>a.cancel());N.style.display='none';const D=document.createElement('section');D.className='zfil';D.setAttribute('aria-label','Carriera');
    let w=Math.min(176,(W_-40)/3);const hB=54+14+18,mx=Math.max(170,av-hB-48);let h=w*1.62+22;if(h>mx){w=Math.max(84,(mx-22)/1.62);h=w*1.62+22;}w=Math.round(w);h=Math.round(h);const sag=16,H_=h+sag+42,y=u=>8+4*sag*u*(1-u),ss=stage.clientWidth;
    D.innerHTML='<div class="fz" style="height:'+H_+'px;width:'+ss+'px"><svg class="fu" viewBox="0 0 '+ss+' 40" width="'+ss+'" height="40" aria-hidden="true"><path d="M-6 12Q'+ss/2+' '+(12+sag*2)+' '+(ss+6)+' 12" fill="none" stroke="#0c2442" stroke-opacity=".22" stroke-width="3" transform="translate(2 4)"/><path d="M-6 12Q'+ss/2+' '+(12+sag*2)+' '+(ss+6)+' 12" fill="none" stroke="#f7f3e3" stroke-width="4"/><path d="M-6 12Q'+ss/2+' '+(12+sag*2)+' '+(ss+6)+' 12" fill="none" stroke="#c9b58d" stroke-width="4" stroke-dasharray="3 6"/></svg>'
      +S.map((s,i)=>{const ok=s&&s.club&&!s.fine,gp=(ss-3*w)/4>14?14:(ss-3*w)/4,x=ss/2+(i-1)*(w+gp)-w/2,u=(x+w/2)/ss;return '<div class="pa" style="left:'+x.toFixed(1)+'px;top:'+(12+4*sag*.5*2*u*(1-u)-9).toFixed(1)+'px;width:'+w+'px;height:'+h+'px"><div class="do"><button data-sl="'+(i+1)+'" aria-label="'+(ok?esc((s.first+' '+(s.last||'')).trim())+', '+cpNm(s.club):'Nuova carriera')+'"><canvas></canvas></button>'+(ok?'<button class="dl" data-dl="'+(i+1)+'" aria-label="Elimina"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>':'')+'</div></div>';}).join('')+'</div><button class="zi-b" id="zBack">'+ZI.back+'<span>Indietro</span></button>';
    N.after(D);const P=[...D.querySelectorAll('.pa')],dis=()=>P.forEach((p,i)=>zPanno(p.querySelector('canvas'),w,h,S[i],i));dis();if(document.fonts&&document.fonts.status!=='loaded')document.fonts.ready.then(dis);
    const fu=D.querySelector('.fu'),onda=(k,d)=>za(fu,[{transform:'none'},{transform:'scaleY('+(1+.5*k)+')',offset:.16},{transform:'scaleY('+(1-.35*k)+')',offset:.36},{transform:'scaleY('+(1+.2*k)+')',offset:.6},{transform:'none'}],{delay:d||0,duration:620,fill:'none'});
    // il filo si tende, le maglie ci scorrono sopra una dopo l'altra e si fermano dondolando
    fu.style.transformOrigin='0 12px';za(fu,[{transform:'scaleX(0)'},{transform:'none'}],{duration:240,easing:'cubic-bezier(.3,0,.2,1)'});zNota(240,900,.2,.06,'triangle');
    P.forEach((p,i)=>{const d=170+(2-i)*170,o=p.firstChild,L=-(p.offsetLeft+w+30);za(p,[{transform:'translateX('+L+'px)',easing:'cubic-bezier(.2,.75,.3,1)'},{transform:'none'}],{delay:d,duration:520});za(o,[{transform:'rotate(0)'},{transform:'rotate(17deg)',offset:.18},{transform:'rotate(-12deg)',offset:.42},{transform:'rotate(7.5deg)',offset:.6},{transform:'rotate(-4.2deg)',offset:.76},{transform:'rotate(2.4deg)',offset:.9},{transform:'none'}],{delay:d,duration:1500,easing:'ease-in-out'});zTock(9-i*4,.24,(d+400)/1000);zTonf(.16,(d+420)/1000);onda(.7,d+400);
      if(!ZCALM)setTimeout(()=>{if(o.isConnected&&o.animate)o.animate([{transform:'rotate(-1.3deg)'},{transform:'rotate(1.3deg)'}],{duration:2300+i*370,direction:'alternate',iterations:Infinity,easing:'ease-in-out',delay:-1150-i*185});},d+1500);});
    za(D.querySelector('#zBack'),[{opacity:0,transform:'translateY(30px)'},{opacity:1,transform:'none'}],{delay:420,duration:380});
    let pr=false;const via=(k,fn)=>{if(pr)return;pr=true;D.style.pointerEvents='none';P.forEach((p,i)=>{const o=p.firstChild;if(i===k){za(o,[{transform:'none'},{transform:'translateY(9px) scale(1.04,1.06)',offset:.3,easing:'cubic-bezier(.4,0,.2,1)'},{transform:'translateY(-14px) scale(1.12) rotate(-3deg)',offset:.62},{transform:'translateY(-6px) scale(1.09)'}],{duration:400,fill:'forwards'});o.style.zIndex=3;p.style.zIndex=3;}else za(p,[{transform:'none',opacity:1},{transform:'translateX('+(i<k?-1:1)*stage.clientWidth+'px) rotate('+(i<k?-14:14)+'deg)',opacity:1}],{delay:90,duration:320,easing:'cubic-bezier(.5,0,.8,.3)',fill:'forwards'});});onda(1,120);zTock(2,.26);zTock(9,.24,.12);zTonf(.4,.13);zVib([10,40,18]);setTimeout(fn,ZCALM?0:430);};
    const open=n=>{CSL=n;ZVIS={};const s=S[n-1];if(s&&s.club&&!s.fine){CAR=s;ZE0=ZC0=null;carHome();}else carProfile();};
    for(const e of D.querySelectorAll('[data-sl]'))e.onclick=()=>via(+e.dataset.sl-1,()=>open(+e.dataset.sl));
    for(const e of D.querySelectorAll('[data-dl]'))e.onclick=()=>askUI('Eliminare la carriera?','Non si può recuperare.','Elimina',()=>{carDel(+e.dataset.dl);showCareerMenu();},showCareerMenu);
    D.querySelector('#zBack').onclick=()=>{if(pr)return;pr=true;SND.tasto(0);D.style.pointerEvents='none';P.forEach((p,i)=>za(p,[{transform:'none'},{transform:'translateX('+(stage.clientWidth+40)+'px) rotate(10deg)'}],{delay:(2-i)*50,duration:300,easing:'cubic-bezier(.5,0,.8,.3)',fill:'forwards'}));za(fu,[{opacity:1},{opacity:0}],{delay:220,duration:160,fill:'forwards'});za(D.lastChild,[{opacity:1},{opacity:0}],{duration:200,fill:'forwards'});
      setTimeout(()=>{D.remove();N.style.display='';Bt.forEach((b,i)=>{b.getAnimations().forEach(a=>a.cancel());za(b,[{opacity:0,transform:'translateX(-70px) scale(.96)'},{opacity:1,transform:'translateX(5px)',offset:.7},{opacity:1,transform:'none'}],{delay:i*60,duration:380,easing:EO});});N.style.pointerEvents='';delete N.dataset.x;},ZCALM?0:400);};};
  if(subito){go();return;}Bt.forEach((b,i)=>za(b,[{opacity:1,transform:'none'},{opacity:0,transform:'translateX(-70px) scale(.94)'}],{delay:i*45,duration:220,easing:EI,fill:'forwards'}));setTimeout(go,ZCALM?0:300);}
"""+b[j:]
r("#ui .hxch .cap{","""#ui .zatt>*{visibility:hidden}#ui .z0 .zqp img{transition:none!important}
#ui .zrk .br i.n{left:0;width:0;opacity:0;border-radius:0 10px 10px 0;background:#fff3bd;transition:width .12s ease-out,opacity .22s}#ui .zmo img{display:block;width:26px;height:26px}#ui .zrk .br{overflow:hidden}
#ui .zfil{align-self:stretch;width:100%;display:flex;flex-direction:column;align-items:center;margin-top:clamp(14px,3vh,34px)}#ui .zfil .fz{position:relative;flex:none;max-width:none}#ui .zfil .fu{position:absolute;left:0;top:0;overflow:visible}#ui .zfil .pa{position:absolute}#ui .zfil .do{position:relative;width:100%;height:100%;transform-origin:50% 8px;will-change:transform}#ui .zfil .do>button{all:unset;display:block;position:absolute;inset:0;pointer-events:auto;cursor:pointer;-webkit-tap-highlight-color:transparent}#ui .zfil canvas{display:block}#ui .zfil .do>.dl{inset:auto;left:calc(50% - 22px);bottom:-27px;width:44px;height:44px;display:grid;place-items:center;color:#fff}#ui .zfil .dl svg{width:13px;height:13px;padding:6px;border-radius:50%;background:#d65f39;border:2px solid #f7f3e3;box-sizing:content-box}#ui .zfil .zi-b{width:min(calc(100% - 40px),340px);flex:none}
.zpz{position:absolute;inset:0;z-index:40;display:flex;flex-direction:column;overflow:hidden;background:#0f3d25;color:#fff;font-family:var(--B);touch-action:manipulation;user-select:none;-webkit-user-select:none;--green:#7fe08a;--gold:#ffd65a;--red:#e0523f;--T:Anton,"Barlow Condensed",sans-serif;--B:"Barlow Condensed","Arial Narrow",system-ui,sans-serif}
.zpz button{all:unset;box-sizing:border-box;cursor:pointer;-webkit-tap-highlight-color:transparent}.zpz .ta{flex:1 1 0;min-height:0;display:flex;flex-direction:column;background:radial-gradient(120% 90% at 50% 38%,#fffaf0,#f3e6c8 78%);color:#0c2442;border-radius:0 0 50% 50%/0 0 34px 34px;padding:max(12px,env(safe-area-inset-top)) 16px 20px;box-shadow:0 6px 0 #d65f39,0 12px 0 rgba(4,20,11,.28);z-index:1}
.zpz .tp{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;flex:none}.zpz .bk{width:44px;height:44px;border-radius:50%;background:#0f3d25;display:grid;place-items:center;color:#fff}.zpz .bk svg{width:20px;height:20px}.zpz .bk:active{transform:scale(.92)}.zpz h1{margin:0;font:400 30px/1.1 var(--T);text-transform:uppercase}.zpz .mo{justify-self:end;display:inline-flex;align-items:center;gap:6px;background:#0f3d25;color:#ffd65a;border-radius:22px;padding:6px 14px 6px 8px}.zpz .mo svg{width:28px;height:28px}.zpz .mo b{font:400 26px/1 var(--T)}
.zpz .pi{position:relative;flex:1 1 0;min-height:60px;touch-action:none;display:grid;place-items:center}.zpz .om{position:absolute;left:50%;bottom:4%;width:min(210px,56vw);height:34px;transform:translateX(-50%);background:radial-gradient(50% 50% at 50% 50%,rgba(74,46,18,.42),rgba(74,46,18,.2) 45%,rgba(74,46,18,0) 100%)}.zpz .ci{position:absolute;inset:6px 0 8%;display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);justify-items:center}.zpz .ci>*{width:100%!important;height:100%!important;min-height:0;max-width:min(230px,62vw);object-fit:contain;object-position:50% 100%}
.zpz .nm{flex:none;text-align:center}.zpz h2{margin:2px 0 6px;font:400 clamp(21px,3.7vh,29px)/1.12 var(--T);text-transform:uppercase;text-wrap:balance}.zpz .es{display:flex;justify-content:center;flex-wrap:wrap;gap:6px 8px;min-height:40px}.zpz .ef{display:inline-flex;align-items:center;gap:5px;background:#fff;border-radius:22px;padding:3px 13px 3px 6px;box-shadow:0 2px 0 rgba(12,36,66,.14)}.zpz .ef img,.zpz .ef svg{width:32px!important;height:32px!important;object-fit:contain}.zpz .ef b{font:400 20px/1 var(--T);color:#d65f39}.zpz .ef small{font:600 15.5px/1.1 var(--B)}.zpz .ef.gr{background:#d65f39;padding:7px 20px}.zpz .ef.gr b{color:#fff;font-size:24px}
.zpz .sc{flex:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:7px;padding:26px 12px 8px}.zpz .sc>button{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;padding:7px 2px 7px;border-radius:16px;background:#24603d;box-shadow:inset 0 -4px 0 rgba(0,0,0,.16);transition:transform .2s cubic-bezier(.3,1.6,.5,1),background .15s}.zpz .sc>button.on{background:#f7f3e3;color:#0c2442;transform:translateY(-7px)}.zpz .sc>button:active{transform:scale(.94)}.zpz .fo{position:relative;display:grid;place-items:center;width:100%;height:clamp(42px,7.4vh,58px)}.zpz .fo::before{content:"";position:absolute;left:18%;right:18%;bottom:0;height:9px;background:radial-gradient(50% 50% at 50% 50%,rgba(4,20,11,.55),rgba(4,20,11,0))}.zpz .fo>*{position:relative;width:auto!important;height:100%!important;max-width:92%;object-fit:contain}.zpz .pr{display:inline-flex;align-items:center;gap:4px;font:400 18px/1 var(--T)}.zpz .pr svg{width:17px;height:17px}.zpz .no .fo,.zpz .no .pr{opacity:.45}.zpz .sc em{position:absolute;right:-3px;top:-7px;min-width:24px;height:24px;box-sizing:border-box;padding:0 5px;border-radius:12px;background:#d65f39;color:#fff;font:400 15px/24px var(--T);text-align:center;font-style:normal}
.zpz .sc.sl{grid-template-columns:repeat(6,minmax(0,1fr))}.zpz .sl>button{grid-column:span 2}.zpz .sl>button:nth-child(4):nth-last-child(2){grid-column:2/span 2}.zpz .sl>button:nth-child(4):last-child{grid-column:3/span 2}.zpz .sl>button{padding:9px 8px 10px}.zpz .sl small{font:600 15px/1.1 var(--B);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.zpz .sl b{font:400 24px/1.05 var(--T)}.zpz .sl i{width:84%;height:6px;border-radius:3px;background:rgba(4,20,11,.35);overflow:hidden}.zpz .sl u{display:block;height:100%;border-radius:3px;background:#ffd65a;transition:width .3s}
.zpz .gi{flex:none;padding:4px 16px max(16px,env(safe-area-inset-bottom))}.zpz .eb{display:grid;grid-template-columns:32px 1fr;align-items:center;gap:8px;padding:4px 0 10px}.zpz .eb>img{width:34px;height:34px}.zpz .br{height:18px;border-radius:9px;background:rgba(4,20,11,.5);overflow:hidden;box-shadow:inset 0 2px 0 rgba(0,0,0,.25)}.zpz .br i{display:block;height:100%;border-radius:9px;box-shadow:inset 0 -5px 0 rgba(0,0,0,.13);transition:width .55s cubic-bezier(.3,1.3,.5,1),background .3s}
.zpz .cta{display:grid;gap:10px;grid-template-columns:1fr;min-height:60px}.zpz .cta.due{grid-template-columns:1fr 1.5fr}.zpz .cta.sp{grid-template-columns:1fr auto}.zpz .cta.due.sp{grid-template-columns:1fr 1.3fr auto}.zpz .cta .zbt{display:flex;align-items:center;justify-content:center;gap:10px;min-height:60px;padding:6px 12px 11px;border-radius:18px;background:#d65f39;color:#fff;box-shadow:inset 0 -6px 0 #a9431f,0 6px 14px -8px rgba(0,0,0,.6)}.zpz .cta .zbt:active{transform:translateY(3px) scale(.985)}.zpz .cta .zbt b{font:400 24px/1 var(--T);text-transform:uppercase}.zpz .cta .zbt span{display:inline-flex;align-items:center;gap:5px;font:400 24px/1 var(--T);color:#ffd65a}.zpz .cta .zbt svg{width:24px;height:24px}.zpz .cta .pc{background:#24603d;box-shadow:inset 0 -6px 0 #17452b;flex-direction:column;gap:3px}.zpz .cta .pc b{font-size:17px}.zpz .cta .pc span{font-size:17px}.zpz .cta .pc svg{width:17px;height:17px}.zpz .cta .zbt[disabled]{background:#2b5a41;box-shadow:inset 0 -6px 0 #1d4630;opacity:.7}.zpz .cta .zoro{background:#2f7fd6;box-shadow:inset 0 -6px 0 #1f5a9d;padding:4px 12px 9px;gap:2px}.zpz .cta .zoro img{width:38px;height:38px;object-fit:contain}.zpz .cta .zoro .fr{width:26px;height:26px}
.zpz .mz{position:absolute;left:0;top:0;z-index:5;pointer-events:none}.zpz .mz svg{display:block;width:26px;height:26px}.zpz .bc{border-radius:40%}.zpz .gd{inset:0 0 4%}
#ui .hxch .cap{""")
# ---- fine partita: risultati e classifica ----
i=b.index("  if(ZCT===0)h='<div class=\"zc tight\"><table");j=b.index("  else if(ZCT===1){const J=",i);_t=b[i:j];assert _t.startswith("  if(ZCT===0)h=")
b=b[:i]+"  if(ZCT===0)h=zClassi(C);\n"+b[j:]
r("function carTable(){st='hub';","function zClassi(C){const T=carTableRows(),n=T.length,u=LUP(C.cat),d=LDN(C.cat),po=u>1;return "+_t[len("  if(ZCT===0)h="):].strip()+"}\nfunction carTable(){st='hub';")
i=b.index("function cpRisultati(r,nx){");j=b.index("const cpBack=()=>carRels();",i)
b=b[:i]+r"""function cpRisultati(r,nx,k,da){st='hub';k=k||0;const C=CAR;frame(zHead(k?'Classifica':'Risultati',C.cat+' · giornata '+(r+1),null)+'<div class="ztb two zrcl">'+['Risultati','Classifica'].map((t,i)=>'<button data-rc="'+i+'"'+(i===k?' class="on"':'')+'>'+t+'</button>').join('')+'</div>'+(k?zClassi(C):'<div class="zc tight">'+C.fx[r].games.map(g=>cpG(g,C.club)).join('')+'</div>')+zBtn('bk','Continua','',true));zOn('bk',nx);
  for(const e of UI.querySelectorAll('[data-rc]'))e.onclick=()=>{const v=+e.dataset.rc;if(v===k)return;zTock(v*5,.24);zVib(8);cpRisultati(r,nx,v,1);};
  if(da){const s=UI.querySelector('.zsheet');for(const a of s.getAnimations({subtree:true}))a.finish();for(const g of UI.querySelectorAll('.zghost'))g.remove();}
  const L=[...UI.querySelectorAll(k?'.zt tr':'.zsheet .zc.tight>*')];L.slice(0,18).forEach((e,i)=>{za(e,[{opacity:0,transform:'translateX('+(k?36:-36)+'px)'},{opacity:1,transform:'translateX('+(k?-4:4)+'px)',offset:.65},{opacity:1,transform:'none'}],{delay:(da?0:300)+i*26,duration:300});});if(k){const m=UI.querySelector('.zt .me'),z=m&&m.closest('.zbd');if(z)z.scrollTop=Math.max(0,m.offsetTop-z.clientHeight/2);}}
"""+b[j:]
b=re.sub(r"#ui \.up(?=[ {,.>])","#ui .zsv .up",b)
r("#ui .zatt>*{visibility:hidden}","#ui .zatt>*{visibility:hidden}#ui .zt td:first-child,#ui .zt th:first-child{width:34px}#ui .zt td:nth-child(2){overflow-wrap:anywhere}")
# ---- secondo tempo: si mangia Snack in un boccone, torna in mezzo, un attimo di attesa e si gioca ----
i=b.index("  const sk_=cpHtSk(),u=S_.hx?");j=b.index("fn(0);ctx.fillStyle='rgba(6,24,14,.34)'",i)
b=b[:i]+r"""  const X0=Lo.cbtn.x+Lo.cbtn.w/2-Lo.cx,eo=x=>1-Math.pow(1-zCl(x,0,1),3),ss=x=>{x=zCl(x,0,1);return x*x*(3-2*x);},el=(a,k,w)=>u<a?0:Math.exp(-k*(u-a))*Math.cos(w*(u-a));
  // .0-.2 prende la rincorsa e apre la bocca, .2-.46 si butta sullo snack, .46 morso, .5-.8 mastica, .8-1.2 rotola in mezzo, 1.2 scende il risultato, 2.0 si gioca
  const D_=2*(q+9),mo=!sk_||u<0?0:u<.2?.55*eo(u/.2):u<.38?.55+.55*ss((u-.2)/.18):u<.46?1.1*(1-Math.pow((u-.38)/.08,2)):u<.8?.17*Math.abs(Math.sin((u-.46)*18.5)):0;
  const dx=u<0||!sk_?0:u<.2?q*.3*eo(u/.2):u<.46?q*.3-(q*.3+D_*.7)*Math.pow((u-.2)/.26,1.7):u<.8?-D_*.7:-D_*.7+(D_*.7-X0)*(1-Math.exp(-9*(u-.8))*Math.cos(9*(u-.8))),
    sx=u<0?1:1+(sk_?.2*el(.46,9,24):0)+(u<.2?-.07*eo(u/.2):0)+.12*el(1.36,9,24),sg_=u<0?1:u<.46?1+.24*ss((u-.12)/.26):u<.8?1.24-.1*ss((u-.46)/.3):1.14+(Lo.R*.8/q-1.14)*ss((u-.8)/.3);
  if(u>=.17&&S_.hk<1&&sk_){S_.hk=1;zNota(190,430,.24,.13,'triangle');}
  if(u>=.45&&S_.hk<2){S_.hk=2;if(sk_){zCrok(1);zCrok(.7,.05);zTonf(.95);zVib([45,30,25]);const x=Lo.cx+X0+dx-q*.5,y=Lo.cy;for(let k=0;k<30;k++){const g=Math.PI*(.62+Math.random()*.76),v=170+Math.random()*430;S_.hb.push([x,y+Math.random()*q*.6-q*.3,Math.cos(g)*v*(k%5?1:-.7),Math.sin(g)*v*.9-90,3+Math.random()*q*.12,['#d9a04e','#f7f3e3','#6fa04f','#c8452f','#0f3d25'][k%5],Math.random()*6,Math.random()*16-8]);}zCrok(.35,.17);zCrok(.25,.31);}}
  if(u>=1.36&&S_.hk<3){S_.hk=3;zTonf(.55);zTock(4,.22,.02);zVib(18);}
  if(u>=(ZCALM?0:2.02)){S_.hx=0;S_.hb=[];S_.ht0=null;MATCH.halftime=false;sfx('fischio');addLine('Inizia il secondo tempo','n',45);return;}
  const disco=(b,col,d,fn)=>{const ar=b===Lo.cbtn;
    if(ar&&u>=0){const x=b.x+b.w/2+dx,y=b.y+b.w/2,P=o=>{ctx.beginPath();if(mo>.01){ctx.moveTo(q*.16,o);ctx.arc(0,o,q,Math.PI+mo,Math.PI*3-mo);}else ctx.arc(0,o,q,0,7);ctx.closePath();};ctx.save();ctx.translate(x,y);ctx.scale(sx*sg_,sg_/sx);ctx.lineJoin='round';ctx.fillStyle='rgba(6,24,14,.34)';P(7);ctx.fill();ctx.fillStyle=col;P(0);ctx.fill();ctx.save();ctx.clip();ctx.fillStyle='rgba(0,0,0,.18)';ctx.beginPath();ctx.rect(-q-2,-q-2,2*q+4,2*q+4);ctx.arc(0,-q*.075,q,0,6.2832);ctx.fill('evenodd');ctx.restore();const a=1-zCl(u/.13,0,1);if(a>0){ctx.globalAlpha=a;fn(1);ctx.globalAlpha=1;}ctx.restore();return;}
    const x=b.x+b.w/2,y=b.y+b.w/2,sg=x<W/2-4?-1:x>W/2+4?1:0,tt=Math.max(0,t-.1),o=ZCALM||u>=0?0:Math.exp(-6.2*tt)*Math.cos(10.5*tt),sq=ZCALM||u>=0?0:Math.exp(-5.5*Math.max(0,tt-.15))*Math.sin(Math.max(0,tt-.15)*19)*.11;if(!ZCALM&&t<.1)return;if(!S_.htk&&tt>.15){S_.htk=1;zTonf(.6);zTock(7,.2,.02);zVib(35);}ctx.save();ctx.translate(x+(sg?sg*W*.62*o:0),y-(sg?0:H*.5*o));ctx.globalAlpha=1;ctx.scale(1-sq,1+sq);if(u>=0){if(u>=.45){ctx.restore();return;}const k=ss((u-.3)/.15),tr=u<.3?Math.sin(u*70)*q*.02*zCl(u*6,0,1):0;ctx.translate(tr+k*q*.42,0);ctx.scale(1-.5*k,1-.5*k);}"""+b[j:]
r("  // il risultato sale tra gli stemmi\n  {","  const sk_=cpHtSk(),u=S_.hx?(ZCALM?9:(n-S_.hx)/1000+(sk_?0:.8)):-1;\n  // il risultato sale tra gli stemmi\n  const RS_=()=>{const k=zCl((u-1.16)/.2,0,1),kk=k*k,y0=Lo.ty-4,y=y0+(Lo.cy-Lo.R*.02-y0)*kk,f=Math.min(W*.125,50),F=f+(Lo.R*.6-f)*kk;ctx.textAlign='center';ctx.textBaseline='middle';ctx.save();ctx.translate(W/2,y);const e=u>1.36?.2*Math.exp(-9*(u-1.36))*Math.cos(24*(u-1.36)):0;ctx.scale(1+e,1-e);ctx.fillStyle='#fff';zFitText(sL+' - '+sR,Lo.R*1.6,Math.round(F),'400',AFONT);ctx.fillText(sL+' - '+sR,0,0);ctx.restore();};\n  if(u<1.16){")
i=b.index("  disco(Lo.cbtn,'#d65f39',.12,");j=b.index("  if(!cpHtSk())return;const no=",i)
b=b[:i]+"  const A_=()=>"+b[i:j].strip()+"\n  if(u<0)A_();\n"+b[j:]
r("  if(!cpHtSk())return;const no=","  if(!cpHtSk()){if(u>=0){A_();if(u>=1.16)RS_();}return;}const no=")
r("  if(u>=0){for(const p of S_.hb||[]){const a=u-.36,l=zCl(1-a/.6,0,1);if(a<0)continue;","  if(u>=0){A_();if(u>=1.16)RS_();for(const p of S_.hb||[]){const a=u-.45,l=zCl(1-a/.65,0,1);if(a<0||l<=0)continue;")
# ---- capriola liscia: niente ingrandimenti che finiscono sul colpo, ogni pezzo resta al suo posto finche' l'omino non e' atterrato ----
i=b.index("      za(zLg,[{scale:'1'},{scale:'1.03'}],{delay:bt(3.2)");j=b.index("      // la frase sale da sotto, ancora sul fondo neutro",i)
b=b[:i]+"""      za(zLg,[{translate:'0 0',rotate:'0deg'},{translate:'7px -6px',rotate:'.5deg'},{translate:'-6px 6px',rotate:'-.4deg'},{translate:'3px -1px',rotate:'.1deg'},{translate:'0 0',rotate:'0deg'}],{delay:H,duration:340,easing:'ease-out',fill:'none'});
"""+b[j:]
r("  zManRun(h,!!full);\n","  if(!ZCALM){const W_=[zLg,...zLg.children];W_.forEach(x=>x.style.willChange='transform,opacity');setTimeout(()=>{W_.forEach(x=>x.style.willChange='');if(ZMC)ZMC.style.willChange='';},h+2500);}\n  zManRun(h,!!full);if(ZMC&&!ZCALM)ZMC.style.willChange='transform';\n")
# ---- morso: piu' svelto, senza molliche, con un "gnam" da fumetto ----
r("(n-S_.hx)/1000+(sk_?0:.8)","(n-S_.hx)/1000*1.75+(sk_?0:.8)")
i=b.index("if(sk_){zCrok(1);zCrok(.7,.05);");j=b.index("zCrok(.35,.17);zCrok(.25,.31);}}",i)
b=b[:i]+"if(sk_)zVib([45,30,25]);}"+b[j+len("zCrok(.35,.17);zCrok(.25,.31);}}"):]
r("S_.hk=1;zNota(190,430,.24,.13,'triangle');}","S_.hk=1;zGnam(1);}")
r("const zCrok=(v,t)=>{","""// "gnam": una vocina buffa, gn-a-m, e lo schiocco della bocca che si chiude (dura .34, si chiude a .17)
const zGnam=(v,t)=>{try{const A=SND.ctx;if(!A||A.state!=='running')return;const n=A.currentTime+(t||0),o=A.createOscillator(),o2=A.createOscillator(),lf=A.createOscillator(),lg=A.createGain(),m=A.createGain(),out=A.createGain();o.type='sawtooth';o2.type='square';
  for(const [x,k] of [[o,1],[o2,1.006]]){const f=x.frequency;f.setValueAtTime(215*k,n);f.exponentialRampToValueAtTime(400*k,n+.1);f.exponentialRampToValueAtTime(330*k,n+.17);f.exponentialRampToValueAtTime(170*k,n+.33);}
  lf.frequency.value=31;lg.gain.value=9;lf.connect(lg);lg.connect(o.frequency);lg.connect(o2.frequency);const g2=A.createGain();g2.gain.value=.35;o.connect(m);o2.connect(g2);g2.connect(m);
  // tre risonanze che si spostano come una bocca: chiusa nel naso, spalancata, chiusa
  for(const [a,b_,c,q,g] of [[270,900,250,5,1],[2100,1350,900,8,.75],[2900,2650,2300,9,.3]]){const f=A.createBiquadFilter(),w=A.createGain();f.type='bandpass';f.Q.value=q;f.frequency.setValueAtTime(a,n);f.frequency.setValueAtTime(a,n+.035);f.frequency.exponentialRampToValueAtTime(b_,n+.105);f.frequency.setValueAtTime(b_,n+.14);f.frequency.exponentialRampToValueAtTime(c,n+.185);w.gain.value=g;m.connect(f);f.connect(w);w.connect(out);}
  const G=out.gain,V=(v||1)*1.15;G.setValueAtTime(.0001,n);G.exponentialRampToValueAtTime(V*.42,n+.02);G.setValueAtTime(V*.42,n+.04);G.exponentialRampToValueAtTime(V,n+.09);G.setValueAtTime(V,n+.15);G.exponentialRampToValueAtTime(V*.4,n+.185);G.exponentialRampToValueAtTime(V*.34,n+.26);G.exponentialRampToValueAtTime(.0001,n+.35);out.connect(SND.efx);
  for(const x of [o,o2,lf]){x.start(n);x.stop(n+.37);}zNota(1150,240,.055,.34*(v||1),'sine',(t||0)+.172);zNota(210,80,.12,.4*(v||1),'sine',(t||0)+.172);}catch(e){}};
const zCrok=(v,t)=>{""")

# ===================== V143 =====================
import base64 as _b64,io as _io
from PIL import Image as _I
# ---- suoni scelti da Lorenzo: moneta e morso ----
_s=lambda f:_b64.b64encode(open('g102/'+f,'rb').read()).decode()
r("const zTin=(k,t)=>{","""const ZSUO={morso:'"""+_s('morso.mp3')+"""',moneta:'"""+_s('dolce4.mp3')+"""'},ZSUB={};
const zSuoP=n=>ZSUB[n]||(ZSUB[n]=new Promise((ok,no)=>{const s=atob(ZSUO[n]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const p=SND.ctx.decodeAudioData(u.buffer,b=>{ZSUB[n+'_']=b;ok(b);},no);if(p&&p.catch)p.catch(no);}).catch(()=>{ZSUB[n]=null;}));
const zSuo=(n,v,rt,t)=>{try{const A=SND.ctx;if(!A||A.state!=='running')return;const go=b=>{if(!b)return;const s=A.createBufferSource(),g=A.createGain();s.buffer=b;s.playbackRate.value=rt||1;g.gain.value=v;s.connect(g);g.connect(SND.efx);s.start(A.currentTime+(t||0));},b=ZSUB[n+'_'];if(b)go(b);else{const x=performance.now();zSuoP(n).then(b=>{if(performance.now()-x<160)go(b);});}}catch(e){}};
addEventListener('pointerup',function f(){setTimeout(()=>{if(SND.ctx&&SND.ctx.state==='running'){zSuoP('morso');zSuoP('moneta');removeEventListener('pointerup',f);}},400);});
const zTin=(k,t)=>zSuo('moneta',.42,Math.pow(2,Math.min(k||0,14)*.5/12),t),zTin0=(k,t)=>{""")
r("S_.hk=1;zGnam(1);}","S_.hk=1;}")
r("if(sk_)zVib([45,30,25]);}","if(sk_){zSuo('morso',1.25);zVib([45,30,25]);}}")
r("zCrok(.8);zTonf(.22);zVib(22);","zSuo('morso',.95,[1,1.09,.94,1.16][k]);zVib(22);")
r("'+'+5*f.rel,'Rapporti')","'+'+5*f.rel,'Rapporto')");r("(sk?'Abilità':'Rapporti')+'</h2>","(sk?'Abilità':'Rapporto')+'</h2>")
# ---- cibi nitidi e in rilievo ----
for _n in ['panino','pizza','gelato','piadina','cesto']:
    _q=_io.BytesIO();_I.open('cibo/%s_v.webp'%_n).resize((250,250),3).save(_q,'WEBP',quality=88,method=6)
    b,_k=re.subn(r'(["{, ]"?'+_n+r'"?: ?")data:image/webp;base64,[A-Za-z0-9+/=]+(")',lambda m:m.group(1)+'data:image/webp;base64,'+_b64.b64encode(_q.getvalue()).decode()+m.group(2),b,count=1);assert _k==1,_n
r("let ZSNI=0;\n","""let ZSNI=0;const ZCBI={},zCbIm=n=>ZCBI[n]||(ZCBI[n]=Promise.all(['cibo_'+n+'.webp','cibo_'+n+'_h.webp'].map(u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>ok(i));i.onerror=no;i.src=u;}))).catch(()=>{ZCBI[n]=null;return null;}));
// il cibo si muove piano come un oggetto vero: il rilievo sposta ogni punto e la luce gli scorre sopra
function zCibo3(o){const c=document.createElement('canvas');c.width=c.height=720;let gl=null,L={},ok=0,nm='',tx=0,ty=0,ax=0,ay=0,giu=null;const N=n=>NRG[n][4];
  try{gl=ZCALM?null:c.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false});}catch(e){}
  if(gl){try{const S=(t,x)=>{const s=gl.createShader(t);gl.shaderSource(s,x);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(s);return s;},p=gl.createProgram();
    gl.attachShader(p,S(gl.VERTEX_SHADER,'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'));
    gl.attachShader(p,S(gl.FRAGMENT_SHADER,'precision highp float;varying vec2 u;uniform sampler2D s,h;uniform vec2 t;float H(vec2 q){return texture2D(h,q).r;}void main(){vec2 p=u;for(int i=0;i<5;i++)p=u-t*(H(p)-.45)*.052;vec4 c=texture2D(s,p);float e=.0065;vec2 g=vec2(H(p+vec2(e,0.))-H(p-vec2(e,0.)),H(p+vec2(0.,e))-H(p-vec2(0.,e)));vec3 n=normalize(vec3(-g*3.4,1.));vec3 a=normalize(vec3(-.46,-.62,.64)),l=normalize(vec3(-.46-t.x*.75,-.62-t.y*.75,.64));float d=dot(n,l)-dot(n,a)-(l.z-a.z);float k=pow(max(dot(n,normalize(l+vec3(0.,0.,1.))),0.),30.)*.13;c.rgb=c.rgb*(1.+d*.5)+vec3(1.,.95,.84)*k*c.a;gl_FragColor=vec4(min(c.rgb,vec3(c.a)),c.a);}'));
    gl.linkProgram(p);gl.useProgram(p);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(gl.getAttribLocation(p,'p'));gl.vertexAttribPointer(gl.getAttribLocation(p,'p'),2,gl.FLOAT,false,0,0);L.t=gl.getUniformLocation(p,'t');gl.uniform1i(gl.getUniformLocation(p,'s'),0);gl.uniform1i(gl.getUniformLocation(p,'h'),1);gl.viewport(0,0,720,720);gl.clearColor(0,0,0,0);}catch(e){gl=null;}}
  const T={},tex=async i=>{const n=N(i);if(T[n])return T[n];const I=await zCbIm(n);if(!I||!gl)return null;return T[n]=I.map((im,k)=>{const x=gl.createTexture();gl.activeTexture(gl.TEXTURE0+k);gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,k===0);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);for(const [a,b] of [[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,a,b);return x;});};
  const dis=()=>{gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform2f(L.t,ax,ay);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);},giro=n=>{if(!o.isConnected){const x=gl.getExtension('WEBGL_lose_context');if(x)x.loseContext();return;}if(ok&&c.isConnected){const a=giu?1:0,bx=a?tx:Math.sin(n/1150)*.85,by=a?ty:Math.cos(n/1500)*.5;ax+=(bx-ax)*.09;ay+=(by-ay)*.09;dis();c.style.transform='perspective(700px) rotateY('+(ax*15).toFixed(2)+'deg) rotateX('+(-ay*10).toFixed(2)+'deg)';}requestAnimationFrame(giro);};
  if(gl)requestAnimationFrame(giro);
  o.addEventListener('pointermove',e=>{if(!giu)return;tx=Math.max(-1.6,Math.min(1.6,(e.clientX-giu[0])/70));ty=Math.max(-1.4,Math.min(1.4,(e.clientY-giu[1])/80));});for(const k of ['pointerup','pointercancel'])o.addEventListener(k,()=>giu=null);
  return {metti(ci,i){const n=N(i);nm=n;ci.innerHTML=zIco(n,240);if(!gl){zCbIm(n).then(I=>{if(I&&nm===n&&ci.isConnected&&ci.firstChild&&ci.firstChild.tagName==='IMG')ci.firstChild.src=I[0].src;});return;}
      tex(i).then(t=>{if(!t||nm!==n||!ci.isConnected)return;t.forEach((x,k)=>{gl.activeTexture(gl.TEXTURE0+k);gl.bindTexture(gl.TEXTURE_2D,x);});ok=1;dis();ci.replaceChildren(c);});},tocca(e){giu=[e.clientX,e.clientY];tx=ax;ty=ay;},via(){nm='';}};}
""")
r("pi.innerHTML='<i class=\"om\"></i><span class=\"ci\">'+zIco(n[4],240)+'</span>';","pi.innerHTML='<i class=\"om\"></i><span class=\"ci\"></span>';C3.metti(pi.querySelector('.ci'),ZSNI);")
r("const fit=()=>{const x=$('.gi');","const C3=zCibo3(o);NRG.forEach((n,i)=>setTimeout(()=>zCbIm(n[4]),i*40));const fit=()=>{const x=$('.gi');")
r("pi.addEventListener('pointerdown',e=>{sx=e.clientX;});","pi.addEventListener('pointerdown',e=>{sx=e.clientX;C3.tocca(e);});")
r("max-width:min(230px,62vw);object-fit:contain;object-position:50% 100%}","max-width:min(250px,66vw);object-fit:contain;object-position:50% 100%}.zpz .ci canvas{max-height:100%;will-change:transform}")

# ---- nazioni: classifica, colori, bandiere (circle-flags, licenza MIT) ----
_N=[l.split() for l in open('g102/nazioni.txt',encoding='utf8') if l.strip()]
_F={}
for _x in _N:
    _t=open('cf/package/flags/%s.svg'%_x[0],encoding='utf8').read();_m=re.search(r'<g mask="url\(#a\)">(.*)</g></svg>\s*$',_t,re.S);assert _m,_x[0];_F[_x[0]]=_m.group(1).replace('\n','')
_L='|'.join(','.join([x[0],x[1].replace('_',' '),x[2],x[3],x[4],x[5],x[6]]) for x in _N)
r("const XT={};const xt=","""// bandiere: circle-flags di HatScripts, licenza MIT
const ZBSV="""+json.dumps(_F,ensure_ascii=False,separators=(',',':'))+""",NAZ="""+json.dumps(_L,ensure_ascii=False)+""".split('|').map(s=>{const [c,n,a,b_,f,p,k]=s.split(',');return {c,n,shirt:'#'+a,shorts:'#'+b_,f,p:+p,k};}),NZM={},ZRAP=['it','ro','al','ma','cn'],ZNN=window.ZNN={};NAZ.forEach((n,i)=>{n.i=i+1;n.N=n.n.toUpperCase();NZM[n.c]=n;ZNN[n.N]=n;});
const ZBRL={},zBUrl=(c,q)=>{const k=c+(q?1:0);return ZBRL[k]||(ZBRL[k]='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="'+(q?512:96)+'" height="'+(q?512:96)+'" viewBox="0 0 512 512">'+(q?ZBSV[c]:'<mask id="a"><circle cx="256" cy="256" r="256" fill="#fff"/></mask><g mask="url(#a)">'+ZBSV[c]+'</g>')+'</svg>'));},ZBIM={},zBIm=c=>{if(!ZBIM[c]){const i=ZBIM[c]=new Image();i.src=zBUrl(c,1);}return ZBIM[c];},zBan=(c,px)=>'<img class="zbn" alt="" loading="lazy" decoding="async" width="'+px+'" height="'+px+'" src="'+zBUrl(c)+'">',zNaz=C=>NZM[C&&C.naz]||NZM.it,ZCNT={E:'Europeo',F:'Coppa d\\'Africa',S:'Coppa America',N:'Gold Cup',A:'Coppa d\\'Asia',O:'Coppa d\\'Oceania'};
const XT={};const xt=""")
r("function zTitleCase(s){","function zTitleCase(s){const z_=window.ZNN&&ZNN[s];if(z_)return z_.n;")
r("xt('ITALIA,1f5fb8,f2f2f2,51');","for(const n of NAZ)XT[n.N]={name:n.N,city:'',naz:n.c,shirt:n.shirt,shorts:n.shorts,socks:n.shirt,str:Math.round(28+(n.p-713)/1291*26),big:1,snow:.6};")
r("C.cups.push({id:'n',nm:C.year%2?'Europeo':'Mondiale',me:'ITALIA',pool:XNAZ.slice(),","const nz=zNaz(C),CN=C.year%2;C.cups.push({id:'n',nm:CN?ZCNT[nz.k]:'Mondiale',me:nz.N,pool:NAZ.filter(n=>n!==nz&&(!CN||n.k===nz.k)).slice(0,CN?16:32).map(n=>n.N),")
r("t==='Mondiale'||t==='Europeo'||/Campioni/.test(t)?'coppa3'","t==='Mondiale'||Object.values(ZCNT).includes(t)||/Campioni/.test(t)?'coppa3'")
r("['Maglia azzurra','Gioca con la Nazionale',","['In Nazionale','Gioca con la Nazionale',")
# stemma della nazionale: lo scudo con dentro la bandiera vera
r("function zCrest(g,x,y,r,t){const n=t.name||'',","""function zScudo(g,x,y,r,z,sc){const P=k=>{g.beginPath();g.moveTo(x-k*.86,y-k*.86);g.quadraticCurveTo(x-k*.4,y-k*.8,x,y-k*1.02);g.quadraticCurveTo(x+k*.4,y-k*.8,x+k*.86,y-k*.86);g.lineTo(x+k*.86,y+k*.12);g.quadraticCurveTo(x+k*.8,y+k*.8,x,y+k*1.14);g.quadraticCurveTo(x-k*.8,y+k*.8,x-k*.86,y+k*.12);g.closePath();},im=zBIm(z.c),N='#0c2442';
  g.save();P(r);g.fillStyle='#f7f3e3';g.fill();P(r*.91);g.fillStyle=N;g.fill();P(r*.83);g.clip();const h=sc?r*.68:0,y0=y-r*.86+h,H_=r*1.82-h;g.fillStyle=z.shirt;g.fillRect(x-r,y-r*1.1,2*r,2.4*r);if(im.complete&&im.naturalWidth){const s=Math.max(r*1.66,H_);g.drawImage(im,x-s/2,y0+(H_-s)/2,s,s);}
  if(sc){g.fillStyle=N;g.fillRect(x-r,y-r*1.1,2*r,r*.68);g.fillStyle='#f7f3e3';g.textAlign='center';g.textBaseline='middle';g.font='400 '+Math.round(r*.36)+'px Anton,"Arial Narrow",sans-serif';g.fillText(z.f,x,y-r*.6);}
  const q=g.createLinearGradient(x-r,0,x+r,0);q.addColorStop(0,'rgba(255,255,255,.16)');q.addColorStop(.5,'rgba(255,255,255,0)');q.addColorStop(1,'rgba(12,20,50,.2)');g.fillStyle=q;g.fillRect(x-r,y-r*1.1,2*r,2.4*r);g.restore();}
function zCrest(g,x,y,r,t){if(ZNN[t.name]){zScudo(g,x,y,r,ZNN[t.name],1);return;}const n=t.name||'',""")
# sigla sullo stemma: tre lettere quando ci sono, cosi' due squadre non hanno la stessa
r("const w=n.replace(/^(FC|AC|US|ASD|SS)\\s+/i,'').split(/\\s+/),s=(w.length>1?w[0][0]+w[1][0]:n.slice(0,3)).toUpperCase();","const w=n.replace(/^(FC|AC|US|ASD|SS)\\s+/i,'').split(/[\\s']+/).filter(Boolean),m1=/^(MONTE|CASTEL|PIEVE|SERRA)(?=..)/.exec(n),s=(w.length>1?w.slice(0,3).map(q=>q[0]).join(''):m1?n[0]+n.slice(m1[0].length,m1[0].length+2):n.slice(0,3)).toUpperCase();")
# ---- nuova carriera: sempre ragazzo, si sceglie la nazionalita' ----
r("let CPF={fem:0,hard:0};","let CPF={hard:0,naz:'it',f:'Leccamuffi',l:''};")
r("value=\"Leccamuffi\" maxlength=\"18\"><div class=\"zk\">Cognome</div><input class=\"zin\" id=\"pL\" placeholder=\"Facoltativo\" maxlength=\"18\" style=\"margin-bottom:14px\">'+seg('fem',['Ragazzo','Ragazza'])+'<div style=\"height:10px\"></div>'+seg(","value=\"'+esc(CPF.f)+'\" maxlength=\"18\"><div class=\"zk\">Cognome</div><input class=\"zin\" id=\"pL\" value=\"'+esc(CPF.l)+'\" placeholder=\"Facoltativo\" maxlength=\"18\"><div class=\"zk znk\">Nazionalità<b id=\"pNn\">'+NZM[CPF.naz].n+'</b></div><div class=\"znq\">'+zNzQ()+'</div>'+seg(")
r("zOn('zBack',showCareerMenu);zOn('pOk',()=>{const f=","const tieni=()=>{CPF.f=document.getElementById('pF').value;CPF.l=document.getElementById('pL').value;},qui=()=>{const q=UI.querySelector('.znq');q.innerHTML=zNzQ();document.getElementById('pNn').textContent=NZM[CPF.naz].n;lega();},lega=()=>{for(const e of UI.querySelectorAll('.znq [data-nz]'))e.onclick=()=>{const k=e.dataset.nz;if(k==='+'){tieni();zNzLista();return;}if(k===CPF.naz)return;CPF.naz=k;zTock(6,.2);zVib(8);qui();const n=UI.querySelector('.znq .on');za(n,[{transform:'scale(1)'},{transform:'scale(1.22,.84)',offset:.3},{transform:'scale(.95,1.08)',offset:.6},{transform:'none'}],{duration:320});};};lega();\n  zOn('zBack',showCareerMenu);zOn('pOk',()=>{const f=")
r("carNew(f,l);CAR.fem=CPF.fem;CAR.hard=CPF.hard;","carNew(f,l);CAR.fem=0;CAR.naz=CPF.naz;CAR.hard=CPF.hard;CPF.f='Leccamuffi';CPF.l='';")
r("function carProfile(){","""const zNzQ=()=>{const L=ZRAP.slice();if(!L.includes(CPF.naz))L.push(CPF.naz);return L.map(c=>'<button data-nz="'+c+'" class="'+(c===CPF.naz?'on':'')+'" aria-label="'+NZM[c].n+'">'+zBan(c,60)+'</button>').join('')+'<button data-nz="+" class="pi" aria-label="Altre"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></button>';};
// tutte le nazioni in ordine di classifica; in cima la scelta rapida
function zNzLista(){st='hub';const R=n=>'<button class="zr znr'+(n.c===CPF.naz?' sel':'')+'" data-nz="'+n.c+'" data-q="'+esc(n.n.toLowerCase())+'"><em>'+n.i+'</em>'+zBan(n.c,40)+'<span class="zrt"><b>'+esc(n.n)+'</b></span></button>';
  frame(zHead('Nazionalità','','zBack')+'<div class="ztb znt"><div class="znq">'+ZRAP.map(c=>'<button data-nz="'+c+'" class="'+(c===CPF.naz?'on':'')+'">'+zBan(c,56)+'<small>'+NZM[c].n+'</small></button>').join('')+'</div><input class="zin" id="nzC" type="search" placeholder="Cerca" autocomplete="off"></div><div class="zc tight znl">'+NAZ.filter(n=>!ZRAP.includes(n.c)).map(R).join('')+'</div>');
  zOn('zBack',carProfile);for(const e of UI.querySelectorAll('[data-nz]'))e.onclick=()=>{CPF.naz=e.dataset.nz;zTock(6,.22);zVib(10);carProfile();};
  const pu=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,''),L=[...UI.querySelectorAll('.znl .znr')].map(e=>[e,pu(e.dataset.q)]);document.getElementById('nzC').oninput=e=>{const q=pu(e.target.value.trim());for(const [x,t] of L)x.style.display=!q||t.startsWith(q)||t.includes(' '+q)?'':'none';const z=UI.querySelector('.zbd');if(z){z.scrollTop=0;z.dispatchEvent(new Event('scroll'));}};}
function carProfile(){""")
r("function zMigra(C){","function zMigra(C){if(C.fem){C.fem=0;if(C.gfn)C.gfn='Fidanzata';}if(!C.naz)C.naz='it';")
# ---- statistiche: la nazionale con i suoi colori e il suo stemma ----
r("    h='<div class=\"zs3\">'+big('squadra',S_.apps,'Presenze')+","    const Z=zNaz(C),nz2=ZSTV===2;h=(nz2?'<div class=\"znz\"><canvas data-w=\"st\"></canvas><b>'+esc(Z.n)+'</b></div>':'')+'<div class=\"zs3\">'+(nz2?'<div class=\"bg\"><canvas data-w=\"ma\"></canvas><b data-n=\"'+(S_.apps||0)+'\">'+(S_.apps||0)+'</b><small>Presenze</small></div>':big('squadra',S_.apps,'Presenze'))+")
r("function zPgOn(C){","""function zNzDis(C){const L=UI.querySelectorAll('#zSt canvas[data-w]');if(!L.length)return;const Z=zNaz(C),im=zBIm(Z.c),d=Math.min(3,window.devicePixelRatio||1),go=()=>{for(const c of L){const m=c.dataset.w==='ma',w=m?56:44,h=m?52:52;c.width=w*d;c.height=h*d;c.style.cssText='width:'+w+'px;height:'+h+'px';const g=c.getContext('2d');g.scale(d,d);if(m){zDivisa(g,2,0,52,Z);zScudo(g,34.5,19.5,6.6,Z,0);}else zScudo(g,22,25,21,Z,1);}};go();if(!im.complete)im.onload=go;}
function zPgOn(C){zNzDis(C);""")
r("#ui .hxch .cap{","""#ui .zbn{display:block;border-radius:50%}#ui .znk{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin-top:10px}#ui .znk b{font:600 18px/1.1 var(--B);color:#fff}#ui .znq{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;margin:4px 0 16px}#ui .znq button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:5px;min-width:0;-webkit-tap-highlight-color:transparent;transition:transform .16s}#ui .znq button:active{transform:scale(.92)}#ui .znq .zbn{width:min(100%,56px);height:auto;aspect-ratio:1;box-sizing:border-box;border:3px solid rgba(255,255,255,.25)}#ui .znq .on .zbn{border-color:#ffd65a;box-shadow:0 0 0 3px #d65f39}#ui .znq small{font:600 14px/1.1 var(--B);color:#fff;text-align:center;max-width:100%;overflow-wrap:anywhere}#ui .znq .pi{justify-content:center;align-self:start;width:min(100%,56px);aspect-ratio:1;border-radius:50%;background:rgba(255,255,255,.14);color:#fff;margin:auto}#ui .znq .pi svg{width:46%;height:46%}
#ui .znt{display:block;background:none!important;padding:0;box-shadow:none!important;border:0!important}#ui .znt .znq{padding-bottom:14px;margin:2px 0 12px;border-bottom:2px solid rgba(255,255,255,.22)}#ui .znt .zin{margin:0}#ui .znl .znr{display:grid;grid-template-columns:34px 40px 1fr;gap:12px;align-items:center;padding:8px 18px;width:100%;box-sizing:border-box;text-align:left}#ui .znr em{font:400 17px/1 var(--T);font-style:normal;color:rgba(255,255,255,.6);text-align:right}#ui .znr .zbn{width:38px;height:38px}#ui .znr.sel{background:var(--terra)!important}#ui .znl .znr{content-visibility:auto;contain-intrinsic-size:auto 56px}
#ui .znz{display:flex;align-items:center;justify-content:center;gap:10px;margin:-2px 0 8px;color:#fff}#ui .znz b{font:400 24px/1.1 var(--T);text-transform:uppercase}#ui .zs3 .bg canvas{display:block}
#zcur .zh2 canvas.nm{left:0;margin:0;width:100%;height:88px;top:calc(6% + 114px);bottom:auto}#zcur .zh2.b canvas.nm{top:auto;bottom:calc(14.5% - 28px)}
#ui .hxch .cap{""")
# ---- prepartita: i nomi si disegnano, quindi nessun telefono li puo' ingrandire o tagliare ----
r("<b style=\"font-size:'+Math.min(54,Math.floor(stage.clientWidth*1.72/Math.max(7,t.name.length)))+'px\">'+esc(zTitleCase(t.name))+'</b><canvas></canvas></div>'","<canvas></canvas><canvas class=\"nm\" role=\"img\" aria-label=\"'+esc(zTitleCase(t.name))+'\"></canvas></div>'")
i=b.index("{const mw=c.clientWidth-34;for(const e of c.querySelectorAll('.zh2 b')){");j=b.index("\n  const [A,B]=c.querySelectorAll('.zh2')",i);b=b[:i]+"zCurNo(c,[a,b]);"+b[j:]
r("za(A.querySelector('b'),","za(A.querySelector('.nm'),");r("za(B.querySelector('b'),","za(B.querySelector('.nm'),")
r("function zCurtain(a,b,lab,fn){","""// una riga se ci sta comoda, altrimenti due; le due squadre hanno sempre la stessa grandezza
function zRighe(g,n,mw,f1,f2,min1){const w=(t,f)=>{g.font='400 '+f+'px '+AFONT;return g.measureText(t).width;},stringi=(T,f)=>{while(f>8&&Math.max(...T.map(t=>w(t,f)))>mw)f--;return f;},u=stringi([n],f1),p=n.split(/\\s+/);if(u>=min1||p.length<2)return [[n],u];let A=[n],d=1e9;for(let i=1;i<p.length;i++){const T=[p.slice(0,i).join(' '),p.slice(i).join(' ')],m=Math.max(w(T[0],20),w(T[1],20));if(m<d){d=m;A=T;}}return [A,stringi(A,f2)];}
function zCurNo(c,Q){const L=[...c.querySelectorAll('canvas.nm')],W_=c.clientWidth,d=Math.min(3,window.devicePixelRatio||1),R_=L.map((k,i)=>{k.width=W_*d;k.height=88*d;const g=k.getContext('2d');g.scale(d,d);return zRighe(g,Q[i].name,W_-52,50,38,29);}),un=R_.filter(q=>q[0].length===1).map(q=>q[1]),m1=Math.min(...un,50);
  L.forEach((k,i)=>{const g=k.getContext('2d'),[T,f0]=R_[i],f=T.length===1?Math.max(m1,Math.min(f0,m1*1.12)):f0;g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle=lum(Q[i].shirt)<.62?'#fbfaf4':'#0a2442';g.font='400 '+f+'px '+AFONT;const h=f*.86,lh=f*1.08,y0=44+(h-lh*(T.length-1))/2;T.forEach((t,j)=>g.fillText(t,W_/2,y0+j*lh));});}
function zCurtain(a,b,lab,fn){""")
r("[[L,W*.2],[R,W*.8]].forEach(([t,x])=>{","const mw_=x=>Math.min(W*.4,2*Math.min(x,W-x)-28),RG=[[L,W*.2],[R,W*.8]].map(([t,x])=>zRighe(g,t.name,mw_(x),21,17,15.5)),fu=Math.min(21,...RG.filter(q=>q[0].length===1).map(q=>q[1]));[[L,W*.2],[R,W*.8]].forEach(([t,x],iq)=>{")
r("g.fillStyle='#fff';zNomeSq(g,t.name,x,ty+cr*1.14+17,Math.min(W*.4,2*Math.min(x,W-x)-20),21);","{const [T,f0]=RG[iq],f=T.length===1?fu:f0,y1=ty+cr*1.14+17;g.textAlign='center';g.textBaseline='middle';g.font='400 '+f+'px '+AFONT;g.lineJoin='round';g.lineWidth=4;g.strokeStyle='rgba(10,34,21,.55)';g.fillStyle='#fff';T.forEach((s,j)=>{const y=y1+(T.length>1?(j?f*.98:-f*.16):0);g.strokeText(s,x,y);g.fillText(s,x,y);});}")
r("#ui .znz{display:flex;","#ui .znt .znq button,#ui .znt .znq button.on{background:none!important;box-shadow:none!important;padding:0!important;color:#fff!important}#ui .znt .znq small{font-size:14px;letter-spacing:-.01em;overflow-wrap:normal;white-space:nowrap}#ui #zSt canvas{position:static;flex:none}.zpz .ci canvas{position:static}#ui .znz{display:flex;")
r("zCrest(g,56,62,48,t);});","zCrest(g,56,62,48,t);if(ZNN[t.name]){const im=zBIm(ZNN[t.name].c);if(!im.complete)im.addEventListener('load',()=>zCrest(g,56,62,48,t));}});")
r("CATEGORIA,L.name,R.name,(L._b||L).shirt","CATEGORIA,L.name,R.name,[L,R].map(t=>ZNN[t.name]?+zBIm(ZNN[t.name].c).complete:1).join(''),(L._b||L).shirt")
r("    C.xm={c:c.id,nm:c.nm,","    if(c.id==='n')for(const n of [c.me,op])if(ZNN[n])zBIm(ZNN[n].c);\n    C.xm={c:c.id,nm:c.nm,")
# ---- bandiere da fumetto: stoffa che sventola, pieghe nette, bordo da adesivo ----
i=b.index(",zBan=(c,px)=>'<img class=\"zbn\"");j=b.index(",zNaz=C=>",i)
b=b[:i]+r""",zBan=(c,px)=>'<canvas class="zbn" data-b="'+c+'" style="width:'+px+'px;height:'+Math.round(px*.86)+'px"></canvas>'"""+b[j:]
r("function zNzLista(){","""function zBanD(k){const c=k.dataset.b,im=zBIm(c),d=Math.min(3,window.devicePixelRatio||1),w=parseFloat(k.style.width)||40,h=w*.86,S=!!(k.parentElement&&k.parentElement.classList.contains('on')),go=()=>{k.width=Math.round(w*d);k.height=Math.round(h*d);const g=k.getContext('2d'),u=w/60;g.scale(d,d);
    const x0=6*u,x1=54.5*u,L=x1-x0,A=3.5*u,T=8.6*u,H_=33*u,y=x=>A*Math.sin((x-x0)/L*6.6+.55)*(.55+.45*(x-x0)/L),P=()=>{g.beginPath();for(let x=x0;x<=x1+.01;x+=L/36)g.lineTo(x,T+y(x));for(let x=x1;x>=x0-.01;x-=L/36)g.lineTo(x,T+H_+y(x));g.closePath();};
    g.lineJoin='round';g.translate(1.6*u,3.4*u);P();g.lineWidth=7.4*u;g.strokeStyle=g.fillStyle='rgba(4,22,14,.38)';g.stroke();g.fill();g.translate(-1.6*u,-3.4*u);
    P();g.lineWidth=9*u;g.strokeStyle='#0c2442';g.stroke();g.lineWidth=5.2*u;g.strokeStyle=S?'#ffd65a':'#fff6e2';g.stroke();g.save();P();g.clip();
    const n=Math.ceil(L*d),q=im.naturalWidth/n;for(let i=0;i<n;i++){const x=x0+i/d;g.drawImage(im,i*q,0,Math.max(1,q),im.naturalHeight,x,T+y(x)-.3,1.6/d,H_+.6);}
    // colori caldi e pieghe a taglio netto, come nelle illustrazioni
    g.globalCompositeOperation='multiply';g.fillStyle='#fff0d2';g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';const fa=(a,b_,col)=>{g.fillStyle=col;g.beginPath();const o=2.2*u;g.moveTo(x0+L*a+o,0);g.lineTo(x0+L*b_+o,0);g.lineTo(x0+L*b_-o,h);g.lineTo(x0+L*a-o,h);g.fill();};
    fa(.2,.47,'rgba(24,12,52,.2)');fa(.39,.47,'rgba(24,12,52,.14)');fa(-.1,.1,'rgba(255,246,220,.2)');fa(.6,.75,'rgba(255,246,220,.26)');fa(.88,1.1,'rgba(24,12,52,.16)');g.restore();};if(im.complete&&im.naturalWidth)go();else im.addEventListener('load',go,{once:true});}
function zBanV(r){const L=(r||UI).querySelectorAll('canvas.zbn');if(!window.IntersectionObserver||L.length<30){L.forEach(zBanD);return;}const o=new IntersectionObserver(E=>{for(const e of E)if(e.isIntersecting){o.unobserve(e.target);zBanD(e.target);}},{rootMargin:'260px'});L.forEach(x=>o.observe(x));}
function zNzLista(){""")
r("  zOn('zBack',carProfile);for(const e of UI.querySelectorAll('[data-nz]'))","  zBanV();zOn('zBack',carProfile);for(const e of UI.querySelectorAll('[data-nz]'))")
r("q.innerHTML=zNzQ();document.getElementById('pNn')","q.innerHTML=zNzQ();zBanV(q);document.getElementById('pNn')")
r("lega();\n  zOn('zBack',showCareerMenu);","lega();zBanV();\n  zOn('zBack',showCareerMenu);")
r("#ui .znq .zbn{width:min(100%,56px);height:auto;aspect-ratio:1;box-sizing:border-box;border:3px solid rgba(255,255,255,.25)}#ui .znq .on .zbn{border-color:#ffd65a;box-shadow:0 0 0 3px #d65f39}","#ui .znq .zbn{width:min(100%,60px)!important;height:auto!important;aspect-ratio:60/51.6;transition:transform .2s cubic-bezier(.3,1.6,.5,1)}#ui .znq .on .zbn{transform:scale(1.13)}#ui .znq .on small{color:#ffd65a!important}")
r("#ui .zbn{display:block;border-radius:50%}","#ui canvas.zbn{display:block;position:static;pointer-events:none}")
r("width:min(100%,56px);aspect-ratio:1;border-radius:50%;background:rgba(255,255,255,.14)","width:min(86%,50px);aspect-ratio:60/50;border-radius:14px;background:rgba(255,255,255,.14)")
r("grid-template-columns:34px 40px 1fr;gap:12px","grid-template-columns:30px 48px 1fr;gap:12px");r("#ui .znr .zbn{width:38px;height:38px}","");r("zBan(n.c,40)","zBan(n.c,48)")
# ---- bandiere: tonde, paffute, morbide ----
r("Math.round(px*.86)+'px\"></canvas>'","px+'px\"></canvas>'")
i=b.index("function zBanD(k){");j=b.index("function zBanV(r){",i)
b=b[:i]+r"""function zBanD(k){const c=k.dataset.b,im=zBIm(c),d=Math.min(3,window.devicePixelRatio||1),w=parseFloat(k.style.width)||40,S=!!(k.parentElement&&k.parentElement.classList.contains('on')),go=()=>{k.width=k.height=Math.round(w*d);const g=k.getContext('2d');g.scale(d*w/60,d*w/60);const X=29.5,Y=28.5,R=22.5,C=(x,y,r,f)=>{g.fillStyle=f;g.beginPath();g.arc(x,y,r,0,7);g.fill();};
    C(X+1.6,Y+4,R+4.6,'rgba(4,22,14,.36)');C(X,Y,R+5,'#0c2442');C(X,Y,R+3,S?'#ffd65a':'#fff6e2');g.save();g.beginPath();g.arc(X,Y,R,0,7);g.clip();
    // il disegno si gonfia al centro e ondeggia appena: niente righe dritte
    const n=Math.ceil(2*R*d*w/60),N_=im.naturalWidth;for(let i=0;i<n;i++){const u=(i+.5)/n*2-1,s=Math.sin(u*1.25)/Math.sin(1.25),x=X+u*R,y=Math.sin(u*2.7+.5)*2.1,m=1.1+.16*(1-u*u);g.drawImage(im,Math.min(N_-1,(s*.5+.5)*N_),0,Math.max(1,N_/n*.8),N_,x-R/n,Y+y-R*m,2*R/n+.7,2*R*m);}
    g.globalCompositeOperation='multiply';g.fillStyle='#ffeed0';g.fillRect(0,0,60,60);g.globalCompositeOperation='source-over';
    g.fillStyle='rgba(30,10,54,.24)';g.beginPath();g.arc(X,Y,R+1,0,7);g.arc(X-5.4,Y-6,R*1.03,0,7,true);g.fill('evenodd');
    g.fillStyle='rgba(255,250,232,.42)';g.save();g.translate(X-10.5,Y-12);g.rotate(-.72);g.beginPath();g.ellipse(0,0,7.4,3.5,0,0,7);g.fill();g.restore();C(X-17,Y-3.4,1.9,'rgba(255,250,232,.42)');g.restore();};if(im.complete&&im.naturalWidth)go();else im.addEventListener('load',go,{once:true});}
"""+b[j:]
r("aspect-ratio:60/51.6;","aspect-ratio:1;");r("width:min(86%,50px);aspect-ratio:60/50;border-radius:14px;","width:min(84%,50px);aspect-ratio:1;border-radius:50%;")
r("grid-template-columns:30px 48px 1fr;","grid-template-columns:30px 46px 1fr;");r("zBan(n.c,48)","zBan(n.c,46)")
# ---- sipario: le misure seguono l'altezza del telefono, pallone ed etichetta non coprono piu' niente ----
r("function zCurNo(c,Q){","function zCurNo(c,Q){{const H_=c.clientHeight,s=Math.max(.52,Math.min(1,(H_/2-134-78)/113)),ch=113*s,cw=96*s,[a,b_]=c.querySelectorAll('.zh2'),nb=Math.max(74,H_*.145-28),na=Math.max(32,H_*.06),f=(e,o)=>Object.assign(e.style,o),A=a.querySelectorAll('canvas'),B=b_.querySelectorAll('canvas');f(A[0],{width:cw+'px',height:ch+'px',marginLeft:-cw/2+'px',top:na+'px'});f(A[1],{top:na+ch-(s<1?4:0)+'px'});f(B[1],{bottom:nb+'px'});f(B[0],{width:cw+'px',height:ch+'px',marginLeft:-cw/2+'px',bottom:nb+88-(s<1?10:0)+'px'});}")
r("let CPF={hard:0,naz:'it',f:'Leccamuffi',l:''};","let CPF={hard:0,naz:'it',f:'Mario',l:'Rossi'};");r("CPF.f='Leccamuffi';CPF.l='';","CPF.f='Mario';CPF.l='Rossi';CPF.naz='it';")
r("document.getElementById('pF').value||'Leccamuffi'","document.getElementById('pF').value||'Mario'");r(" placeholder=\"Facoltativo\"","")
# ---- bandiere della scelta: le tinte del gioco, niente lucido ----
r("function zBanD(k){const c=k.dataset.b,im=zBIm(c),","""const ZTIN={'#d80027':'#cf4a33','#a2001d':'#a83a2a','#ff9811':'#ec9038','#6da544':'#5a9450','#496e2d':'#3f7048','#0052b4':'#2f5f9c','#338af3':'#5c9fd2','#ffda44':'#f1bd4a','#eee':'#f7f0dc','#fff':'#f7f0dc','#333':'#26333f','#000':'#26333f','#751a46':'#7c2f45','#acabb1':'#b9b3a4','#91dc5a':'#8fbf5f'},ZBIC={},zBImC=c=>{if(!ZBIC[c]){const i=ZBIC[c]=new Image();i.src='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'+ZBSV[c].replace(/#[0-9a-f]{3,6}/gi,x=>ZTIN[x.toLowerCase()]||x)+'</svg>');}return ZBIC[c];};
function zBanD(k){const c=k.dataset.b,im=zBImC(c),""")
r("g.globalCompositeOperation='multiply';g.fillStyle='#ffeed0';g.fillRect(0,0,60,60);g.globalCompositeOperation='source-over';","")
r("g.fillStyle='rgba(30,10,54,.24)'","g.fillStyle='rgba(12,30,60,.22)'")
r("g.fillStyle='rgba(255,250,232,.42)';g.save();g.translate(X-10.5,Y-12);g.rotate(-.72);g.beginPath();g.ellipse(0,0,7.4,3.5,0,0,7);g.fill();g.restore();C(X-17,Y-3.4,1.9,'rgba(255,250,232,.42)');g.restore();","g.fillStyle='rgba(255,246,220,.13)';g.beginPath();g.arc(X,Y,R+1,0,7);g.arc(X+4.6,Y+5.4,R*1.04,0,7,true);g.fill('evenodd');g.restore();")

# ---- contratto: la monetina accanto alle cifre ----
r("""+'<span class="nu"><b>'+v+'</b>'+(C.ag&&agB(C,v)""","""+'<span class="nu">'+ZMON+'<b>'+v+'</b>'+(C.ag&&agB(C,v)""")
r("#ui .hxch .cap{","#ui .zcq .zcm .nu{display:inline-flex;align-items:center;justify-content:center;gap:5px}#ui .zcq .zcm .nu svg{width:19px;height:19px;flex:none}\n#ui .hxch .cap{")
# ---- le monete non si tagliano mai: se la riga e' lunga si stringe tutta insieme ----
r("function zSqFit(){","function zMonFit(){for(const n of UI.querySelectorAll('.zcq .zcm .nu')){n.style.zoom='';const P=n.parentElement,w=P.clientWidth-10,s=n.scrollWidth;if(w>20&&s>w)n.style.zoom=Math.max(.5,w/s).toFixed(3);}}\nfunction zSqFit(){zSqFit0();zMonFit();}\nfunction zSqFit0(){")
r("#ui .zcq .zcm .nu{display:inline-flex;","#ui .zcq .zcm .nu{white-space:nowrap;display:inline-flex;")
# ---- snack: si sfogliano col dito ----
r("pi.innerHTML='<i class=\"om\"></i><span class=\"ci\"></span>';C3.metti(","pi.innerHTML='<i class=\"om\"></i><span class=\"vi\"></span><span class=\"vi\"></span><span class=\"ci\"></span>';vicini();C3.metti(")
r("nm.innerHTML='<h2>'+n[0]+'</h2><div class=\"es\">'+efs(ZSNI)+'</div>';","nomi();")
r("  const mostra=d=>{const n=NRG[ZSNI];","""  const nomi=()=>{nm.innerHTML='<h2>'+NRG[ZSNI][0]+'</h2><div class="es">'+efs(ZSNI)+'</div>';},giu_=k=>(k+NRG.length)%NRG.length,
    vicini=()=>{pi.querySelectorAll('.vi').forEach((e,k)=>{e.innerHTML=zIco(NRG[giu_(ZSNI+(k?1:-1))][4],240);});pos(0);},pas=()=>Math.max(150,pi.clientWidth*.66),
    pos=x=>{const p=pas(),f=(e,t)=>{if(!e)return;const a=Math.abs(t);e.style.transform=a<.002?'':'translateX('+(t*p).toFixed(1)+'px) scale('+(1-.45*Math.min(1,a)).toFixed(3)+') rotate('+(t*7).toFixed(2)+'deg)';e.style.opacity=a>1?Math.max(0,.5-(a-1)*1.2):1-.5*a;},V=pi.querySelectorAll('.vi'),t=x/p,o_=pi.querySelector('.om');f(pi.querySelector('.ci'),t);f(V[0],t-1);f(V[1],t+1);if(o_){o_.style.transform='translateX(calc(-50% + '+x.toFixed(1)+'px)) scale('+(1-.5*Math.min(1,Math.abs(t))).toFixed(3)+')';o_.style.opacity=1-.8*Math.min(1,Math.abs(t));}};
  // dito: il cibo lo segue; lasciandolo, una molla lo riporta o porta dentro il prossimo
  let DT=null,ML=null;const area=$('.ta');
  const molla=(x,v,fine)=>{const p=pas();let t0=performance.now();const m=ML={fine:()=>{if(ML!==m)return;ML=null;pos(0);fine&&fine();}};const g=n=>{if(ML!==m||!o.isConnected)return;let dt=Math.min(.034,(n-t0)/1000);t0=n;for(let k=0;k<4;k++){const h=dt/4;v+=(-x*330-v*27)*h;x+=v*h;}if(Math.abs(x)<.6&&Math.abs(v)<14||ZCALM){m.fine();return;}pos(x);requestAnimationFrame(g);};requestAnimationFrame(g);};
  area.addEventListener('pointerdown',e=>{if(busy||e.target.closest('button')||!pi.querySelector('.vi'))return;if(ML)ML.fine();DT={x:e.clientX,y:e.clientY,l:[[performance.now(),e.clientX]],dx:0,s:0};C3.tocca(e);try{area.setPointerCapture(e.pointerId);}catch(_){}});
  area.addEventListener('pointermove',e=>{if(!DT)return;DT.dx=e.clientX-DT.x;DT.l.push([performance.now(),e.clientX]);if(DT.l.length>6)DT.l.shift();const k=Math.round(DT.dx/pas()*2);if(k!==DT.s){DT.s=k;zTock(2+Math.abs(k)*2,.1);zVib(4);}pos(DT.dx);});
  const molla_=e=>{if(!DT)return;const D=DT,p=pas(),a=D.l[0],b=D.l[D.l.length-1],ora=performance.now(),v=ora-b[0]>90?0:(b[1]-a[1])/Math.max(8,b[0]-a[0])*1000;DT=null;const dir=D.dx+v*.13<-p*.32?1:D.dx+v*.13>p*.32?-1:0;
    if(!dir){molla(D.dx,v*.5);return;}
    // quello nuovo diventa il centro: la scena si sposta di un passo e la molla lo porta a posto
    ZSNI=giu_(ZSNI+dir);nomi();bott();for(const x of sc.children)x.classList.toggle('on',+x.dataset.sn===ZSNI);const tl=sc.children[ZSNI];if(tl)zPop(tl.querySelector('.fo'),0,{s:.8,y:0,d:280});zTock(ZSNI*3,.24);zVib(12);zPop(nm.firstChild,0,{s:.88,y:8,d:280});[...nm.querySelectorAll('.ef')].forEach((x,k)=>zPop(x,40+k*50,{s:.5,y:10,d:300}));
    C3.metti(pi.querySelector('.ci'),ZSNI);vicini();const x0=D.dx+dir*p;pos(x0);molla(x0,Math.max(-2600,Math.min(2600,v)),()=>{zTonf(.13);const c=pi.querySelector('.ci');za(c,[{transform:'none'},{transform:'scale(1.05,.95)',offset:.35},{transform:'scale(.985,1.02)',offset:.7},{transform:'none'}],{duration:240});});};
  area.addEventListener('pointerup',molla_);area.addEventListener('pointercancel',molla_);
  const mostra=d=>{const n=NRG[ZSNI];if(ML)ML.fine();""")
i=b.index("  let sx=null;pi.addEventListener('pointerdown'");j=b.index("\n",i);b=b[:i]+b[j+1:]
r(".zpz .ci canvas{max-height:100%;",".zpz .ta{touch-action:none}.zpz .vi{position:absolute;inset:6px 0 8%;display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);justify-items:center;pointer-events:none;will-change:transform,opacity}.zpz .vi>*{width:100%!important;height:100%!important;min-height:0;max-width:min(250px,66vw);object-fit:contain;object-position:50% 100%}.zpz .ci{will-change:transform}.zpz .ci canvas{max-height:100%;")
r("pi.innerHTML='<span class=\"ci gd\">'","if(ML)ML.fine();pi.innerHTML='<span class=\"ci gd\">'")
r("const mor=[[84,26]" if False else "const ci=pi.querySelector('.ci'),mor=","pi.querySelectorAll('.vi').forEach(e=>za(e,[{opacity:.5},{opacity:0}],{duration:160,fill:'forwards'}));const ci=pi.querySelector('.ci'),mor=")
# ---- nuova carriera: tutto in una schermata anche sui telefoni bassi ----
r("lega();zBanV();\n","lega();zBanV();UI.querySelector('.zsheet').classList.add('zprf');const prf=()=>{const s=UI.querySelector('.zprf'),d=s&&s.querySelector('.zbd');if(!d)return;for(const k of ['c1','c2','c3']){if(d.scrollHeight<=d.clientHeight+8)return;s.classList.add(k);}};prf();requestAnimationFrame(prf);setTimeout(prf,380);\n")
r("#ui .znl .znr{display:grid;","#ui .znk b{white-space:nowrap;min-width:0}#ui .zprf.c1 .zem span{display:none}#ui .zprf.c1 .zem{height:0;min-height:0}#ui .zprf.c1 .zin{padding-top:8px;padding-bottom:8px;margin-bottom:6px}#ui .zprf.c1 .znk{margin-top:4px}#ui .zprf.c1 .znq{margin-bottom:8px}#ui .zprf.c1 .zk{margin-bottom:3px}#ui .zprf.c2 .zht small{display:none}#ui .zprf.c2 .zht h1{font-size:25px;white-space:nowrap}#ui .zprf.c2{gap:7px}#ui .zprf.c3 .zin{padding-top:5px;padding-bottom:5px;font-size:17px;margin-bottom:3px}#ui .zprf.c3 .zc{padding-top:6px;padding-bottom:6px}#ui .zprf.c3 .znq{margin-bottom:4px}#ui .zprf.c2 .znk b{font-size:16px}\n#ui .znl .znr{display:grid;")
r("if(d.scrollHeight<=d.clientHeight+8)return;","if(d.scrollHeight<=d.clientHeight+2)break;")
r("s.classList.add(k);}};prf();","s.classList.add(k);}zNzStr();};prf();")
r("document.getElementById('pNn').textContent=NZM[CPF.naz].n;","document.getElementById('pNn').textContent=NZM[CPF.naz].n;zNzStr();")
r("function zNzLista(){st=","function zNzStr(){const e=document.getElementById('pNn'),P=e&&e.parentElement;if(!P)return;e.style.zoom='';for(let z=.95;z>.4&&P.scrollWidth>P.clientWidth;z-=.05)e.style.zoom=z;}\nfunction zNzLista(){st=")
r("#ui .zprf.c1 .zem{height:0;min-height:0}","#ui .zprf.c1 .zem{height:0;min-height:0;visibility:hidden}")
# ---- telecronaca: il giocatore si chiama per cognome (chi non ce l'ha, per nome) ----
r("PLAYER=C.first.split(' ')[0];","PLAYER=zCogn(C);");r("PLAYER=CAR.first.split(' ')[0];","PLAYER=zCogn(CAR);");r("PLAYER=f.split(' ')[0];","PLAYER=zCogn(CAR);")
r("let PLAYER='Leccamuffi';","let PLAYER='Rossi';\nfunction zCogn(C){const s=(C.last||'').trim()||(C.first||'').trim().split(/\\s+/)[0]||'Rossi';return s.charAt(0).toUpperCase()+s.slice(1);}")
# ---- dopo il morso l'arancione diventa blu piano piano, l'anello si riempie e il cerchio e' gia' quello della partita ----
r("1.14+(Lo.R*.8/q-1.14)*ss((u-.8)/.3)","1.14+(Lo.R*.72/q-1.14)*ss((u-.8)/.4)")
r("y=y0+(Lo.cy-Lo.R*.02-y0)*kk,","y=y0+(Lo.cy-Lo.R*.07-y0)*kk,")
r("F=f+(Lo.R*.6-f)*kk;","F=f+(Lo.R*.62-f)*kk;")
r("ctx.scale(1+e,1-e);ctx.fillStyle='#fff';","ctx.scale(1+e,1-e);ctx.fillStyle='#f7f3e3';")
r("ctx.fillStyle=col;P(0);ctx.fill();","ctx.fillStyle=u>.5?ZBLU(ss((u-.55)/1.2)):col;P(0);ctx.fill();")
r("  const A_=()=>","""  const ZBLU=k=>'rgb('+[[214,12],[95,36],[57,66]].map(([a,b])=>Math.round(a+(b-a)*k)).join(',')+')',AN_=()=>{const R=Lo.R,r=R*.92,a=ss((u-.95)/.4),g=ss((u-1.15)/.65);if(a<=0)return;ctx.save();ctx.translate(Lo.cx,Lo.cy);ctx.globalAlpha=a;ctx.lineWidth=R*.1;ctx.strokeStyle='rgba(10,34,21,.42)';ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.25)';ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();const fi=-Math.PI/2+Math.PI*2*(MATCH.xt?45/120:.5)*g;if(g>.01){ctx.lineCap='round';ctx.strokeStyle='#ffd65a';ctx.beginPath();ctx.arc(0,0,r,-Math.PI/2,fi);ctx.stroke();ctx.lineCap='butt';}zBallDraw(ctx,Math.cos(fi)*r,Math.sin(fi)*r,R*.115,45*.9*g+n/900);ctx.textBaseline='middle';ctx.restore();},MI_=()=>{const a=ss((u-1.45)/.25);if(a<=0)return;ctx.save();ctx.globalAlpha=a;ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='400 '+Math.round(Lo.R*.2)+'px '+AFONT;ctx.fillStyle='#ffd65a';ctx.fillText(MATCH.min+"'",Lo.cx,Lo.cy+Lo.R*.4);ctx.restore();};
  const A_=()=>""")
b=b.replace("A_();if(u>=1.16)RS_();","AN_();A_();if(u>=1.16)RS_();MI_();");assert b.count("AN_();A_();")==2

# ===================== V146 =====================
# misure giuste anche quando il telefono ingrandisce i caratteri e la schermata viene rimpicciolita
r("function zMonFit(){","const zKr=e=>{const r_=e.getBoundingClientRect().width,w=e.offsetWidth;return w&&r_?r_/w:1;},zRe_=(e,q,k)=>{const a=e.getBoundingClientRect(),b=q.getBoundingClientRect();return {left:(a.left-b.left)/k,top:(a.top-b.top)/k,width:a.width/k,height:a.height/k};};\nfunction zMonFit(){")
i=b.index("function cpWeekly") if "function cpWeekly" in b else 0
j0=b.index("  // le monetine saltano fuori dalla riga, restano un attimo in aria");j1=b.index("    let ee=e0;const lamp=",j0)
_s=b[j0:j1]
_s=_s.replace("const q=sh.getBoundingClientRect(),z=gr.getBoundingClientRect(),","const q={left:0,top:0},z=zRe_(gr,sh,zKr(sh)),").replace("q=sh.getBoundingClientRect(),a=(da||el).getBoundingClientRect(),","q={left:0,top:0},k_=zKr(sh),a=zRe_(da||el,sh,k_),").replace("const z=gr.getBoundingClientRect(),d=","const z=zRe_(gr,sh,k_),d=").replace("const q=sh.getBoundingClientRect(),a=r.querySelector('.ic').getBoundingClientRect(),","const q={left:0,top:0},a=zRe_(r.querySelector('.ic'),sh,zKr(sh)),")
assert 'getBoundingClientRect' not in _s;b=b[:j0]+_s+b[j1:]
# ---- riposo, coach e case: la barra si riempie davvero ----
i=b.index("    let ee=e0;const lamp=");j=b.index("    if(sh.isConnected)finale();})();",i)
b=b[:i]+r"""    let ee=e0;const lamp=UI.querySelector('.zrk .eb img'),br_=bar.parentElement,tes=UI.querySelector('.zrk .br .n');bas.style.opacity=0;
    // un solo liquido che sale con la sua molla e cambia colore piano, dal rosso al giallo al verde
    const mz=(a,b_,k)=>a.map((v,i)=>Math.round(v+(b_[i]-v)*k)),colo=v=>{const R=[255,107,91],Y=[255,201,74],G=[127,224,138];return 'rgb('+(v<30?mz(R,Y,zCl((v-12)/18,0,1)):mz(Y,G,zCl((v-38)/22,0,1))).join(',')+')';},Q_={v:e0,t:e0,u:0,on:1};
    bar.style.transition='none';{let t0=performance.now();const g=n=>{if(!Q_.on||!sh.isConnected)return;const dt=Math.min(.034,(n-t0)/1000)*Math.max(1,vv);t0=n;for(let k=0;k<4;k++){const h=dt/4;Q_.u+=((Q_.t-Q_.v)*210-Q_.u*17)*h;Q_.v+=Q_.u*h;}const w=zCl(Q_.v,0,100);bar.style.width=w+'%';bar.style.background=colo(w);const f=zCl(Math.abs(Q_.u)/55,0,1);tes.style.left='calc('+w+'% - 15px)';tes.style.opacity=w>3?f*.9:0;requestAnimationFrame(g);};requestAnimationFrame(g);}
    const SC=[0,2,4,7,9,12,14,16,19,21,24,26,28,31];let np=0;
    for(let i=0;i<E_.length;i++){if(!sh.isConnected)return;const e=E_[i],v=+e.dataset.v,num=e.querySelector('b');e.style.opacity=1;e.classList.toggle('z',!v);num.textContent='+0';zPop(e,0,{s:.5,d:340});zTock(v?i*3:-7,v?.16:.09);await W_(v?330:190);if(!v)continue;
      const n=Math.min(100,ee+v),su=n-ee,N_=Math.max(5,Math.min(15,Math.round(v/3.4))),k_=zKr(sh);let ar=0;
      const cre=()=>{ar++;num.textContent='+'+Math.round(v*ar/N_);Q_.t=Math.min(100,ee+su*ar/N_);const pieno=Q_.t>=99.9;Q_.u+=su/N_*5;za(num,[{transform:'scale(1)'},{transform:'scale(1.3)',offset:.35},{transform:'none'}],{duration:170});za(lamp,[{transform:'scale(1)'},{transform:'scale(1.4) rotate(-10deg)',offset:.35},{transform:'none'}],{duration:210});za(br_,[{transform:'none'},{transform:'scale(1.008,1.2)',offset:.35},{transform:'none'}],{duration:170});
        const f=294*Math.pow(2,SC[Math.min(SC.length-1,np++)]/12);zNota(f,f*1.01,.16,.15,'triangle');zNota(f*2,f*2,.07,.045,'sine');zNota(120,60,.05,.12,'sine');zVib(pieno?10:7);
        const x=zRe_(br_,sh,k_),X=x.left+x.width*zCl(Q_.t,0,100)/100,Y=x.top+x.height/2;for(let s=0;s<3;s++){const c=document.createElement('i'),g=Math.PI*(1+Math.random()),l=18+Math.random()*24;c.className='zsc';c.style.background=colo(Q_.t);sh.appendChild(c);const h=za(c,[{transform:'translate('+(X-3)+'px,'+(Y-3)+'px) scale(1.1)',opacity:1},{transform:'translate('+(X-3+Math.cos(g)*l)+'px,'+(Y-3+Math.sin(g)*l)+'px) scale(.2)',opacity:0}],{duration:260+Math.random()*120,easing:'ease-out',fill:'both'});if(h)h.onfinish=()=>c.remove();else c.remove();}};
      const a=zRe_(e.querySelector('img')||e,sh,k_),arr=[];
      for(let k=0;k<N_;k++){if(skip)break;const m=document.createElement('i');m.className='zmo';m.innerHTML='<img src="'+ZSM.lam+'" alt="">';sh.appendChild(m);const x=zRe_(br_,sh,k_),x0=a.left+a.width/2-13,y0=a.top+a.height/2-13,x1=x.left+x.width*(ee+su*(k+1)/N_)/100-13,y1=x.top+x.height/2-13,D=430;
        const mo=za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(.3)',easing:'cubic-bezier(.1,.8,.3,1)'},{transform:'translate('+(x0+Math.random()*70-35)+'px,'+(y0-30-Math.random()*24)+'px) scale(1.35) rotate('+(Math.random()*40-20)+'deg)',offset:.42,easing:'cubic-bezier(.6,0,.9,.4)'},{transform:'translate('+x1+'px,'+y1+'px) scale(.75)'}],{duration:D,fill:'both'});
        arr.push(new Promise(ok=>{const f=()=>{m.remove();if(!skip&&sh.isConnected)cre();ok();};if(mo){mo.playbackRate=vv;mo.onfinish=f;mo.oncancel=ok;}else f();}));await W_(62);}
      await Promise.race([Promise.all(arr),W_(1100)]);if(!sh.isConnected)return;num.textContent='+'+v;Q_.t=n;
      // botta di chiusura: piu' grande se la barra e' piena
      const P_=n>=99.9;await W_(70);za(br_,[{transform:'none'},{transform:P_?'scale(1.05,1.75)':'scale(1.025,1.4)',offset:.28},{transform:'scale(.985,.86)',offset:.58},{transform:'scale(1.005,1.06)',offset:.8},{transform:'none'}],{duration:P_?420:320});zTonf(P_?.5:.28);zVib(P_?[16,20,34]:14);
      if(P_&&ee<99.9){for(let s=0;s<4;s++)zNota([587,740,880,1175][s],[587,740,880,1175][s],.32,.11,'triangle',s*.055);za(lamp,[{transform:'none'},{transform:'scale(1.9) rotate(-18deg)',offset:.3},{transform:'scale(.85) rotate(8deg)',offset:.6},{transform:'none'}],{duration:460});const w=document.createElement('i');w.className='lz';br_.appendChild(w);const h=za(w,[{transform:'translateX(-110%) skewX(-22deg)'},{transform:'translateX(520%) skewX(-22deg)'}],{duration:520,easing:'ease-in-out',fill:'both'});if(h)h.onfinish=()=>w.remove();else w.remove();}
      ee=n;await W_(300);}
    await W_(140);Q_.on=0;tes.style.opacity=0;bar.style.width=C.energy+'%';void bar.offsetWidth;bar.style.transition='';
"""+b[j:]
r("#ui .zrk .br i.n{left:0;width:0;opacity:0;border-radius:0 10px 10px 0;background:#fff3bd;transition:width .12s ease-out,opacity .22s}","#ui .zrk .br i.n{left:0;width:16px;opacity:0;border-radius:10px;background:linear-gradient(90deg,rgba(255,250,225,0),rgba(255,252,236,.95));box-shadow:none;transition:none}#ui .zrk .br i.lz{left:0;width:22%;background:rgba(255,255,255,.6);border-radius:0;box-shadow:none;transition:none}#ui .zrk .br{height:26px;border-radius:13px;transform-origin:50% 50%}#ui .zrk .br i.a{border-radius:13px}")
# ---- cartellini: scritte lontane dal bordo, nomi lunghissimi che stringono senza tagliarsi; filo da lato a lato ----
i=b.index("const F=(t,Y,f,fa,co,we)=>{");j=b.index("\n",i)
b=b[:i]+"const F=(t,Y,f,fa,co,we)=>{const mw=w-18,W2=q=>{g.font=(we||400)+' '+q+'px '+fa;return g.measureText(t).width;},f0=f,mi=Math.max(9,f0*.62);while(f>mi&&W2(f)>mw)f-=.5;let k=1,l=W2(f);if(l>mw){k=Math.max(.66,mw/l);while(f>4&&W2(f)*k>mw)f-=.25;}g.save();g.translate(w/2,Y);g.scale(k,1);g.fillStyle=co;W2(f);g.fillText(t,0,0);g.restore();};"+b[j:]
r("if(nm.length>1){F(nm[0],ty+th*.155,th*.155,CFONT,'#f7f3e3',600);F(nm[1].toUpperCase(),ty+th*.355,th*.24,AFONT,'#fff');}else F((nm[0]||'').toUpperCase(),ty+th*.27,th*.27,AFONT,'#fff');","if(nm.length>1){F(nm[0],ty+th*.145,th*.135,CFONT,'#f7f3e3',600);F(nm[1].toUpperCase(),ty+th*.325,th*.215,AFONT,'#fff');}else F((nm[0]||'').toUpperCase(),ty+th*.25,th*.25,AFONT,'#fff');")
r("g.fillRect(12,ty+th*.5,w-24,1.5);F(zTitleCase(s.club),ty+th*.625,th*.165,CFONT,'#ffd65a',700);F((s.cat||'Terza Categoria'),ty+th*.79,th*.14,CFONT,'#fff',600);F('Anno '+s.year,ty+th*.92,th*.125,CFONT,'rgba(255,255,255,.75)',600);","g.fillRect(12,ty+th*.46,w-24,1.5);F(zTitleCase(s.club),ty+th*.565,th*.145,CFONT,'#ffd65a',700);F((s.cat||'Terza Categoria'),ty+th*.71,th*.125,CFONT,'#fff',600);F('Anno '+s.year,ty+th*.845,th*.115,CFONT,'rgba(255,255,255,.8)',600);")
b=b.replace("h=w*1.62+22","h=w*1.72+22").replace("(mx-22)/1.62","(mx-22)/1.72")
r("W_=Math.min(stage.clientWidth,480)","W_=Math.min(UI.clientWidth,480)");r("sag=16,H_=h+sag+42,y=u=>8+4*sag*u*(1-u),ss=stage.clientWidth;","sag=16,H_=h+sag+46,y=u=>8+4*sag*u*(1-u),ss=UI.clientWidth;")
r("left:calc(50% - 22px);bottom:-27px;","left:calc(50% - 22px);bottom:-31px;")
# ---- snack: una fila sola che scorre liscia, sopra e sotto insieme ----
r("tocca(e){giu=[e.clientX,e.clientY];tx=ax;ty=ay;},","tocca(e){giu=[e.clientX,e.clientY];tx=ax;ty=ay;},posa(sp,i){const n=N(i);nm=n;if(!gl)return;tex(i).then(t=>{if(!t||nm!==n||!sp.isConnected)return;t.forEach((x,k)=>{gl.activeTexture(gl.TEXTURE0+k);gl.bindTexture(gl.TEXTURE_2D,x);});ax=ay=0;T0=performance.now();ok=1;dis();c.style.transform='';if(c.previousSibling&&c.previousSibling.style)c.previousSibling.style.visibility='';sp.appendChild(c);sp.firstChild.style.visibility='hidden';});},leva(){if(c.previousSibling&&c.previousSibling.style)c.previousSibling.style.visibility='';c.remove();nm='';},")
r("tx=0,ty=0,ax=0,ay=0,giu=null;const N=","tx=0,ty=0,ax=0,ay=0,giu=null,T0=0;const N=")
r("Math.sin(n/1150)*.85,by=a?ty:Math.cos(n/1500)*.5","Math.sin((n-T0)/1150)*.85,by=a?ty:Math.sin((n-T0)/1500)*.5")
i=b.index("function zSnack(inP,back){");j=b.index("// in partita, prima del via e all'intervallo",i);_v=b[i:j]
_g=lambda a,z:_v[_v.index(a):_v.index(z,_v.index(a))]
_ef=_g("  const ef=(ic,n,l)","\n");_ht=_g("  o.innerHTML='<div class=\"ta\">","\n");_bo=_g("  const bott=()=>{","  const nomi=");_sc=_g("  // quello che da' in piu' si sceglie qui","  $('.bk').onclick=");_ma=_g("  const mangia=()=>{","  // quello che da' in piu'")
_bo=_bo.replace("o.remove();cpSpotE(","o.remove();vivo=0;cpSpotE(")
_ma=_ma.replace("pi.querySelectorAll('.vi').forEach(e=>za(e,[{opacity:.5},{opacity:0}],{duration:160,fill:'forwards'}));","ferma();for(const e of BI)if(!e.classList.contains('ci'))e.style.opacity=0;").replace("br=pi.getBoundingClientRect(),q=o.getBoundingClientRect(),","KK=zKr(o),br=zRe_(pi,o,KK),q={left:0,top:0},")
_sc=_sc.replace("if(ML)ML.fine();","ferma();C3.leva();").replace("tiles();mostra(0);bott();return;","scena();return;")
b=b[:i]+r"""function zSnack(inP,back){if(stage.querySelector('.zpz'))return;const C=zPro(zFix(CAR)),o=document.createElement('section'),EN=()=>inP?MATCH.energy*100:C.energy,pie=()=>EN()>=99.5,RI={boss:'mister',team:'squadra',fans:'tifosi',gf:'ragazza',spons:'sponsor'};C.sn=C.sn||{};let busy=false,vivo=1;
"""+_ef+r"""
  o.className='zpz';if(UI.style.zoom)o.style.zoom=UI.style.zoom;o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label','Snack');
"""+_ht+r"""
  for(const t of ['pointerdown','mousedown','touchstart','touchend','pointerup','click'])o.addEventListener(t,e=>e.stopPropagation());stage.appendChild(o);
  const $=s=>o.querySelector(s),pi=$('.pi'),nm=$('.nm'),sc=$('.sc'),cta=$('.cta'),mo=$('.mo b'),bar=$('.br i'),ene=()=>{const e=EN();bar.style.width=e+'%';bar.style.background=zEnergyCol(e);};mo.textContent=C.stars;ene();
  const chiudi=()=>{if(busy==='via')return;busy='via';za(o,[{transform:'none'},{transform:'translateY(102%)'}],{duration:300,easing:'cubic-bezier(.5,0,.75,.2)',fill:'both'});setTimeout(()=>{vivo=0;o.remove();},ZCALM?0:300);if(back)back();};
  const C3=zCibo3(o),n5=NRG.length,gir=k=>((k%n5)+n5)%n5,vic=(i,p)=>{let d=(i-p)%n5;if(d>n5/2)d-=n5;if(d<-n5/2)d+=n5;return d;};
"""+_bo+r"""
  // tutto dipende da un solo numero: dove si trova la fila (0 = primo cibo, 1 = secondo, .5 = a meta' strada)
  let P=ZSNI,V=0,BI=[],TI=[],MT=null,PSO=0,TW=90;
  const nomi=()=>{nm.innerHTML='<h2>'+NRG[ZSNI][0]+'</h2><div class="es">'+efs(ZSNI)+'</div>';},
    dise=()=>{const om=pi.querySelector('.om');BI.forEach((e,i)=>{const d=vic(i,P),a=Math.abs(d);if(a>1.75){if(e.style.visibility!=='hidden')e.style.visibility='hidden';return;}e.style.visibility='';e.style.transform='translate3d('+(d*PSO).toFixed(2)+'px,0,0) scale('+(1-.44*Math.min(1,a)).toFixed(4)+') rotate('+(d*6).toFixed(2)+'deg)';e.style.opacity=(a<1?1-.5*a:Math.max(0,.5-(a-1)*.75)).toFixed(3);e.style.zIndex=a<.5?2:1;});
      TI.forEach((e,i)=>{const d=vic(i,P),a=Math.abs(d),s=Math.max(0,1-a);e.style.transform='translate3d('+(d*TW).toFixed(2)+'px,'+(-9*s).toFixed(2)+'px,0) scale('+(.9+.12*s).toFixed(4)+')';e.style.setProperty('--s',s.toFixed(3));});
      const f=P-Math.round(P),a=Math.abs(f);nm.style.opacity=Math.max(0,1-a*2.3).toFixed(3);nm.style.transform='translate3d('+(-f*70).toFixed(2)+'px,0,0)';if(om){om.style.transform='translate3d(calc(-50% + '+(-f*PSO).toFixed(2)+'px),0,0) scale('+(1-.7*a).toFixed(3)+')';om.style.opacity=(1-1.3*a).toFixed(3);}
      const k=gir(Math.round(P));if(k!==ZSNI){ZSNI=k;nomi();bott();zTock(2+k*2,.13);zVib(5);BI.forEach((e,i)=>e.classList.toggle('ci',i===k));}},
    ferma=()=>{if(!MT)return;const m=MT;MT=null;P=m.a;V=0;dise();if(m.ok)m.ok();},
    vaiA=(a,ok)=>{const m=MT={a,ok};let t0=performance.now();const g=n=>{if(MT!==m||!vivo||!o.isConnected)return;const dt=Math.min(.034,(n-t0)/1000);t0=n;for(let k=0;k<4;k++){const h=dt/4;V+=((a-P)*150-V*21.5)*h;P+=V*h;}if(ZCALM||Math.abs(a-P)<.0015&&Math.abs(V)<.02){ferma();return;}dise();requestAnimationFrame(g);};requestAnimationFrame(g);},
    arrivo=()=>{P=ZSNI=gir(Math.round(P));dise();C3.posa(BI[ZSNI],ZSNI);},
    scena=()=>{pi.innerHTML='<i class="om"></i>'+NRG.map((n,i)=>'<span class="cb'+(i===ZSNI?' ci':'')+'"><img alt="" draggable="false" src="cibo_'+n[4]+'.webp" onerror="this.onerror=null;this.src=\''+ZIC[n[4]]+'\'"></span>').join('');BI=[...pi.querySelectorAll('.cb')];sc.className='sc fi';sc.innerHTML=NRG.map((n,i)=>{const p=nrgP(C,i),q=C.sn[i]||0;return '<button data-sn="'+i+'" class="'+(C.stars<p&&!q?'no':'')+'" aria-label="'+n[0]+'"><i class="lu"></i><span class="fo">'+zIco(n[4],56)+'</span><span class="pr">'+ZMON+p+'</span>'+(q?'<em>'+q+'</em>':'')+'</button>';}).join('');TI=[...sc.children];nm.style.opacity=nm.style.transform='';misu();nomi();bott();P=ZSNI;V=0;dise();C3.posa(BI[ZSNI],ZSNI);},
    misu=()=>{PSO=Math.max(150,o.clientWidth*.66);TW=o.clientWidth/4;for(const e of TI)e.style.width=TW-8+'px';};
  addEventListener('resize',function f(){if(!o.isConnected){removeEventListener('resize',f);return;}misu();dise();});
  // dito: la fila va dove va il dito, poi continua con la spinta che le hai dato e si posa
  const trascina=(el,pas)=>{let D=null;el.addEventListener('pointerdown',e=>{if(busy||!BI.length||!sc.classList.contains('fi')||e.target.closest('.bk'))return;MT=null;D={x:e.clientX,p:P,k:zKr(o),l:[[performance.now(),P]],m:0,t:e.target.closest('[data-sn]')};C3.tocca(e);try{el.setPointerCapture(e.pointerId);}catch(_){}});
      el.addEventListener('pointermove',e=>{if(!D)return;const E=e.getCoalescedEvents?e.getCoalescedEvents():[e],x=(E.length?E[E.length-1]:e).clientX,dx=(x-D.x)/D.k;D.m=Math.max(D.m,Math.abs(dx));P=D.p-dx/pas();const n=performance.now();D.l.push([n,P]);while(D.l.length>2&&n-D.l[0][0]>90)D.l.shift();if(!D.r){D.r=1;requestAnimationFrame(()=>{if(D)D.r=0;if(vivo)dise();});}});
      const su=e=>{if(!D)return;const d=D;D=null;if(d.m<7){const i=d.t?+d.t.dataset.sn:null;V=0;vaiA(i!=null&&e.type==='pointerup'?P+vic(i,P):Math.round(P),posato);return;}const n=performance.now(),a=d.l[0],z=d.l[d.l.length-1];V=n-z[0]>70?0:(z[1]-a[1])/Math.max(.012,(z[0]-a[0])/1000);V=Math.max(-16,Math.min(16,V));let A=Math.round(P+V*.17);A=Math.max(Math.floor(P)-3,Math.min(Math.ceil(P)+3,A));vaiA(A,posato);};
      el.addEventListener('pointerup',su);el.addEventListener('pointercancel',su);},
    posato=()=>{const k=ZSNI;arrivo();zTonf(.1);if(k!==gir(Math.round(P)))return;};
  trascina($('.ta'),()=>PSO);trascina(sc,()=>TW);
  // le monete volano dal portamonete al cibo
  const compra=()=>{const p=nrgP(C,ZSNI);if(busy||C.stars<p)return;ferma();const da=C.stars;C.stars-=p;C.sn[ZSNI]=(C.sn[ZSNI]||0)+1;carSave();busy=true;const KK=zKr(o),a=zRe_($('.mo svg'),o,KK),z=zRe_(pi,o,KK),n=Math.max(4,Math.min(12,p));zConta(mo,da,C.stars,n*50+200);const ci=pi.querySelector('.ci');
    for(let k=0;k<n;k++){const m=document.createElement('i');m.className='mz';m.innerHTML=ZMON;o.appendChild(m);const x0=a.left,y0=a.top,x1=z.left+z.width/2-13+Math.random()*50-25,y1=z.top+z.height*.5+Math.random()*30-15,w=za(m,[{transform:'translate('+x0+'px,'+y0+'px) scale(1)'},{transform:'translate('+(x0*.6+x1*.4)+'px,'+(y0+20)+'px) scale(1.25) rotateY(360deg)',offset:.4},{transform:'translate('+x1+'px,'+y1+'px) scale(.5) rotateY(800deg)'}],{delay:k*46,duration:420,fill:'both',easing:'ease-in'});const f=()=>{m.remove();zTin(k);za(ci,[{transform:'scale(1)'},{transform:'scale(1.06,.95)'},{transform:'none'}],{duration:130});};if(w)w.onfinish=f;else f();}
    setTimeout(()=>{if(!o.isConnected)return;busy=false;zTonf(.3);zVib(18);za(ci,[{transform:'scale(1)'},{transform:'scale(1.16,.86)',offset:.3},{transform:'scale(.95,1.08)',offset:.6},{transform:'none'}],{duration:320});TI.forEach((t,i)=>{const q=C.sn[i]||0;let e=t.querySelector('em');if(q&&!e){e=document.createElement('em');t.appendChild(e);}if(e)e.textContent=q;t.classList.toggle('no',C.stars<nrgP(C,i)&&!q);});bott();zPop(TI[ZSNI].querySelector('em'),0,{s:.2,y:0});zPop($('.ma'),0,{s:.7,y:6});},ZCALM?0:n*46+440);};
"""+_ma+_sc+r"""  $('.bk').onclick=()=>{if(busy)return;zTock(-3,.2);chiudi();};
  if(!(ZSNI in NRG))ZSNI=0;NRG.forEach((n,i)=>setTimeout(()=>zCbIm(n[4]),i*40));scena();
  za(o,[{transform:'translateY(100%)'},{transform:'none'}],{duration:420,easing:EO});{const c=BI[ZSNI].firstChild;za(c,[{transform:'translateY(-150%) rotate(-18deg)'},{transform:'translateY(5%) scale(1.1,.88)',offset:.55},{transform:'translateY(-3%) scale(.97,1.06)',offset:.78},{transform:'none'}],{delay:200,duration:560,easing:'ease-in'});}zTonf(.4,.5);TI.forEach((t,i)=>{const d=vic(i,P);zPop(t.querySelector('.fo'),260+Math.abs(d)*90,{s:.3,y:22});});}
"""+b[j:]
r(".zpz .ta{touch-action:none}",".zpz .ta,.zpz .sc.fi{touch-action:none}.zpz .cb{position:absolute;inset:6px 0 8%;display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);justify-items:center;pointer-events:none;will-change:transform,opacity;backface-visibility:hidden}.zpz .cb>*{grid-area:1/1;width:100%!important;height:100%!important;min-height:0;max-height:100%;max-width:min(250px,66vw);object-fit:contain;object-position:50% 100%}.zpz .cb canvas{position:static;will-change:transform}.zpz .nm{will-change:transform,opacity}.zpz .om{will-change:transform,opacity}.zpz .sc.fi{display:block;position:relative;height:clamp(104px,17.5vh,132px);padding:0;margin-top:14px;overflow:hidden;cursor:grab}.zpz .sc.fi>button{position:absolute;left:0;right:0;margin:0 auto;top:14px;bottom:6px;transition:none;background:#24603d;justify-content:center;will-change:transform;backface-visibility:hidden;--s:0}.zpz .sc.fi>button:active{transform:none}.zpz .sc.fi .lu{position:absolute;inset:0;border-radius:16px;background:#f7f3e3;opacity:var(--s)}.zpz .sc.fi .pr{position:relative;color:color-mix(in srgb,#0c2442 calc(var(--s)*100%),#fff)}.zpz .sc.fi .fo{height:clamp(46px,8.6vh,64px)}.zpz .sc.fi em{right:-2px;top:-6px}")
r("zScudo(g,34.5,19.5,6.6,Z,0);","zScudo(g,34,17.5,3.5,Z,0);")
r("const v=C.form[C.form.length-5+i];","const v=ZSTV===2?null:C.form[C.form.length-5+i];")
# ---- fila degli snack: mentre scorre si sposta soltanto, nulla viene ridisegnato ----
r("if(ok&&c.isConnected){const a=giu?1:0","if(ok&&c.isConnected&&!o._fe){const a=giu?1:0")
r("e.style.setProperty('--s',s.toFixed(3));","const q=e._q||(e._q=[e.querySelector('.lu'),e.querySelector('.pr.b')]);q[0].style.opacity=q[1].style.opacity=s.toFixed(3);")
r("+'<span class=\"pr\">'+ZMON+p+'</span>'+(q?'<em>'+q+'</em>':'')+'</button>';}).join('');TI=","+'<span class=\"pz\"><span class=\"pr\">'+ZMON+p+'</span><span class=\"pr b\">'+ZMON+p+'</span></span>'+(q?'<em>'+q+'</em>':'')+'</button>';}).join('');TI=") if False else None
i=b.index("sc.className='sc fi';");j=b.index("TI=[...sc.children];",i);_x=b[i:j];_y=_x.replace("<span class=\"pr\">'+ZMON+p+'</span>'","<span class=\"pz\"><span class=\"pr\">'+ZMON+p+'</span><span class=\"pr b\">'+ZMON+p+'</span></span>'");assert _x!=_y;b=b[:i]+_y+b[j:]
r("MT=null;D={x:e.clientX,","MT=null;o._fe=1;D={x:e.clientX,")
r("arrivo=()=>{P=ZSNI=","arrivo=()=>{o._fe=0;P=ZSNI=")
r("ferma=()=>{if(!MT)return;","ferma=()=>{o._fe=0;if(!MT)return;")
r("Math.round(P+V*.17)","Math.round(P+V*.12)")
r("opacity:var(--s)}.zpz .sc.fi .pr{position:relative;color:color-mix(in srgb,#0c2442 calc(var(--s)*100%),#fff)}.zpz .sc.fi .fo{height:clamp(46px,8.6vh,64px)}","opacity:0;will-change:opacity}.zpz .sc.fi .pz{position:relative;display:grid;margin-top:5px}.zpz .sc.fi .pr{grid-area:1/1;position:relative}.zpz .sc.fi .pr.b{color:#0c2442;opacity:0;will-change:opacity}.zpz .sc.fi .pr.b svg{visibility:hidden}.zpz .sc.fi .fo{flex:0 1 auto;height:clamp(44px,8.2vh,66px)}")
r("height:clamp(104px,17.5vh,132px);padding:0;margin-top:14px;","height:clamp(126px,21vh,158px);padding:0;margin-top:12px;")
r(".zpz .cb>*{grid-area:1/1;width:100%!important;height:100%!important;min-height:0;max-height:100%;max-width:min(250px,66vw);",".zpz .cb>*{grid-area:1/1;width:100%!important;height:100%!important;min-height:0;max-height:100%;max-width:min(330px,76%);")
# ---- intervallo senza stacchi: stesso anello prima, durante e dopo; lo stadio non si ridisegna piu' ----
r("const [L,R]=zCSide(),HT=!!(MATCH&&MATCH.halftime),key=[HT,","const [L,R]=zCSide(),key=[")
r("const w=CATEGORIA.split(' ');if(!HT)(w.length>1&&g.measureText(CATEGORIA).width>W*.2?w:[CATEGORIA]).forEach((s,i,A)=>g.fillText(s,W/2,ty+(i-(A.length-1)/2)*17));\n  COMM_TOP={key,f,k,","const w=CATEGORIA.split(' '),lb=w.length>1&&g.measureText(CATEGORIA).width>W*.2?w:[CATEGORIA];\n  COMM_TOP={key,f,k,lb,ty,")
r("function zPausa(Lo,sL,sR,n){","""// scritta della categoria: sfuma, non compare
function zCatL(a){const T=COMM_TOP;if(!T||a<=0)return;ctx.save();ctx.globalAlpha=a;ctx.font='600 15px '+CFONT;ctx.fillStyle='rgba(255,255,255,.86)';ctx.textAlign='center';ctx.textBaseline='middle';T.lb.forEach((s,i,A)=>ctx.fillText(s,W/2,T.ty+(i-(A.length-1)/2)*17));ctx.restore();}
function zAnello(S_,R,m,al,n){const r=R*.92,N='#0c2442',CR='#f7f3e3',A=m=>-Math.PI/2+Math.PI*2*zCl(m/(MATCH.xt?120:90),0,1);if(al<=0)return;ctx.save();ctx.globalAlpha=al;
  ctx.lineWidth=R*.1;ctx.strokeStyle='rgba(10,34,21,.42)';ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();ctx.strokeStyle='rgba(255,255,255,.25)';ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();
  if(m>.05){ctx.lineCap='round';ctx.strokeStyle='#ffd65a';ctx.beginPath();ctx.arc(0,0,r,-Math.PI/2,A(m));ctx.stroke();ctx.lineCap='butt';}
  ctx.strokeStyle='rgba(255,255,255,.7)';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(0,r-R*.05);ctx.lineTo(0,r+R*.05);ctx.stroke();
  for(const e of S_.ev){const k=zCl((m-e.m+.6)/2,0,1);if(k<=0)continue;const a=A(e.m),x=Math.cos(a)*r,y=Math.sin(a)*r;if(e.me){ctx.fillStyle=N;ctx.beginPath();ctx.arc(x,y,2.6*k,0,7);ctx.fill();}else{ctx.fillStyle=N;ctx.beginPath();ctx.arc(x,y,R*.095*k,0,7);ctx.fill();ctx.fillStyle=CR;ctx.beginPath();ctx.arc(x,y,R*.08*k,0,7);ctx.fill();ctx.fillStyle=e.k.shirt;ctx.beginPath();ctx.arc(x,y,R*.06*k,0,7);ctx.fill();}}
  const a=A(m);ctx.textBaseline='middle';zBallDraw(ctx,Math.cos(a)*r,Math.sin(a)*r,R*.115,m*.9+n/900);ctx.textBaseline='middle';ctx.restore();}
function zPausa(Lo,sL,sR,n){""")
i=b.index("AN_=()=>{const R=Lo.R");j=b.index("MI_=()=>",i)
b=b[:i]+"AN_=()=>{const a=ss((u-.95)/.4),g=ss((u-1.15)/.65);if(a<=0)return;ctx.save();ctx.translate(Lo.cx,Lo.cy);zAnello(S_,Lo.R,45*g,a,n);ctx.restore();},"+b[j:]
# uscita del primo tempo: anello e disco si ritirano sotto al risultato
r("  if(u<1.16){const e=E(0),q_=","  zCatL(u<0?1-zCl(t/.25,0,1):zCl((u-1.35)/.5,0,1));\n  if(u<0&&t<.34&&!ZCALM){const v=t/.34,z=Math.max(0,1+.35*v-1.35*v*v*v),D=Lo.R*.72;ctx.save();ctx.translate(Lo.cx,Lo.cy);ctx.scale(z,z);zAnello(S_,Lo.R,S_.min,1-v*v,n);ctx.fillStyle='rgba(6,24,14,.34)';ctx.beginPath();ctx.arc(0,6,D,0,7);ctx.fill();ctx.fillStyle='#0c2442';ctx.beginPath();ctx.arc(0,0,D,0,7);ctx.fill();ctx.save();ctx.clip();ctx.fillStyle='rgba(0,0,0,.18)';ctx.beginPath();ctx.rect(-D-2,-D-2,2*D+4,2*D+4);ctx.moveTo(D,-D*.075);ctx.arc(0,-D*.075,D,0,6.2832);ctx.fill('evenodd');ctx.restore();ctx.restore();}\n  if(u<1.16){const e=E(0),q_=")
r("ctx.fillStyle='rgba(6,24,14,.34)';P(7);ctx.fill();ctx.fillStyle=u>.5?","ctx.fillStyle='rgba(6,24,14,.34)';P(7+(6/sg_-7)*ss((u-.9)/.5));ctx.fill();ctx.fillStyle=u>.5?")
r("S_.hx=0;S_.hb=[];S_.ht0=null;MATCH.halftime=false;","S_.hx=0;S_.hb=[];S_.ht0=null;S_.seen=-1e9;S_.min=45;MATCH.halftime=false;")
r("}else zPausa(Lo,sL,sR,n);\n","zCatL(1);}else zPausa(Lo,sL,sR,n);\n")
r("MATCH.halftime=false;sfx('fischio');addLine('Inizia il secondo tempo','n',45);return;}","MATCH.halftime=false;sfx('fischio');addLine('Inizia il secondo tempo','n',45);}")
r(".zpz .sc.fi .fo{flex:0 1 auto;height:clamp(44px,8.2vh,66px)}",".zpz .sc.fi .fo{flex:0 1 auto;min-height:0;grid-template-rows:minmax(0,1fr);height:clamp(44px,8.2vh,66px)}.zpz .sc.fi .fo>*{min-height:0;max-height:100%}.zpz .sc.fi .pz{flex:none}.zpz .es{flex-wrap:nowrap!important}.zpz .es:has(>:nth-child(3)){gap:5px!important}.zpz .es:has(>:nth-child(3))>*{padding-left:7px!important;padding-right:9px!important;gap:3px!important;font-size:clamp(13px,3.9vw,17px)!important;white-space:nowrap}")
r(".zpz .sc.fi .fo{flex:0 1 auto;min-height:0;grid-template-rows:minmax(0,1fr);height:clamp(44px,8.2vh,66px)}",".zpz .sc.fi>button{padding:9px 5px 11px}.zpz .sc.fi .fo{flex:1 1 0;min-height:0;grid-template:minmax(0,1fr)/minmax(0,1fr);height:auto}.zpz .sc.fi .fo>*{width:100%!important;max-width:100%}")
r("font-size:clamp(13px,3.9vw,17px)!important;white-space:nowrap}","font-size:clamp(13px,3.9vw,17px)!important;white-space:nowrap}@media(max-width:345px){.zpz .es:has(>:nth-child(3)) .ef img,.zpz .es:has(>:nth-child(3)) .ef svg{width:24px!important;height:24px!important}.zpz .es:has(>:nth-child(3)) .ef small{font-size:14px}.zpz .es:has(>:nth-child(3)) .ef b{font-size:17px}}")
# ---- nome lunghissimo nella pagina giocatore: prima si stringe, poi resta il cognome, mai i puntini ----
r("function zAtt(){","function zTit(){const h=UI.querySelector('.hxhd h1');if(!h)return;h.style.fontSize='';const k=()=>h.clientWidth/h.scrollWidth;if(k()<.82&&CAR&&CAR.last&&CAR.last.trim())h.textContent=CAR.last.trim();const q=k();if(q<1){h.style.textOverflow='clip';h.style.fontSize=(parseFloat(getComputedStyle(h).fontSize)*q*.985).toFixed(1)+'px';}}\nfunction zAtt(){zTit();")
# ================= V147 · TROFEI APRIBILI: classifica o tabellone, calendario, numeri miei =================
# numeri separati per competizione (l campionato, c/e/n/p coppe)
r("function zStatAdd(C,g,a,p,r){for(const s of [C.ss,C.tot]){","""// numeri di ogni competizione: x=1 se la stagione era gia' iniziata prima di questa novita'
function zScO(C,k){if(!C.sc||C.scY!==C.year){const b=C.hb||{},q={};let n=0;for(const e in ZSTAT0()){q[e]=(C.ss[e]||0)-(b[e]||0);n+=e==='apps'?q[e]:0;}C.sc=n>0?{x:1,l:q}:{};C.scY=C.year;}return C.sc[k]||(C.sc[k]=ZSTAT0());}
function zStatAdd(C,g,a,p,r,k){zScO(C,'l');const q_=zScO(C,k||'l');(q_.f=q_.f||[]).push(+r.toFixed(1));if(q_.f.length>5)q_.f.shift();for(const s of [C.ss,C.tot,q_]){""")
r("zStatAdd(C,goals,ass,passes,rating);if(nat)","zStatAdd(C,goals,ass,passes,rating,x?x.c:'l');if(nat)")
r("const z=C.xm&&C.xm.c==='n'?[C.rec,C.ss,C.nz]:[C.rec,C.ss];z.forEach(","const z=C.xm&&C.xm.c==='n'?[C.rec,C.ss,C.nz]:[C.rec,C.ss];z.push(zScO(C,C.xm?C.xm.c:'l'));z.forEach(")
r("else if(z<80&&z>(C.ss.rg||0))C.ss.rg=z;","else if(z<80&&z>(C.ss.rg||0))C.ss.rg=z;if(M.type!=='E'&&z<80){const q=zScO(C,C.xm?C.xm.c:'l');q.rg=Math.max(q.rg||0,z);}")
r("function cpTransfer(C,club,cat){","function cpTransfer(C,club,cat){if(C.endK!==C.year)C.jr=[C.round,C.club];")
r("C.round=0;C.xm=null;C.xmD=0;C.jan=0;C.ssA=[];cpCups(C);}","C.round=0;C.xm=null;C.xmD=0;C.jan=0;C.jr=null;C.ssA=[];cpCups(C);}")
r("function cpTro(C,t,club){(C.pal=C.pal||[]).push([C.year,club||C.club,t]);}","""function cpTro(C,t,club,c){const e=[C.year,club||C.club,t];try{const a=c?zArcC(C,c):zArcL(C);if(a)e.push(a);}catch(x){}(C.pal=C.pal||[]).push(e);}
// archivio di un campionato: classifica finale, le mie partite, i miei numeri
function zArcL(C){if(!LGO.includes(C.cat))return null;const j=C.jr,cal=[];C.fx.forEach((f,i)=>{const me=j&&i<j[0]?j[1]:C.club,g=f.games.find(g=>g.h===me||g.a===me);if(g&&g.hg!=null){const h=g.h===me;cal.push([i+1,f.date,h?1:0,h?g.a:g.h,h?g.hg:g.ag,h?g.ag:g.hg]);}});
  return {t:'l',k:C.cat,T:carTableRows().map(t=>[t.name,t.g,t.v,t.n,t.p,t.pt]),cal,s:zScO(C,'l')};}
// archivio di una coppa: il mio cammino e' quello vero, attorno il resto del tabellone
function zArcC(C,c){if(!c.log||!c.log.length)return null;const me=c.me,tie=[];for(const l of c.log){const n=l[0].split(',')[0],h=l[1]===me,o=h?l[2]:l[1],m=h?l[3]:l[4],q=h?l[4]:l[3],z=tie[tie.length-1];if(z&&z.n===n&&z.o===o){z.m+=m;z.q+=q;z.p=l[5]||z.p;}else tie.push({n,o,m,q,p:l[5]||0});}
  const R=tie.length,us=new Set([me,...tie.map(t=>t.o)]),mix=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]];}return a;},P=mix(c.pool.filter(n=>!us.has(n))),XL=c.id==='n'?NAZ.map(n=>n.N):[].concat(...LGO.map(k=>C.lg[k])),nx=()=>{let n=P.pop();while(n&&us.has(n))n=P.pop();if(!n)n=XL.find(q=>!us.has(q));us.add(n);return n;},br=tie.map(()=>[]);
  const sub=(W_,d)=>{if(d<0)return;const T=W_===me?tie[d]:null,X=T?T.o:nx(),up=Math.random()<.5,A=up?W_:X,B=up?X:W_;sub(A,d-1);sub(B,d-1);let w,l,p=0;if(T){w=T.m;l=T.q;p=T.p?1:0;}else if(Math.random()<.14){w=l=Math.random()*3|0;p=1;}else{w=1+(Math.random()*3|0);l=Math.random()*w|0;}br[d].push([A,B,up?w:l,up?l:w,p?(up?1:2):0]);};sub(me,R-1);
  return {t:'c',me,rn:tie.map(t=>t.n),br,cal:c.log.map(l=>[l[0],0,l[1]===me?1:0,l[1]===me?l[2]:l[1],l[1]===me?l[3]:l[4],l[1]===me?l[4]:l[3],l[5]||0]),s:C.sc&&C.sc.x&&!(C.sc[c.id]&&c.log.length<=C.sc[c.id].apps)?null:zScO(C,c.id)};}
// trofei vinti prima: se la stagione e' ancora in corso si recupera tutto
function zTroV(C){for(const p of C.pal||[]){if(p[3]||p[0]!==C.year)continue;try{const c=(C.cups||[]).find(q=>q.win&&q.nm===p[2]&&q.id!=='p');if(c)p[3]=zArcC(C,c);else if(p[2]===C.cat&&C.endK===C.year&&C.mvK!==C.year)p[3]=zArcL(C);}catch(e){}}}
const zTroH=(C,p)=>(C.hist||[]).find(h=>h[0]===p[0]&&h[1]===p[1])||(C.hist||[]).find(h=>h[0]===p[0]),zTroOk=(C,p)=>!!(p[3]||zTroH(C,p));
const zCod=n=>{if(ZNN[n])return ZNN[n].f;const w=n.replace(/^(FC|AC|US|ASD|SS)\\s+/i,'').split(/[\\s']+/).filter(Boolean),m=/^(MONTE|CASTEL|PIEVE|SERRA)(?=..)/.exec(n);return (w.length>1?w.slice(0,3).map(q=>q[0]).join(''):m?n[0]+n.slice(m[0].length,m[0].length+2):n.slice(0,3)).toUpperCase();};
const ZRNP={Ottavi:'Ottavi',Quarti:'Quarti',Semifinale:'Semifinali',Finale:'Finale'};
function zTabel(a){return '<div class="ztab" style="--c:'+a.br.length+'"><svg></svg>'+a.br.map((L,r)=>'<div class="tc" data-r="'+r+'"><small>'+(ZRNP[a.rn[r]]||a.rn[r])+'</small><div>'+L.map(m=>{const w=m[4]?m[4]-1:m[2]>m[3]?0:1,io=m[0]===a.me||m[1]===a.me;return '<div class="tm'+(io?' io':'')+'">'+[0,1].map(i=>'<span class="'+(i===w?'w':'')+(m[i]===a.me?' me':'')+'"><canvas data-tc="'+esc(m[i])+'"></canvas><b>'+zCod(m[i])+'</b><em>'+m[2+i]+'</em></span>').join('')+(m[4]?'<i>rig.</i>':'')+'</div>';}).join('')+'</div></div>').join('')+'</div>';}
function zTabDis(da){const B=UI.querySelector('.ztab');if(!B)return;const pos=e=>{let x=0,y=0;for(let q=e;q&&q!==B;q=q.offsetParent){x+=q.offsetLeft;y+=q.offsetTop;}return [x,y,e.offsetWidth,e.offsetHeight];};
  const CO=[...B.querySelectorAll('.tc')].map(c=>[...c.querySelectorAll('.tm')]),v=B.querySelector('svg');v.setAttribute('viewBox','0 0 '+B.offsetWidth+' '+B.offsetHeight);let h='',io='';for(let r=1;r<CO.length;r++)CO[r].forEach((m,i)=>{const [x,y,w,hh]=pos(m);[0,1].forEach(k=>{const s=CO[r-1][i*2+k];if(!s)return;const [a,b,c,d]=pos(s),x0=a+c,y0=b+d/2,x1=x,y1=y+hh*(k?.73:.27),xm=(x0+x1)/2,p='<path pathLength="1" data-r="'+r+'" class="'+(s.classList.contains('io')?'io':'')+'" d="M'+x0+' '+y0+'H'+xm+'V'+y1+'H'+x1+'"/>';if(s.classList.contains('io'))io+=p;else h+=p;});});v.innerHTML=h+io;
  const d=Math.min(3,window.devicePixelRatio||1);for(const c of B.querySelectorAll('canvas')){const t=carTeam(c.dataset.tc),N=ZNN[c.dataset.tc],go=()=>{c.width=22*d;c.height=25*d;const g=c.getContext('2d');g.scale(d,d);zCrest(g,11,11.6,10.5,N||t);};go();if(N){const im=zBIm(N.c);if(!im.complete)im.addEventListener('load',go);}}
  if(ZCALM)return;const q=da?60:330;CO.forEach((L,r)=>{L.forEach((m,i)=>zPop(m,q+r*190+i*26,{s:.5,y:12,d:360}));setTimeout(()=>{if(B.isConnected)zTock(4+r*4,.2);},q+r*190);});for(const p of v.children)za(p,[{strokeDashoffset:1},{strokeDashoffset:0}],{delay:q-60+p.dataset.r*190,duration:260,fill:'backwards',easing:'ease-out'});
  const f=CO[CO.length-1][0];setTimeout(()=>{if(f&&f.isConnected){zTonf(.4);zVib(16);za(f,[{transform:'scale(1)'},{transform:'scale(1.16)',offset:.35},{transform:'scale(.97)',offset:.7},{transform:'none'}],{duration:460});}},q+CO.length*190+160);}
// numeri della competizione, con lo stesso aspetto della pagina statistiche
function zTroSt(C,s,h){if(!s){const b=(ic,v,l)=>'<div class="bg">'+zIco(ic,46)+'<b data-n="'+v+'">'+v+'</b><small>'+l+'</small></div>';return '<div class="ztst"><div class="zs3">'+b('squadra',h[3],'Presenze')+b('pallone',h[4],'Gol')+b('sc1',h[5],'Assist')+'</div></div>';}
  const o=ZSTV;ZSTV=0;let x='';try{const d=document.createElement('div');d.innerHTML=zPgStat({ss:s,hb:{},form:s.f||[],naz:C.naz});const e=d.firstChild;e.querySelector('.zsg').remove();x=e.innerHTML;}finally{ZSTV=o;}return '<div class="ztst">'+x+'</div>';}
function zTrofeo(i,k,da){st='hub';const C=CAR,p=C.pal[i],a=p[3],H_=zTroH(C,p),E=a?[[a.t==='l'?'Classifica':'Tabellone','t'],['Calendario','c'],...(a.s||H_?[['Statistiche','s']]:[])]:[['Statistiche','s']];k=Math.min(k||0,E.length-1);const w=E[k][1];let h='';
  if(w==='t')h=a.t==='l'?zClassi({cat:a.k,club:p[1],_T:a.T.map(([name,g,v,n,p_,pt])=>({name,g,v,n,p:p_,pt}))}):zTabel(a);
  else if(w==='c')h='<div class="zc tight">'+a.cal.map(l=>{const e=l[4]-l[5]||(l[6]||0);return '<div class="zcl2"><small>'+(a.t==='l'?l[0]+' · '+chDateStr(l[1]):l[0])+'</small><b>'+(l[2]?'':'a ')+cpNm(l[3])+'</b><em class="'+(e>0?'v':e<0?'p':'n')+'">'+(l[2]?l[4]+' – '+l[5]:l[5]+' – '+l[4])+(l[6]?' rig.':'')+'</em></div>';}).join('')+'</div>';
  else h=zTroSt(C,a&&a.s,H_);
  frame(zHead(esc(p[2]),cpNm(p[1])+' · anno '+p[0],'zBack')+(E.length>1?'<div class="ztb'+(E.length===2?' two':'')+'">'+E.map((t,j)=>'<button data-tt="'+j+'"'+(j===k?' class="on"':'')+'>'+t[0]+'</button>').join('')+'</div>':'')+h);
  const z=UI.querySelector('.zem');if(z){z.classList.remove('zpl');z.firstElementChild.innerHTML=zIco(troI(p[2]),60);}
  zOn('zBack',carHome);for(const e of UI.querySelectorAll('[data-tt]'))e.onclick=()=>{const v=+e.dataset.tt;if(v===k)return;zTock(v*5,.24);zVib(8);ZSY.y=0;zTrofeo(i,v,1);};
  if(da){const s=UI.querySelector('.zsheet');for(const a of s.getAnimations({subtree:true}))a.finish();for(const g of UI.querySelectorAll('.zghost'))g.remove();}
  if(w==='t'&&a.t==='c'){zTabDis(da);return;}if(ZCALM)return;const q0=da?0:300;
  if(w==='s'){[...UI.querySelectorAll('.ztst .bg,.ztst .zsv>*,.ztst .zs4>div')].forEach((e,j)=>{zPop(e,q0+j*55,{s:.45,y:20,d:430});if(j<3)zTock(j*4,.2,(q0+j*55)/1000);const n=e.querySelector(':scope>b[data-n]');if(n)setTimeout(()=>zConta(n,0,+n.dataset.n,520),q0+50+j*55);});return;}
  [...UI.querySelectorAll(w==='t'?'.zt tr':'.zcl2')].slice(0,18).forEach((e,j)=>za(e,[{opacity:0,transform:'translateX('+(w==='t'?-36:36)+'px)'},{opacity:1,transform:'translateX('+(w==='t'?4:-4)+'px)',offset:.65},{opacity:1,transform:'none'}],{delay:q0+j*26,duration:300}));const m=UI.querySelector('.zt .me'),b=m&&m.closest('.zbd');if(b)b.scrollTop=Math.max(0,m.offsetTop-b.clientHeight/2);}""")
r("cpTro(C,c.nm,c.me);","cpTro(C,c.nm,c.me,c);")
r("function zClassi(C){const T=carTableRows(),","function zClassi(C){const T=C._T||carTableRows(),")
r("P.map(p=>'<div>'+zIco(troI(p[2]),64)","P.map((p,i)=>'<div'+(zTroOk(C,p)?' class=\"tp\" role=\"button\" data-tro=\"'+(P.length-1-i)+'\"':'')+'>'+zIco(troI(p[2]),64)")
r("else{const P=(C.pal||[]).slice().reverse();","else{zTroV(C);const P=(C.pal||[]).slice().reverse();")
r("function zPgOn(C){zNzDis(C);","function zPgOn(C){zNzDis(C);for(const e of UI.querySelectorAll('[data-tro]'))e.onclick=()=>{zVib(10);zTrofeo(+e.dataset.tro,0);};")
r("#ui .zatt>*{visibility:hidden}","""#ui .zatt>*{visibility:hidden}
#ui .zbh .tp{cursor:pointer;box-shadow:inset 0 -4px 0 rgba(0,0,0,.18);transition:transform .12s}#ui .zbh .tp:active{transform:scale(.93)}
#ui .ztst{padding:6px 2px;--ink2:rgba(255,255,255,.74);--green:#83e58d;--gold:#ffcf5c;--red:#ff8468}#ui .ztst .zsv{margin:18px 4px}
#ui .ztab{position:relative;display:grid;grid-template-columns:repeat(var(--c),minmax(0,1fr));gap:clamp(9px,3vw,16px);height:clamp(396px,62vh,560px);color:#fff}
#ui .ztab svg{position:absolute;inset:0;width:100%;height:100%;fill:none;stroke:rgba(255,255,255,.28);stroke-width:2;pointer-events:none}#ui .ztab path{stroke-dasharray:1}#ui .ztab path.io{stroke:#ffcf5c;stroke-width:3}
#ui .tc{display:flex;flex-direction:column;min-width:0}#ui .tc>small{font:600 14px/1 var(--B);text-align:center;opacity:.8;padding:2px 0 6px}#ui .tc>div{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:space-around}
#ui .tm{position:relative;background:#24603d;border-radius:9px;overflow:hidden}#ui .tm.io{box-shadow:0 0 0 2px #ffcf5c}
#ui .tm span{display:flex;align-items:center;gap:4px;height:23px;padding:0 7px 0 4px;opacity:.6}#ui .tm span+span{border-top:1px solid rgba(0,0,0,.16)}#ui .tm span.w{opacity:1}#ui .tm span.me{background:var(--terra);opacity:1}
#ui .tm canvas{position:static;flex:none;width:18px;height:20.5px}#ui .tm b{flex:1;min-width:0;font:400 14px/1 var(--T);letter-spacing:.02em}#ui .tm em{font:400 15px/1 var(--T);font-style:normal}
#ui .tm>i{position:absolute;right:19px;top:50%;transform:translateY(-50%);font:600 10.5px/1 var(--B);font-style:normal;background:#0f3d25;border-radius:5px;padding:2px 3px}
#ui .ztab[style*="--c:3"] .tm span{height:34px;gap:6px}#ui .ztab[style*="--c:3"] .tm canvas{width:24px;height:27.300px}#ui .ztab[style*="--c:3"] .tm b,#ui .ztab[style*="--c:3"] .tm em{font-size:18px}
""")
r("zCrest(g,11,11.6,10.5,N||t);","zCrest(g,11,11.6,10.5,N?{name:c.dataset.tc}:t);")
r("function zTabDis(da){const B=UI.querySelector('.ztab');if(!B)return;","function zTabDis(da){const B=UI.querySelector('.ztab');if(!B)return;{const z=B.closest('.zbd'),n=B.querySelectorAll('.tc:first-of-type .tm').length||1;if(z){const cs=getComputedStyle(z),H_=Math.max(24+n*39,Math.min(620,z.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-6));B.style.height=H_+'px';B.style.setProperty('--rh',Math.min(n>4?25:38,((H_-24)/n-5)/2).toFixed(1)+'px');}}")
r("  const z=UI.querySelector('.zem');if(z){z.classList.remove('zpl');","  {const s=UI.querySelector('.zsheet');if(s)s.classList.add('ztf');}const z=UI.querySelector('.zem');if(z){z.classList.remove('zpl');")
r("height:clamp(396px,62vh,560px);color:#fff}","height:396px;color:#fff}#ui .ztf .zbd{flex:1 1 3000px}#ui .ztf .ztst{margin:auto 0}#ui .ztf .zcl2{grid-template-columns:132px 1fr auto}")
r("#ui .tm span{display:flex;align-items:center;gap:4px;height:23px;","#ui .tm span{display:flex!important;width:100%;box-sizing:border-box;align-items:center;gap:4px;height:var(--rh,23px);")
r("#ui .ztab[style*=\"--c:3\"] .tm span{height:34px;gap:6px}","#ui .ztab[style*=\"--c:3\"] .tm span{gap:6px}")
r("Math.max(24+n*39,","Math.max(28+n*34,")
r("((H_-24)/n-5)/2)","((H_-28)/n-6)/2)")
r("#ui .tm span{display:flex!important;","#ui .tm span{flex:none;line-height:1;display:flex!important;overflow:hidden;")
r("#ui .tm b{flex:1;","#ui .tm b{flex:1;text-align:left;")
r("#ui .tm>i{position:absolute;right:19px;","#ui .tm>i{position:absolute;right:20px;")
r("font:600 10.5px/1 var(--B);font-style:normal;background:#0f3d25;border-radius:5px;padding:2px 3px}","font:600 10px/1 var(--B);font-style:normal;background:#0f3d25;color:#ffcf5c;border-radius:5px;padding:1px 3px 2px}")
b=b.replace('class="tm\'+(io?','class="tbm\'+(io?').replace("querySelectorAll('.tm')","querySelectorAll('.tbm')").replace(".tc:first-of-type .tm'",".tc:first-of-type .tbm'").replace("#ui .tm{position:relative;background:#24603d","#ui .tbm{position:relative;display:flow-root;background:#24603d").replace("#ui .tm","#ui .tbm").replace('"--c:3"] .tm','"--c:3"] .tbm').replace("#ui .tbm span{flex:none;","#ui .tbm span{margin:0!important;min-width:0;flex:none;")
r('#ui .ztab[style*="--c:3"] .tbm span{gap:6px}','#ui .ztab[style*="--c: 4"] .tbm>i,#ui .ztab[style*="--c:4"] .tbm>i{right:17px;font-size:8.500px;padding:1px 2px 2px}#ui .ztab[style*="--c:4"] .tbm b,#ui .ztab[style*="--c: 4"] .tbm b{font-size:13px}#ui .ztab[style*="--c:3"] .tbm span{gap:6px}')
b=b.replace('#ui .ztab[style*="--c:3"]','#ui .ztab.c3').replace('#ui .ztab[style*="--c:4"]','#ui .ztab.c4').replace('#ui .ztab[style*="--c: 4"] .tbm>i,','').replace(',#ui .ztab[style*="--c: 4"] .tbm b','')
r("""'<div class="ztab" style=""","""'<div class="ztab c'+a.br.length+'" style=""")
# ================= V148 · pulsante SFIDE a freccia e bacheca dei trofei (segnaposto) =================
import os as _os
_js=open('g102/sfide.js',encoding='utf8').read().replace('<g class="cv"><use href="#zfv"/></g>','').replace('<g class="mo">','<g class="mo mo_">')
_css=open('g102/sfide.css',encoding='utf8').read()
r("function showCareerMenu(){",_js+"\nfunction showCareerMenu(){")
r("#ui .zfil .zi-b{width:min(calc(100% - 40px),340px);flex:none}","#ui .zfil .zi-b{width:min(calc(100% - 40px),340px);flex:none}\n"+_css)
# V149 · Sfide nel menu principale al posto di Impostazioni, che diventa un'icona nell'angolo
r("+btn('mSingle','i3','Impostazioni','Difficoltà e volume')+'</nav></div>';","+btn('mSfi','i4','Sfide','Le grandi imprese')+'</nav><button class=\"zmi\" id=\"mSingle\" aria-label=\"Impostazioni\"><svg viewBox=\"0 0 40 40\" aria-hidden=\"true\"><path fill-rule=\"evenodd\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\" d=\"M32.61 16.10L37.68 16.60L37.68 23.40L32.61 23.90L31.68 26.16L34.90 30.10L30.10 34.90L26.16 31.68L23.90 32.61L23.40 37.68L16.60 37.68L16.10 32.61L13.84 31.68L9.90 34.90L5.10 30.10L8.32 26.16L7.39 23.90L2.32 23.40L2.32 16.60L7.39 16.10L8.32 13.84L5.10 9.90L9.90 5.10L13.84 8.32L16.10 7.39L16.60 2.32L23.40 2.32L23.90 7.39L26.16 8.32L30.10 5.10L34.90 9.90L31.68 13.84zM20 13.8a6.2 6.2 0 1 0 0 12.4a6.2 6.2 0 1 0 0-12.4z\"/></svg></button></div>';")
r("i3:ZIC.imp3}[icon]","i3:ZIC.imp3,i4:ZIC.coppa3}[icon]")
r("zOn('mSingle',zImpApri);}","zOn('mSingle',()=>{SND.tasto(0);zImpApri();});zOn('mSfi',zSfApri);}")

# ================= V150 · numero di maglia: scelto appena firmi, sulla maglia stesa =================
r("function zPanno(",open('g102/numero.js',encoding='utf8').read()+"\nfunction zPanno(")
r("  // mollette\n","  if(ok)zNumM(g,x,y,m,K,zNm(s));\n  // mollette\n")
i=b.index("  frame(zHead('Contratto firmato','',null)");j=b.index("function carNews(",i);b=b[:i]+"  zMagV(tm,zTitleCase(club)+' · Terza Categoria',()=>carNews('Il '+zTitleCase(club)+' punta su '+(CAR.first+' '+CAR.last).trim()+', '+CAR.age+' anni. Il mister: «Ho grandi aspettative».',carHome));}\n"+b[j:]
r("#ui .zmi{all:unset;",open('g102/numero.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")

# ================= V152 · Zaire-Brasile giocabile =================
r("function zPanno(",open('g102/zaire.js',encoding='utf8').read()+"\nfunction zPanno(")
r("#ui .zmi{all:unset;",open('g102/zaire.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
r("+vv+kit.shirt+","+vv+(kit.sk?kit.sk(v):'')+kit.shirt+")
r("g.drawImage(img,q[0],q[1],CW,CH,0,0,CW,CH);\n  const TM","g.drawImage(img,q[0],q[1],CW,CH,0,0,CW,CH);if(kit.sk)zPelle(g,CW,CH,kit.sk(v));\n  const TM")
r("anim+=dt;if(st==='sched'){","anim+=dt;if(st==='scena'){zZaUp(dt);return;}if(st==='sched'){")
r("  if(st==='comm'||st==='final'){commTap(p);return;}","  if(st==='scena'){if(M.zz.t>.6)zZaRiparti();return;}\n  if(st==='comm'||st==='final'){commTap(p);return;}")
r("pitchLayer(()=>{drawPitch();drawOwnGoal();","pitchLayer(()=>{drawPitch();if(ZSD)zPista();drawOwnGoal();",2)
r("  if(zs>0)ctx.restore();\n  drawWeatherFX(false);","  if(st==='scena')zZaSopra();\n  if(zs>0)ctx.restore();\n  if(st==='scena'){drawHUD();drawRibbon();return;}\n  drawWeatherFX(false);")
r("if(MATCH.chainMin>0&&zPiena())","if(!ZSD&&MATCH.chainMin>0&&zPiena())")
r("if(zc!=null&&MATCH.plan&&","if(!ZSD&&zc!=null&&MATCH.plan&&")
r("if(due&&MATCH.wr===1&&","if(!ZSD&&due&&MATCH.wr===1&&")
r("if(!due&&!MATCH.off&&MATCH.wr===3","if(!ZSD&&!due&&!MATCH.off&&MATCH.wr===3")
r("if(due&&zPiena())due=false;","if(!ZSD&&due&&zPiena())due=false;")
r("if(Math.random()<pg)MATCH.queued.push({text:'GOL!',team:'a',goal:true})","if(!ZSD&&Math.random()<pg)MATCH.queued.push({text:'GOL!',team:'a',goal:true})")
r("if(Math.random()<pg)MATCH.queued.push({text:'GOL!',team,goal:true})","if(!ZSD&&Math.random()<pg)MATCH.queued.push({text:'GOL!',team,goal:true})")
r("if(m>=(MATCH.xt?120:90)){","if(m>=(MATCH.xt?120:90)&&!(ZSD&&(MATCH.plan&&MATCH.plan.length||MATCH.chainMin>0||MATCH.pending))){if(ZSD)setTimeout(()=>{if(ZSD)zZaFine(score.h>=score.a);},1300);")
r("if(r<(near?0.3:0.25)){score.a++;","if(!ZSD&&r<(near?0.3:0.25)){score.a++;")
r("else if(fy!=null&&fy<38&&!zPiena()){","else if(fy!=null&&fy<38&&(ZSD||!zPiena())){")
r("  cpAfter(r);res=null;","  cpAfter(r);if(ZSD)zZaDopo(r);res=null;")
r("const zRel=()=>ZPV?ZPVR:","const zRel=()=>ZSD?100:ZPV?ZPVR:")
r("zPiena=()=>MATCH&&","zPiena=()=>!!ZSD||MATCH&&")
r("function zPvFine(){","function zPvFine(){if(ZSD)return;")
r("const w=CATEGORIA.split(' '),lb=w.length>1","const w=CATEGORIA.split(' '),lb=ZSD?['Mondiale','1974']:w.length>1")
r("  else if(fin){ctx.font='600 19px '","  else if(fin&&ZSD){}\n  else if(fin){ctx.font='600 19px '")
r("if(t==='H')startDribble();else newMoment(t,bg);}}","if(t==='Z')zZaScena();else if(t==='H')startDribble();else newMoment(t,bg);}}")
# ================= V154 · Leicester 2015-16 giocabile =================
r("function zPanno(",open('g102/leicester.js',encoding='utf8').read()+"\nfunction zPanno(")
r("#ui .zmi{all:unset;",open('g102/leicester.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
r("function carTeam(n){const t=","function carTeam(n){const t=ZLT[n]||")
r("const z_=window.ZNN&&ZNN[s];if(z_)return z_.n;","const z_=window.ZNN&&ZNN[s];if(z_)return z_.n;if(CAR&&CAR.sfl&&ZLT[s])return s;")
r("function carSave(){try{","function carSave(){if(CAR&&CAR.sfl){try{localStorage.setItem(zLgK(CAR.sfl),JSON.stringify(CAR));}catch(e){}return;}try{")
r("function showModePicker(){st='hub';","function showModePicker(){if(CAR&&CAR.sfl)CAR=null;st='hub';")
r("function carHome(){st='hub';","function carHome(){if(CAR&&CAR.sfl){zLgHome();return;}st='hub';")
r("function carStatusCalc(){const e=CAR.energy,b=CAR.rel.boss;","function carStatusCalc(){const e=CAR.energy,b=CAR.rel.boss;if(CAR.sfl)return e<50||CAR.ma>1?'panchina':'titolare';")
r("const cpLab=()=>{const C=CAR,x=C.xm;","const cpLab=()=>{const C=CAR,x=C.xm;if(C.sfl)return C.po?zLgPoN(C):'Giornata '+(C.round+1)+' · '+chDateStr(C.fx[C.round].date);")
r("  AWAY=kitOf(op,HOME);STRDIFF=(me.str-op.str)/100","  if(C.sfl)C.rel.team=zLgPal(home,opp);AWAY=kitOf(op,HOME);STRDIFF=(C.sfl?(home?zLs().f[2]:-zLs().f[2]):0)+(me.str-op.str)/100")
r("try{buildStrikeBG();}catch(e){}newMatch();});}\n// partita lasciata","try{buildStrikeBG();}catch(e){}newMatch();if(C.sfl)zLgDentro(C);});}\n// partita lasciata")
r("||MATCH.over)return;C.live={m:MATCH.min","||MATCH.over)return;if(C.sfl){zLgLive(C);return;}C.live={m:MATCH.min")
r("function carFinish(int_){","function carFinish(int_){if(CAR.sfl){zLgFine();return;}")
r("const cpHtSk=()=>!!(CAR&&CAR.cur&&","const cpHtSk=()=>!!(CAR&&CAR.cur&&!CAR.sfl&&")
r("if(CAR&&CAR.cur&&inR(Lo.snk))","if(cpHtSk()&&inR(Lo.snk))")
r("lb=ZSD?['Mondiale','1974']:","lb=CAR&&CAR.sfl&&CAR.cur?[zLs().anno]:ZSD?['Mondiale','1974']:")
r("if(!zMio()){zBatte('P');return;}","if(!zMio()&&!(CAR&&CAR.sfl)){zBatte('P');return;}")
r("if(DEAD[type]&&!zMio())","if(DEAD[type]&&!zMio()&&!(CAR&&CAR.sfl&&(type==='P'||type==='D'&&zLs().pun)))")
r("  cpAfter(r);if(ZSD)zZaDopo(r);","  if(r&&CAR&&CAR.sfl)zLgDopo(r);cpAfter(r);if(ZSD)zZaDopo(r);")
r("frame(zHead('Campionato',C.cat+' · '+cpGir(C.cat),'zBack')","frame(zHead('Campionato',C.sfl?zLs().anno:C.cat+' · '+cpGir(C.cat),'zBack')")
r("&&(ZPV||CAR&&CAR.cur&&!CAR.live)&&!document.getElementById('zcur');","&&(ZPV||CAR&&CAR.cur&&!CAR.live)&&!document.getElementById('zcur')||!ZHUB&&st==='comm'&&!!CAR&&!!CAR.sfl&&!!CAR.cur&&!!MATCH&&MATCH.halftime&&!!ZCS&&!ZCS.hx&&!document.getElementById('zcur');")
r("CAR.cur=null;CAR.live=null;MATCH.over=true;carSave();","if(CAR.sfl&&MATCH.halftime)cpLive();else CAR.live=null;CAR.cur=null;MATCH.over=true;carSave();")
# Zaire: solo azioni davanti alla porta avversaria, mai rigori, mai dalla propria metà campo
r("function pickType(){","function pickType(){if(ZSD)return pick(['A','A','A','G','G','E']);")
r("m.gv=r<0.74?'front':","m.gv=ZSD||r<0.74?'front':")
r("m.ev=Math.random()<0.65?'front'","m.ev=ZSD||Math.random()<0.65?'front'")
r("if(fy!=null&&fy<16.5&&Math.abs(fx-GX)<20){","if(!ZSD&&fy!=null&&fy<16.5&&Math.abs(fx-GX)<20){")
r("type=r<0.4?'A':r<0.65?'B'","type=r<0.4||ZSD&&r<.65?'A':r<0.65?'B'")
# pioggia, neve e fango stancano di piu'
r("const zLgK=","const zFat=()=>({pioggia:1.15,neve:1.25,fango:1.3})[WEATHER]||1;\nconst zLgK=")
r("MATCH.energy-[0.004,0.007,0.011][MATCH.wr-1])","MATCH.energy-[0.004,0.007,0.011][MATCH.wr-1]*zFat())")
# ================= V156 · carriera: soldi in una volata per voce, tutto piu' svelto; intervallo che alterna rotondo e pac-man =================
r("let tt=0,vv=.85,skip","const VB=1.4;let tt=0,vv=VB,skip")
r("su=()=>vel(.85)","su=()=>vel(VB)");r("if(!fine)vel(2);","if(!fine)vel(3);")
r("const vola=async(el,v,num,da)=>{if(!v)","const vola=async(el,v,num,da,vis)=>{const w_=vis==null?v:vis;if(!v)")
r("num.textContent=Math.round(v*(i+1)/n);await W_(78);}\n    num.textContent=v;tt=s0+v;await W_(700);","num.textContent=Math.round(w_*(i+1)/n);await W_(62);}\n    num.textContent=w_;tt=s0+v;await W_(620);")
r("await vola(r.querySelector('.v'),v,r.querySelector('.v b'),r.querySelector('.ic'));const p=r.querySelector('.p');if(xg[i]){p.classList.add('si');zPop(p,0,{s:.5,y:0,d:280});await vola(p,xg[i],p.querySelector('b'));}","const p=r.querySelector('.p');if(xg[i]){p.querySelector('b').textContent=xg[i];p.classList.add('si');zPop(p,60,{s:.5,y:0,d:280});}await vola(r.querySelector('.v'),v+xg[i],r.querySelector('.v b'),r.querySelector('.ic'),v);")
r("await W_(420);\n    for(let i=0;i<4;i++)","await W_(300);\n    for(let i=0;i<4;i++)")
r("await W_(v?330:190);if(!v)continue;","await W_(v?200:90);if(!v)continue;")
r("else f();}));await W_(62);}","else f();}));await W_(46);}")
r("ee=n;await W_(300);}","ee=n;await W_(150);}")
# intervallo
r("if(S_.ht0==null||n-(S_.ht1||0)>600){S_.ht0=n;S_.htk=0;}","if(S_.ht0==null||n-(S_.ht1||0)>600){S_.ht0=n;S_.htk=0;if(S_.rot==null&&cpHtSk()){let v=0;try{v=+localStorage.getItem('sz_interv')||0;localStorage.setItem('sz_interv',v?0:1);}catch(e){v=Math.random()<.5?1:0;}S_.rot=v?0:1;}}")
r("const sk_=cpHtSk(),u=S_.hx?","const sk_=cpHtSk()&&!S_.rot,u=S_.hx?")
r("const dx=u<0||!sk_?0:","const dx=u<0?0:!sk_?-X0*(u<.8?0:1-Math.exp(-9*(u-.8))*Math.cos(9*(u-.8))):")
r("if(u>=0){if(u>=.45){ctx.restore();return;}const k=ss((u-.3)/.15)","if(u>=0&&!sk_){const k=ss((u-.8)/.22);if(k>=1){ctx.restore();return;}ctx.scale(1-k,1-k);}else if(u>=0){if(u>=.45){ctx.restore();return;}const k=ss((u-.3)/.15)")
r("if(sk_){zSuo('morso',1.25);zVib([45,30,25]);}","if(sk_)zVib([45,30,25]);")
# ================= V157 · intervallo: una volta su quattro e' lo snack che si mangia il secondo tempo =================
r("{let v=0;try{v=+localStorage.getItem('sz_interv')||0;localStorage.setItem('sz_interv',v?0:1);}catch(e){v=Math.random()<.5?1:0;}S_.rot=v?0:1;}","{let v=[0,0,0];try{v=JSON.parse(localStorage.getItem('sz_interv2'))||v;}catch(e){}if(v[0]%4===0)v[1]=(Math.random()*4)|0;if(v[0]%4===v[1])S_.rot=2;else{v[2]=1-v[2];S_.rot=v[2];}v[0]++;try{localStorage.setItem('sz_interv2',JSON.stringify(v));}catch(e){}}")
r("const sk_=cpHtSk()&&!S_.rot,u=","const sk_=cpHtSk()&&S_.rot!==1,rv=sk_&&S_.rot===2,u=")
r("const X0=Lo.cbtn.x+Lo.cbtn.w/2-Lo.cx,","const X0=rv?Lo.cx-Lo.snk.x-Lo.snk.w/2:Lo.cbtn.x+Lo.cbtn.w/2-Lo.cx,")
r("*Math.cos(9*(u-.8))):u<.2?q*.3*eo(u/.2):u<.46?q*.3-(q*.3+D_*.7)*Math.pow((u-.2)/.26,1.7):u<.8?-D_*.7:-D_*.7+(D_*.7-X0)*(1-Math.exp(-9*(u-.8))*Math.cos(9*(u-.8))),","*Math.cos(9*(u-.8))):(rv?-1:1)*(u<.2?q*.3*eo(u/.2):u<.46?q*.3-(q*.3+D_*.7)*Math.pow((u-.2)/.26,1.7):u<.8?-D_*.7:-D_*.7+(D_*.7-X0)*(1-Math.exp(-9*(u-.8))*Math.cos(9*(u-.8)))),")
r("const ar=b===Lo.cbtn;","const ar=rv&&u>=0?b===Lo.snk:b===Lo.cbtn,VR=rv?ss((u-.46)/.09):1;")
r("if(mo>.01){ctx.moveTo(q*.16,o);ctx.arc(0,o,q,Math.PI+mo,Math.PI*3-mo);}","if(mo>.01&&rv){ctx.moveTo(-q*.16,o);ctx.arc(0,o,q,mo,Math.PI*2-mo);}else if(mo>.01){ctx.moveTo(q*.16,o);ctx.arc(0,o,q,Math.PI+mo,Math.PI*3-mo);}")
r("ctx.scale(sx*sg_,sg_/sx);ctx.lineJoin='round';","ctx.scale(sx*sg_,sg_/sx);if(rv){const z=.79+.21*eo(u/.2);ctx.scale(z,z);}ctx.lineJoin='round';")
r("ctx.fillStyle=u>.5?ZBLU(ss((u-.55)/1.2)):col;P(0);","ctx.fillStyle=rv?ZBLU(ss((u-.6)/1.15),VR):u>.5?ZBLU(ss((u-.55)/1.2)):col;P(0);")
r("ctx.translate(tr+k*q*.42,0);","ctx.translate(tr+(rv?-1:1)*k*q*.42,0);")
r("const ZBLU=k=>'rgb('+[[214,12],[95,36],[57,66]].map(([a,b])=>Math.round(a+(b-a)*k)).join(',')+')'","const ZBLU=(k,w)=>'rgb('+[[214,12,15],[95,36,61],[57,66,37]].map(([a,b,c])=>{const v=a+(b-a)*k;return Math.round(w==null?v:c+(v-c)*w);}).join(',')+')'")
r("  if(u<0)A_();\n  if(!cpHtSk())","  if(u<0||rv)A_();if(u>=0&&rv)AN_();\n  if(!cpHtSk())")
r("  if(u>=0){AN_();A_();if(u>=1.16)RS_();MI_();for(","  if(u>=0){if(!rv){AN_();A_();}if(u>=1.16)RS_();MI_();for(")
# ================= V158 · Italia-Olanda ai rigori =================
r("function zPanno(",open('g102/rigori.js',encoding='utf8').read()+"\nfunction zPanno(")
r("#ui .zmi{all:unset;",open('g102/rigori.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
r("if(st==='scena'){zZaUp(dt);return;}","if(st==='scena'){if(M&&M.rg)zRgUp(dt);else zZaUp(dt);return;}")
r("if(st==='scena'){if(M.zz.t>.6)zZaRiparti();return;}","if(st==='scena'){if(M.rg)return;if(M.zz.t>.6)zZaRiparti();return;}")
r("if(st==='scena')zZaSopra();","if(st==='scena'&&!M.rg)zZaSopra();")
r("function drawHUD(){","function drawHUD(){if(ZRG)return;")
r("  if(MATCH.so&&MATCH.so.me){cpSoMine(res);return;}\n","  if(ZRG){zRgMio(res);return;}\n  if(MATCH.so&&MATCH.so.me){cpSoMine(res);return;}\n")
# ================= V159 · l'incubo di Martin =================
r("function zPanno(",open('g102/palermo.js',encoding='utf8').read()+"\nfunction zPanno(")
r("function drawHUD(){if(ZRG)return;","function drawHUD(){if(ZRG&&!ZRG.solo)return;")
r("function advanceMinute(){","function advanceMinute(){if(ZRG&&ZRG.solo){zPmMin();return;}")
r("if(t==='Z')zZaScena();","if(t==='V')zRgPara();else if(t==='Z')zZaScena();")
r("ZSD?['Mondiale','1974']:","ZRG&&ZRG.solo?['Copa','América']:ZSD?['Mondiale','1974']:")

# ================= V160 · JVN da -30 =================
r("else if(fy!=null&&fy<38&&!zMio())zBatte('D');","else if(fy!=null&&fy<38&&!zMio()&&!(CAR&&CAR.sfl&&zLs().pun))zBatte('D');")
r("function carMyGame(){const C=CAR;","function carMyGame(){const C=CAR;if(C.sfl&&C.po)return C.po.g;")
r("u=LUP(C.cat),d=LDN(C.cat),po=u>1;return","u=LUP(C.cat),d=C.sfl==='jvn2007'?3:LDN(C.cat),po=u>1;return")
# nella serie dal dischetto la respinta non si gioca: il tiro finisce li'
r("  M.floatText={text:'Respinta!',x:b.x,y:b.y+3,t:0};\n}","  if(ZRG||MATCH&&MATCH.so){M.rebound=false;M.ribbons=[];return fail('Parato');}\n  M.floatText={text:'Respinta!',x:b.x,y:b.y+3,t:0};\n}")
# sui rigori il portiere sceglie prima: a volte indovina, a volte va dall'altra parte, a volte resta in mezzo
r("  else if(M.kicked&&!k.hold&&fly){\n    k.react-=dt;","  else if(M.type==='P'&&M.kicked&&!M.auto&&!M.rebound&&!k.hold&&fly&&(k.ind||(k.ind=zRigInd(b,k)))!=='s'){k.moving=false;if(k.ind!=='c'&&M.t>.1){k.dive=k.ind==='d'?1:-1;k.diveT=0;k.alto=false;k.liftMax=rand(.2,.6);}}\n  else if(M.kicked&&!k.hold&&fly){\n    k.react-=dt;")
r("const zFat=","// s: ha indovinato e ci prova, d/x: si butta a destra o a sinistra, c: resta fermo\nfunction zRigInd(b,k){const px=b.vy<-.5?b.x+b.vx*(b.y-k.y)/-b.vy:GX,l=Math.abs(px-GX)<1.1?0:Math.sign(px-GX),r=Math.random();if(r<.28)return 's';if(!l)return Math.random()<.5?'d':'x';return r<.82?(l>0?'x':'d'):'c';}\nconst zFat=")
# ================= V161 · numeri da guadagnare e cambio di maglia dal contratto =================
r("<span><b>Rinnova</b></span></button></div>'","<span><b>Rinnova</b></span></button><button id=\"ctN\" aria-label=\"Numero di maglia '+zNm(C)+'\"><canvas></canvas></button></div>'")
r("zSqOn();zOn('ctR',cpRinnovo);","zSqOn();zOn('ctR',cpRinnovo);zOn('ctN',zNmCambia);{const c=UI.querySelector('#ctN canvas');if(c){const d=Math.min(3,window.devicePixelRatio||1),K=kitOf(carTeam(C.club),null);c.width=c.height=46*d;const g=c.getContext('2d');g.scale(d,d);zDivisa(g,0,0,46,K);zNumM(g,0,0,46,K,zNm(C));}}")
# ================= V162 · Da centrocampo =================
r("function zPanno(",open('g102/mascara.js',encoding='utf8').read()+"\nfunction zPanno(")
r("if(M&&M.rg)zRgUp(dt);else zZaUp(dt);","if(M&&M.ms){}else if(M&&M.rg)zRgUp(dt);else zZaUp(dt);")
r("if(M.rg)return;if(M.zz.t>.6)","if(M.rg||M.ms)return;if(M.zz.t>.6)")
r("if(st==='scena'&&!M.rg)zZaSopra();","if(st==='scena'&&!M.rg&&!M.ms)zZaSopra();")
r("  if(ZRG){zRgMio(res);return;}\n","  if(ZDC){zMsDopo(res);return;}\n  if(ZRG){zRgMio(res);return;}\n")
r("  const lift=Math.atan2(vz,Math.max(0.1,hs));","  if(ZDC){[hs,vz]=zMsCalcio(u,v,p);if(mis)hs*=.45;}\n  const lift=Math.atan2(vz,Math.max(0.1,hs));")
r("high:!!(s.volley&&","high:!!(!ZDC&&s.volley&&")
r("  // ---- portiere: posizione pronta, passi laterali, tuffo in orizzontale, resta a terra ----\n  if(k.down>0)","  // ---- portiere: posizione pronta, passi laterali, tuffo in orizzontale, resta a terra ----\n  if(ZDC&&zMsPort(dt)){}\n  else if(k.down>0)")
r("  if(M.counterMode)return counterChecks(prevY);","  if(ZDC&&(M.loose||M.rebound||M.deflected)&&M.t>.9)return fail(M.postHit?'Palo':'Palla persa');\n  if(M.counterMode)return counterChecks(prevY);")
r("function passOK(m){","function passOK(m){if(ZDC)return fail('Palla persa');")
r("if(ZRG)st='hub';ZSD=null;ZRG=null;","if(ZRG||ZDC)st='hub';ZSD=null;ZRG=null;ZDC=null;")
r("function update(dt){\n","function update(dt){if(ZDC&&st==='fly'&&!ZCALM&&M.ball.y<7&&M.ball.y>0)dt*=.5;\n")
r("*(head?0.25:1)*(head?1:Math.min(1.7,","*(head?0.25:ZDC?.45:1)*(head?1:Math.min(1.7,")
r("function drawHUD(){if(ZRG&&!ZRG.solo)return;","function drawHUD(){if(ZDC||ZRG&&!ZRG.solo)return;")
# ================= V163 · Dolce rivincita =================
r("function zPanno(",open('g102/rivincita.js',encoding='utf8').read()+"\nfunction zPanno(")
r("if(ZRG||ZDC)st='hub';ZSD=null;","if(ZRG||ZDC||ZDR)st='hub';ZDR=null;ZSD=null;")
r("{if(ZSD)setTimeout(()=>{if(ZSD)zZaFine(score.h>=score.a);},1300);","{if(ZSD)setTimeout(()=>{if(ZSD)zZaFine(score.h>=score.a);},1300);if(ZDR)setTimeout(()=>{if(ZDR)zDrFine(score.h-score.a>=ZDR.Y.m);},1300);")
r("ZRG&&ZRG.solo?['Copa','América']:","ZDR?ZDR.Y.lb:ZRG&&ZRG.solo?['Copa','América']:")
r("function ribbonFromEnd(kind,ex){\n  ex=ex||{};const G='#e7b547',R='#e14b3c',B='#5aa9ff',sc=score.h+' – '+score.a;","function ribbonFromEnd(kind,ex){\n  ex=ex||{};const G='#e7b547',R='#e14b3c',B='#5aa9ff',sc=ZDC?score.a+' – '+score.h:score.h+' – '+score.a;")
# ================= V164 · Il cucchiaio =================
r("const cpKO=()=>CAR&&","const cpKO=()=>CAR&&CAR.sfl?!!(CAR.po&&CAR.po.k&&CAR.po.leg!==1):CAR&&")
r("const cpEven=()=>{const x=CAR.xm,","const cpEven=()=>{if(CAR.sfl)return !zLgKoS(CAR.po,CAR.cur.home,score.h,score.a);const x=CAR.xm,")
r("STRDIFF=(C.sfl?(home?","STRDIFF=(C.sfl?(C.po&&C.po.k&&!C.po.leg?0:home?")
r("  if(ZDC){zMsDopo(res);return;}\n","  if(ZDC){zMsDopo(res);return;}\n  if(ZUD){zUdDopo(res);return;}\n")
r("st='hub';ZDR=null;ZSD=null;","st='hub';if(ZUD){st='hub';ZUD=null;}ZDR=null;ZSD=null;")
r("function drawHUD(){if(ZDC||","function drawHUD(){if(ZDC||ZUD||")
r("u=LUP(C.cat),d=C.sfl==='jvn2007'?3:LDN(C.cat),po=u>1;return","ko=C.sfl==='udn2013',u=ko?2:LUP(C.cat),d=ko?0:C.sfl==='jvn2007'?3:LDN(C.cat),po=!ko&&u>1;return")
r("<span class=\"u\">Promozione</span>","<span class=\"u\">'+(ko?'Ottavi':'Promozione')+'</span>")
# ================= V165 · MLN in Serie B, 5 maggio =================
r("for(const R of CAR.fx)for(const g of R.games){if(g.hg==null)continue;const H=T[g.h],A=T[g.a];if(!H||!A)continue;H.g++;A.g++;H.gf+=g.hg;H.gs+=g.ag;A.gf+=g.ag;A.gs+=g.hg;\n    if(g.hg>g.ag){H.v++;A.p++;H.pt+=3;}else if(g.hg<g.ag){A.v++;H.p++;A.pt+=3;}","for(const R of CAR.fx)for(const g of R.games){if(g.hg==null)continue;const H=T[g.h],A=T[g.a];if(!H||!A)continue;H.g++;A.g++;H.gf+=g.hg;H.gs+=g.ag;A.gf+=g.ag;A.gs+=g.hg;\n    if(g.hg>g.ag){H.v++;A.p++;H.pt+=v3;}else if(g.hg<g.ag){A.v++;H.p++;A.pt+=v3;}")
r("function carTableRows(){const T={};","function carTableRows(){const T={},v3=CAR.sfl&&zLs().v2?2:3;")
r("&&!(ZSD&&(MATCH.plan&&MATCH.plan.length||","&&!((ZSD||ZDR&&ZDR.Y.da&&m<95)&&(MATCH.plan&&MATCH.plan.length||")
r("function carTeam(n){const t=ZLT[n]||","function carTeam(n){const t=CAR&&CAR.sfl&&ZLT[n]||")
# ================= V166 · Anche a Tonga: palla dall'alto, se rimbalza e' finita =================
r("    s.x=x0;s.y=y0;s.vx=vx;s.vy=vy0;s.ay=ay;s.bnc=rand(0.63,0.75);","    s.x=x0;s.y=y0;s.vx=vx;s.vy=vy0;s.ay=ay;s.bnc=rand(0.63,0.75);if(ZDC)zMsCade(s);")
r("if(s.y>gy){s.y=gy;","if(s.y>gy&&ZDC){s.y=gy;st='fly';M.kicked=true;M.t=0;fail('Palla mancata');return;}if(s.y>gy){s.y=gy;")
# ================= V167 · sui rigori mai una respinta: parata tenuta, palo o traversa e finisce li' =================
r("function parry(){\n","const zSecco=()=>!!(ZRG||ZUD||ZDC||MATCH&&MATCH.so||M&&M.type==='P');\nfunction parry(){if(zSecco()){const k=M.keeper;if(!M.auto)lastRating={ok:false,cat:M.cat,dist:M.dist};k.hold=true;k.down=0;return fail('Parato');}\n")
r("rc(M.shotRib?(t==='Palo'?'kPost':'kBar'):(t==='Palo'?'post':'bar')),'#f3a93b');M.shotRib=false;return;}","rc(M.shotRib?(t==='Palo'?'kPost':'kBar'):(t==='Palo'?'post':'bar')),'#f3a93b');M.shotRib=false;if(zSecco()){M.loose=false;return fail(t);}return;}")
r("  if(!M.rebound&&!M.loose&&b.z<0.3&&sp<3){","  if(zSecco()&&b.z<.3&&sp<3)return fail('Palla persa');\n  if(!M.rebound&&!M.loose&&b.z<0.3&&sp<3){")
# ================= V168 · Joypad staccato =================
r("function zPanno(",open('g102/joypad.js',encoding='utf8').read()+"\nfunction zPanno(")
r("m.gv=ZSD||r<0.74","m.gv=ZSD||ZJP||r<0.74")
r("m.ev=ZSD||Math.random()","m.ev=ZSD||ZJP||Math.random()")
r("if(ZUD){st='hub';ZUD=null;}","if(ZUD||ZJP){st='hub';ZUD=ZJP=null;}")
r("if(ZRG||ZDC||ZDR)st='hub';","if(ZRG||ZDC||ZDR||ZJP)st='hub';")
r("  if(ZDC){zMsDopo(res);return;}\n","  if(ZDC){zMsDopo(res);return;}\n  if(ZJP){zJpDopo(res);return;}\n")
r("if(res.t>(res.kind==='goal'?[3.4,3.0,2.6]","if(res.t>(ZJP?[zJpT(res.kind==='goal'),zJpT(res.kind==='goal'),zJpT(res.kind==='goal')]:res.kind==='goal'?[3.4,3.0,2.6]")
r("      actors(h);\n    }\n  }\n","      if(zJpFermi()){const L=zJpBlocca(),q=M.keeper.hold;actors(h);zJpTieni(L);if(q){M.ball.x=M.keeper.x;M.ball.y=M.keeper.y+.2;M.ball.z=.9;}}else actors(h);\n    }\n  }\n")
r("function drawHUD(){if(ZDC||ZUD||","function drawHUD(){if(ZDC||ZUD||ZJP||")
r("  if(st!=='result'||!res)return;\n","  if(st!=='result'||!res)return;\n  if(ZJP){if(res.kind==='goal')zJpGrande();return;}\n")
r("  if(!M.auto&&!M.deflected&&M.offside&&M.offside.has(m)){","  if(!ZJP&&!M.auto&&!M.deflected&&M.offside&&M.offside.has(m)){")
r("      if(!M.deflected&&M.offside&&M.offside.has(m)){b.vx","      if(!ZJP&&!M.deflected&&M.offside&&M.offside.has(m)){b.vx")
r("function ribbonFromEnd(kind,ex){\n","function ribbonFromEnd(kind,ex){if(ZJP){M.ribbons=[];if(kind==='goal')pushRibbon(\"GOL · \"+zJpMin()+\"'\",M.auto&&M.shooter!==M.kicker?'GOL!':PLAYER,'#e7b547',true,'h',true);return;}\n")
r("    if(!saved&&weak&&dk<2.6","    if(!saved&&weak&&!zJpFermi()&&dk<2.6")
r("    for(const d of M.defs){if(d.cd>0)continue;const dd=","    if(zJpFermi())for(const d of M.defs){if(d.cd<=0||d.cd==null)if(Math.hypot(d.x-b.x,d.y-b.y)<.6&&b.z<1.9){deflect(d);M.floatText=null;return;}}\n    if(!zJpFermi())for(const d of M.defs){if(d.cd>0)continue;const dd=")
r("    for(const d of M.defs){if(d.cd>0)continue;if(Math.hypot(d.x-b.x,d.y-b.y)<(d.wall?0.85:0.9)&&b.z<2.2){","    if(!zJpFermi())for(const d of M.defs){if(d.cd>0)continue;if(Math.hypot(d.x-b.x,d.y-b.y)<(d.wall?0.85:0.9)&&b.z<2.2){")
# ================= V169 · l'anno nelle sfide lunghe, e la domenica del 1982 =================
r("MESI[d.getMonth()];}","MESI[d.getMonth()]+(CAR&&CAR.sfl?' '+d.getFullYear():'');}")
r("function zPanno(",open('g102/ottanta.js',encoding='utf8').read()+"\nfunction zPanno(")
r("#ui .zmi{all:unset;",open('g102/ottanta.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
r("&family=Inter:wght@400;500;600;700&display=swap\" rel=\"stylesheet\">\n","&family=Inter:wght@400;500;600;700&family=Archivo:wdth,wght@75,600;75,800;80,800&display=swap\" rel=\"stylesheet\">\n")
r("'</button>').join('')+'</div>'+h);\n  zOn('zBack',carHome);","'</button>').join('')+'</div>'+(z82()?zGzPag(C,ZCT):h));if(z82()){zGzFit();requestAnimationFrame(zGzFit);setTimeout(zGzFit,360);if(document.fonts)document.fonts.ready.then(zGzFit);}\n  zOn('zBack',carHome);")
r("  const data=g.getImageData(0,0,c.width,c.height).data;PITCHCACHE=","  if(z82())zSole82(g,c.width,c.height);\n  const data=g.getImageData(0,0,c.width,c.height).data;PITCHCACHE=")
r("function buildStrikeBG(){","function buildStrikeBG(){buildStrikeBG0();try{zCielo82();}catch(e){}}\nfunction buildStrikeBG0(){")
r("function hideUI(){","function hideUI(){if(z82())zPellicola(1);")
r("function zHubSync(){","function zHubSync(){if(UI.style.display!=='none')zPellicola(z82()?2:0);")
r("k=[cat,kit.shirt,W,H,w].join();","k=[cat,kit.shirt,W,H,w,z82()].join();")
r("zStadDraw(g,W,H,ZLV(cat),kit,null,w);\n  const old=zPt","zStadDraw(g,W,H,ZLV(cat),kit,null,w);if(z82())zStadio82(g,W,H,w);\n  const old=zPt")
r("const dc=pre?'#d65f39':gk&&gz>.5?CR:pend?'#d65f39':N,","const O82=z82(),dc=pre?'#d65f39':gk&&gz>.5&&!O82?CR:pend?'#d65f39':O82?'#1b1310':N,")
r("  else if(gk&&gz>.5){ctx.font=","  else if(O82&&!fin||O82&&!pre){if(gk&&gz>.5)zLampade('GOL!',D*1.62,0,Math.floor(go*5)%2?'#ffb43a':'#fff0c8',1);else{zLampade(sL+' - '+sR,D*1.5,-R*.16,pend?'#fff3d6':'#ffb43a',gk?zCl((.5-gz)/.4,0,1):1);ctx.font='400 '+Math.round(R*.19)+'px '+AFONT;ctx.fillStyle='#fff3d6';ctx.fillText(fin?'FINITA':MATCH.min+\"'\",0,R*.42);}}\n  else if(gk&&gz>.5){ctx.font=")
r("<small>'+(i+1)+' · '+chDateStr(f.date)+'</small>","<small'+(C.sfl?' class=\"dt\"':'')+'>'+(i+1)+' · '+(C.sfl?chDateStr(f.date).replace(/^\\S+ /,''):chDateStr(f.date))+'</small>")
# ================= V170 · data con l'anno ovunque nelle sfide =================
r("lb=CAR&&CAR.sfl&&CAR.cur?[zLs().anno]:","lb=CAR&&CAR.sfl&&CAR.cur?(d=>[d.getDate()+' '+MESI[d.getMonth()],''+d.getFullYear()])(new Date(CAR.po?CAR.po.d:CAR.fx[CAR.round].date)):")
r("ZRG&&ZRG.solo?['Copa','América']:ZSD?['Mondiale','1974']:","ZRG&&ZRG.solo?['4 luglio','1999']:ZSD?['22 giugno','1974']:")
r("if(C.sfl)return C.po?zLgPoN(C):'Giornata","if(C.sfl)return C.po?zLgPoN(C)+' · '+chDateStr(C.po.d):'Giornata")
r("data,v:null,vk:0};pitchView(c);","data,v:null,vk:0};if(z82())T.edge='rgb('+[0,1,2].map(q=>data[(4*c.width+(c.width>>1))*4+q]).join(',')+')';pitchView(c);")
