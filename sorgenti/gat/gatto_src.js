// il cane del menu: cinque tocchi, si scopre la zip e ne esce un gatto stanco
window.ZGATTO=(cv,o)=>{
const ARTE=/*ARTE*/,M=/*MIS*/,RAW=/*SUONI*/;
let X=cv.getContext('2d');const PI=Math.PI,TAU=PI*2,cl=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);},caso=(a,b)=>a+Math.random()*(b-a),vai=(a,b,v,dt)=>a+(b-a)*(1-Math.exp(-v*dt)),molla=(x)=>x<=0?0:x>=1.4?1:1-Math.exp(-5.2*x)*Math.cos(9.5*x);
const I={},carica=Promise.all(Object.keys(ARTE).map(n=>new Promise(r=>{const i=new Image();i.onload=i.onerror=r;i.src=ARTE[n];I[n]=i;})));
// ---- suoni
let A=null,B={},ug=null;try{A=o.ctx||new (window.AudioContext||window.webkitAudioContext)();ug=A.createGain();ug.gain.value=o.vol();ug.connect(A.destination);if(A.state!=='running')A.resume().catch(()=>{});}catch(e){}
const pronti=A?Promise.all(Object.keys(RAW).map(n=>new Promise(r=>{const s=atob(RAW[n].split(',')[1]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);try{const p=A.decodeAudioData(u.buffer,b=>{B[n]=b;r();},()=>r());if(p&&p.catch)p.catch(()=>r());}catch(e){r();}}))):0;
const suona=(n,v,rate)=>{if(!A||!B[n])return;const s=A.createBufferSource(),g=A.createGain();s.buffer=B[n];s.playbackRate.value=rate||1;g.gain.value=v;s.connect(g).connect(ug);s.start();};
// ---- pezzi: tutto nelle misure del foglio dei disegni, poi rimpicciolito
const S0=.245,ST=.8,scu={};
const scuro=n=>{if(scu[n])return scu[n];const i=I[n],c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;const g=c.getContext('2d');g.drawImage(i,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='rgba(24,22,44,.26)';g.fillRect(0,0,c.width,c.height);return scu[n]=c;};
const pz=(n,px,py,im)=>X.drawImage(im||I[n],M[n][0]-px,M[n][1]-py,M[n][2],M[n][3]);
function arto(n,im,px,py,yk,zona,a1,a2,ya,a3){const m=M[n],r=(im.naturalWidth||im.width)/m[2],cx=px-m[0],y0=py-m[1],k=yk-m[1],fine=ya?ya-m[1]:m[3],q=(ang,y,h)=>{X.rotate(-ang);X.drawImage(im,0,y*r,m[2]*r,h*r,-cx,0,m[2],h);};
  X.save();X.rotate(-a1);X.drawImage(im,0,0,m[2]*r,(y0+4)*r,-cx,-y0,m[2],y0+4);X.restore();let x=0,y=0;const p=2;
  for(let t=y0;t<fine;t+=p){const a=mix(a1,a2,ss(k-zona,k+zona,t)),h=Math.min(p,fine-t),hh=Math.min(h+3.2,m[3]-t);X.save();X.translate(x,y);q(a,t,hh);X.restore();x+=Math.sin(a)*h;y+=Math.cos(a)*h;}
  if(ya){X.save();X.translate(x,y);q(a3,fine,m[3]-fine);X.restore();}return[x,y];}
const LG=[105,140,29],LB=[105,105]; // coscia, stinco, piede · braccio, avambraccio
const piede=l=>[LG[0]*Math.sin(l[0])+LG[1]*Math.sin(l[1]),LG[0]*Math.cos(l[0])+LG[1]*Math.cos(l[1])+LG[2]*Math.cos(l[2])];
const mano=b=>[LB[0]*Math.sin(b[0])+LB[1]*Math.sin(b[1]),LB[0]*Math.cos(b[0])+LB[1]*Math.cos(b[1])];
const verso=(x,y)=>{let d=Math.hypot(x,y);const m=LB[0]+LB[1]-2;if(d>m){x*=m/d;y*=m/d;d=m;}d=Math.max(d,30);const a=Math.atan2(x,y),c=Math.acos(cl((LB[0]**2+d*d-LB[1]**2)/(2*LB[0]*d),-1,1)),e=Math.acos(cl((LB[1]**2+d*d-LB[0]**2)/(2*LB[1]*d),-1,1));return[a-c,a+e];};
// ---- il gatto in piedi
const G={hp:274,x:1182,y:1960,s:1,h:0,t:.1,c:0,sp:0,ph:0,faccia:'testa',m1:[8,236],m2:[6,232],cg:0,ace:0,acd:0,l1:[.02,.02,0],l2:[.02,.02,0],coda:0,vx:0,sq:0,vis:0,al:1,salto:0};
const BOC=[309,236],SPA=[40,-190],COL=[55,-243]; // bocca, spalla, collo
let inBocca=[0,0],inMano=[0,0],TR=null;
function gatto(){const s=G.s*S0,hp=G.salto?262:G.hp;X.save();X.translate(G.x,G.y-G.h);X.scale(s*(1+G.sq*.5),s*(1-G.sq));X.translate(0,-hp);TR=X.getTransform();
  // coda
  X.save();X.rotate(G.t);X.translate(-52,-16);X.rotate(-.62);{const m=M.coda,im=I.coda,r=im.naturalWidth/m[2],H=m[3],p=6;let x=0,y=0,a=0;for(let t=H;t>0;t-=p){const u=1-t/H,h=Math.min(p,t);a=(-.15+.5*Math.sin(G.coda-u*2.6))*u;const cx=mix(24,38,u);X.save();X.translate(x,y);X.rotate(a);X.drawImage(im,0,(t-h)*r,m[2]*r,Math.min(h+3,H-t+h)*r,-cx,-h,m[2],Math.min(h+3,H-t+h));X.restore();x+=Math.sin(a)*h;y-=Math.cos(a)*h;}}X.restore();
  const br=(im,m)=>{X.save();X.rotate(G.t);X.translate(SPA[0],SPA[1]+G.sp);const b=verso(m[0],m[1]);arto('braccio',im,202,495,600,52,b[0],b[1]);X.restore();};
  const ga=(im,l,dx)=>{X.save();X.translate(dx,0);arto('gamba',im,553,470,575,50,l[0],l[1],715,l[2]);X.restore();};
  br(scuro('braccio'),G.m2);ga(scuro('gamba'),G.l2,12);ga(I.gamba,G.l1,-12);
  X.save();X.rotate(G.t);pz('busto',1240,345);
  X.save();X.translate(COL[0],COL[1]+G.sp*.7);X.rotate(G.c);const f=G.faccia,d=f==='soffia'?347:f==='parla'?693:0;X.scale(ST,ST);X.drawImage(I[f],M[f][0]-d-175,M[f][1]-305,M[f][2],M[f][3]);
  {const p=X.getTransform().transformPoint?X.getTransform().transformPoint(new DOMPoint(BOC[0]-175,BOC[1]-305)):null;inBocca=p?[p.x,p.y]:inBocca;}
  if(G.cg===1)siga(BOC[0]-175-6,BOC[1]-305+2,.16+.05*Math.sin(T*13)*(G.faccia==='parla'?1:.25));X.restore();X.restore();
  br(I.braccio,G.m1);
  {X.save();X.rotate(G.t);X.translate(SPA[0],SPA[1]+G.sp);const b=verso(G.m1[0],G.m1[1]),h=mano(b);X.translate(h[0],h[1]);const p=X.getTransform().transformPoint(new DOMPoint(0,0));inMano=[p.x,p.y];
   if(G.cg===2)siga(10,-4,-.5-G.t);if(G.acd>0){X.rotate(-G.t);X.fillStyle='#d65f38';X.beginPath();X.roundRect(-9,-34,22,34,4);X.fill();X.fillStyle='#cfd6da';X.fillRect(-7,-42,18,9);if(G.acd>1){const z=1+.2*Math.sin(T*60);X.fillStyle='#f2b544';X.beginPath();X.ellipse(3,-58,8,17*z,0,0,TAU);X.fill();X.fillStyle='#fff3cd';X.beginPath();X.ellipse(3,-53,4,9*z,0,0,TAU);X.fill();}}X.restore();}
  X.restore();}
function siga(x,y,a){X.save();X.translate(x,y);X.rotate(a);X.fillStyle='#fbf6e8';X.beginPath();X.roundRect(0,-6,72,12,3);X.fill();X.fillStyle='#e0a35c';X.fillRect(0,-6,20,12);if(G.ace>0){X.globalAlpha=.35*G.ace;X.fillStyle='#ff9a4a';X.beginPath();X.arc(74,0,20,0,TAU);X.fill();X.globalAlpha=1;X.fillStyle=G.ace>.6?'#ff7a3a':'#d9552c';X.beginPath();X.roundRect(67,-7,12,14,3);X.fill();}const p=X.getTransform().transformPoint(new DOMPoint(76,-4));punta=[p.x,p.y];X.restore();}
let punta=[0,0];
// ---- fumo, polvere, fiato
let P=[];const daSch=p=>[(p[0]/o.d-o.ox)/o.k,(p[1]/o.d-o.oy)/o.k];
const fumo=(x,y,vx,vy,r,d,a)=>P.push({x,y,vx,vy,r,d,l:0,a:a||.55,o:caso(0,TAU)});
function muoviP(dt){for(const p of P){p.l+=dt;p.vx*=Math.exp(-(p.k||1.5)*dt);p.vy+=(-24-p.vy)*(1-Math.exp(-1.2*dt));p.x+=(p.vx+Math.sin(p.o+p.l*2.4)*9)*dt;p.y+=p.vy*dt;}P=P.filter(p=>p.l<p.d);}
function disP(){for(const p of P){const u=p.l/p.d;X.globalAlpha=p.a*(1-u)*Math.min(1,p.l*9);X.fillStyle='#f4f1e6';X.beginPath();X.arc(p.x,p.y,p.r*(.6+3.1*(1-Math.exp(-2.2*u))),0,TAU);X.fill();}X.globalAlpha=1;}
// ---- la zip sul fianco
const ZA=[1227,1923],ZC=[1183,1914],ZB=[1137,1926],su=u=>[(1-u)*(1-u)*ZA[0]+2*u*(1-u)*ZC[0]+u*u*ZB[0],(1-u)*(1-u)*ZA[1]+2*u*(1-u)*ZC[1]+u*u*ZB[1]];
let zu=0,zh=0,zv=0; // quanto e' corsa, quanto e' aperta
const bordo=(u,v)=>{const p=su(u),e=Math.sin(PI*cl(u/Math.max(zu,.01),0,1))**.8;return[p[0],p[1]+(v<0?-.16:1)*zh*e+(v<0?-.9:.9)*Math.min(1,e*2)];};
function giroZip(){X.beginPath();for(let i=0;i<=24;i++){const p=bordo(zu*i/24,-1);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]);}for(let i=24;i>=0;i--){const p=bordo(zu*i/24,1);X.lineTo(p[0],p[1]);}X.closePath();}
function zipDietro(){if(zu<=0)return;giroZip();X.fillStyle='#2b1a14';X.fill();}
function orlo(v){if(zu<=0)return;{X.strokeStyle='#5d3a20';X.lineWidth=1.5;X.beginPath();for(let i=0;i<=24;i++){const p=bordo(zu*i/24,v);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]);}X.stroke();X.strokeStyle='#e9e4d2';X.lineWidth=1;X.beginPath();const n=Math.round(30*zu);for(let i=1;i<n;i++){const p=bordo(zu*(i+(v>0?.5:0))/n,v);X.moveTo(p[0],p[1]-(v<0?0:.2)-.9);X.lineTo(p[0],p[1]+.9);}X.stroke();}}
function tiretto(){if(zu<=0)return;
  const p=su(zu),z=zv;X.save();X.translate(p[0],p[1]);X.fillStyle='#d9dde0';X.beginPath();X.roundRect(-2.6,-2.6,5.2,5.2,1.4);X.fill();X.rotate(z);X.fillStyle='#b9c0c6';X.beginPath();X.roundRect(-1.5,1.5,3,8.5,1.4);X.fill();X.fillStyle='#8f989f';X.beginPath();X.arc(0,8,.8,0,TAU);X.fill();X.restore();}
const taglioLabbro=()=>{X.beginPath();X.moveTo(ZA[0]+60,ZA[1]-260);X.lineTo(ZA[0]+60,ZA[1]);X.lineTo(ZA[0],ZA[1]);for(let i=0;i<=24;i++){const p=bordo(zu*i/24,1);X.lineTo(p[0],p[1]);}X.lineTo(ZB[0]-60,ZB[1]);X.lineTo(ZB[0]-60,ZB[1]-260);X.closePath();X.clip();};
// ---- il costume: vuoto, si affloscia
const TA=3.0,YG=2001,PL={x:1277.8,y:1910.6,vy:0,vx:0,a:0,n:0};
function pallaCade(dt){if(T<TA+.2)return;const g=YG-27.6;if(PL.n<5){PL.vy+=1150*dt;PL.y+=PL.vy*dt;if(PL.y>g){PL.y=g;if(PL.n===0)PL.vx=104;PL.vy*=-.6;PL.n++;}}else PL.y=g;PL.vx*=Math.exp(-2.1*dt);PL.x+=PL.vx*dt;PL.a+=PL.vx*dt/27.6;}
// la toppa di prato ha i bordi sfumati, cosi' non si vede dove comincia
let PS=null;const pratoS=()=>{if(PS)return PS;const i=I.prato,c=document.createElement('canvas'),w=c.width=i.naturalWidth,h=c.height=i.naturalHeight,g=c.getContext('2d');g.drawImage(i,0,0);g.globalCompositeOperation='destination-in';for(const[a,b]of[[w,0],[0,h]]){const q=g.createLinearGradient(0,0,a,b),z=14/(a||b)*(w/260);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(z,'#000');q.addColorStop(1-z,'#000');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,w,h);}return PS=c;};
// prima che si muova, il cane del disegno viene sostituito piano dal suo gemello che si puo' piegare
let GE=null;function gemello(a){if(!GE){const r=o.k*o.d;GE=document.createElement('canvas');GE.width=Math.ceil(320*r);GE.height=Math.ceil(210*r);const g=GE.getContext('2d');g.setTransform(r,0,0,r,-1050*r,-1826*r);costume(g,0);}X.globalAlpha=a;X.drawImage(GE,1050,1826,320,210);X.globalAlpha=1;}
function costume(g,t){const k=I.cane;g.drawImage(pratoS(),1080,1838,260,192);
  g.fillStyle='rgba(18,44,26,.22)';g.beginPath();g.ellipse(mix(1195,1176,ss(.05,.6,t)),YG+1,mix(100,103,ss(.05,.6,t)),6,0,0,TAU);g.fill();g.globalAlpha=1-cl((YG-27.6-PL.y)/90,0,.8);g.beginPath();g.ellipse(PL.x,YG+1,26,4.6,0,0,TAU);g.fill();g.globalAlpha=1;
  g.save();g.translate(PL.x,PL.y);g.rotate(PL.a);g.drawImage(I.pal,-28.67,-28.67,57.33,57.33);g.restore();
  if(t<FL+.9&&!GM)preparaM();
  const h=201*I.costume.naturalHeight/I.costume.naturalWidth,fine=t>=FL+.9||!GM;
  if(fine){g.globalAlpha=GM||t>=FL?1:ss(.3,.6,t);if(!GM&&t<.6){g.globalAlpha=1-ss(.3,.6,t);g.drawImage(I.cane,1080,1838,260,192);g.globalAlpha=ss(.3,.6,t);}g.drawImage(I.costume,1175-100.5,YG+4-h,201,h);g.globalAlpha=1;}
  else{GM.fa(t);g.drawImage(GM.c,RM[0],RM[1],RM[2],RM[3]);}}
// ---- il costume si svuota: ogni punto del cane scende al suo posto nel costume steso, un pezzo dopo l'altro
// [punto sul cane in piedi (pixel del suo disegno), punto sul costume steso (pixel del suo disegno), quando parte, quanto ci mette]
const PM=[[110,67, 3,106, .16,.66],[88,110, 105,92, .12,.62],[118,160, 204,48, .02,.56],[104,192, 212,68, .02,.54],[96,250, 190,88, .04,.46],[42,300, 152,134, .06,.44],
 [114,176, 267,17, .02,.55],[204,160, 400,2, .0,.52],[204,190, 400,38, .0,.52],[294,170, 541,25, .05,.55],[165,235, 285,102, .03,.46],[190,315, 310,124, .05,.44],[210,238, 401,118, .02,.48],
 [262,240, 480,108, .06,.48],[247,312, 545,140, .08,.46],[312,225, 560,100, .08,.5],[370,287, 575,118, .07,.5],[250,152, 563,30, .1,.56],[320,172, 622,104, .14,.56],
 [312,47, 633,4, .2,.6],[262,75, 600,28, .19,.58],[248,115, 594,80, .2,.6],[285,148, 640,122, .24,.62],[323,70, 678,60, .2,.62],[380,68, 747,80, .23,.62],[345,125, 700,112, .2,.6],[325,128, 688,108, .2,.6]];
const FL=1.45,MA=PM.map(p=>[1080+p[0]/2,1838+p[1]/2]),MB=PM.map(p=>[1074.5+p[2]*201/760,YG+4-201*148/760+p[3]*201/760]);
// caduta con un piccolo rimbalzo da stoffa
const cade=u=>u<=0?0:u<1?Math.pow(u,1.900)*(1.450-.45*u):1-.075*Math.exp(-3.600*(u-1))*Math.sin((u-1)*8.500);
const puntiM=q=>{const t=q/1.180;return PM.map((p,i)=>{const e=cade((t-p[4])/p[5]),h=ss(0,1,(t-p[4])/p[5]),y=mix(MA[i][1],MB[i][1],e);return[mix(MA[i][0],MB[i][0],h),Math.min(y,YG+3.5)];});};
const TPS=(S,Q)=>{const n=S.length,m=n+3,U=r=>r<1e-9?0:r*Math.log(r),A=[];for(let i=0;i<m;i++){A.push(new Float64Array(2*m));A[i][m+i]=1;}const K=(a,b)=>U(((a[0]-b[0])**2+(a[1]-b[1])**2)/1e4);
  for(let i=0;i<n;i++){for(let j=0;j<n;j++)A[i][j]=K(S[i],S[j])+(i===j?1e-4:0);A[i][n]=A[n][i]=1;A[i][n+1]=A[n+1][i]=(S[i][0]-1180)/100;A[i][n+2]=A[n+2][i]=(S[i][1]-1930)/100;}
  for(let c=0;c<m;c++){let p=c;for(let r=c+1;r<m;r++)if(Math.abs(A[r][c])>Math.abs(A[p][c]))p=r;[A[c],A[p]]=[A[p],A[c]];const d=A[c][c];for(let j=0;j<2*m;j++)A[c][j]/=d;for(let r=0;r<m;r++)if(r!==c){const f=A[r][c];if(f)for(let j=c;j<2*m;j++)A[r][j]-=f*A[c][j];}}
  return Q.map(q=>{const b=new Float64Array(m);for(let i=0;i<n;i++)b[i]=K(q,S[i]);b[n]=1;b[n+1]=(q[0]-1180)/100;b[n+2]=(q[1]-1930)/100;const w=new Float32Array(n);for(let j=0;j<n;j++){let s=0;for(let i=0;i<m;i++)s+=b[i]*A[i][m+j];w[j]=s;}return w;});};
const NX=34,NY=24,RM=[1056,1824,300,188];let GM=null;
function preparaM(){const c=document.createElement('canvas'),r=Math.min(3,Math.max(1.500,o.k*o.d));c.width=Math.round(RM[2]*r);c.height=Math.round(RM[3]*r);const g=c.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:true,preserveDrawingBuffer:true});if(!g)return;
  // il cane con la cerniera gia' aperta, com'e' in quell'istante
  const d=document.createElement('canvas');d.width=520;d.height=384;const X0=X,z0=[zu,zh,zv];zu=1;zh=16;zv=0;X=d.getContext('2d');X.drawImage(I.cane,0,0,520,384);X.setTransform(2,0,0,2,-2160,-3676);zipDietro();orlo(-1);orlo(1);tiretto();X=X0;[zu,zh,zv]=z0;
  const sh=(t,s)=>{const q=g.createShader(t);g.shaderSource(q,s);g.compileShader(q);return q;},p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;attribute vec2 b;varying vec2 v;uniform vec4 r;void main(){v=b;gl_Position=vec4((a.x-r.x)/r.z*2.-1.,1.-(a.y-r.y)/r.w*2.,0.,1.);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,'precision mediump float;varying vec2 v;uniform sampler2D s;uniform float o;void main(){gl_FragColor=texture2D(s,v)*o;}'));g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))return;g.useProgram(p);
  const ix=[];for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const k=j*(NX+1)+i;ix.push(k,k+1,k+NX+1,k+1,k+NX+2,k+NX+1);}g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),g.STATIC_DRAW);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
  const foglio=(im,x,y,w,h,S)=>{const Q=[],uv=[];for(let j=0;j<=NY;j++)for(let i=0;i<=NX;i++){Q.push([x+w*i/NX,y+h*j/NY]);uv.push(i/NX,j/NY);}const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array(uv),g.STATIC_DRAW);return{W:TPS(S,Q),t,b,v:new Float32Array(Q.length*2),p:g.createBuffer()};};
  const la=g.getAttribLocation(p,'a'),lb=g.getAttribLocation(p,'b');g.enableVertexAttribArray(la);g.enableVertexAttribArray(lb);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.viewport(0,0,c.width,c.height);g.uniform4f(g.getUniformLocation(p,'r'),...RM);const lo=g.getUniformLocation(p,'o');
  const h=201*I.costume.naturalHeight/I.costume.naturalWidth,F=[foglio(d,1080,1838,260,192,MA),foglio(I.costume,1074.5,YG+4-h,201,h,MB)];
  GM={c,t:-1,fa(t){g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);const P=puntiM(t),w=ss(.6,.84,t),via=1-ss(.8,.98,t);F.forEach((f,q)=>{const al=q?w:via;if(al<=0)return;for(let i=0;i<f.W.length;i++){let x=0,y=0;const W=f.W[i];for(let j=0;j<P.length;j++){x+=W[j]*P[j][0];y+=W[j]*P[j][1];}f.v[i*2]=x;f.v[i*2+1]=y;}
    g.bindTexture(g.TEXTURE_2D,f.t);g.bindBuffer(g.ARRAY_BUFFER,f.p);g.bufferData(g.ARRAY_BUFFER,f.v,g.DYNAMIC_DRAW);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);g.bindBuffer(g.ARRAY_BUFFER,f.b);g.vertexAttribPointer(lb,2,g.FLOAT,false,0,0);g.uniform1f(lo,al);g.drawElements(g.TRIANGLES,NX*NY*6,g.UNSIGNED_SHORT,0);});},via(){const e=g.getExtension('WEBGL_lose_context');if(e)e.loseContext();}};}
// ---- il muso che spunta
const F={su:0,za:0,c:0,ch:0};
function muso(){if(F.su<=0&&F.za<=0){orlo(1);return;}const m=M.davanti,im=I.davanti,r=im.naturalWidth/m[2],s=S0*1.02,px=1183,l=bordo(.5*zu,1)[1];
  if(F.su>0){X.save();taglioLabbro();X.translate(px+F.c*7,l+3+(1-F.su)*52);X.rotate(F.c*.13);X.scale(s,s);const h=690-m[1];X.drawImage(im,0,0,m[2]*r,h*r,m[0]-1246,-h,m[2],h);if(F.ch>0){X.fillStyle='#978680';for(const e of[1205,1288]){X.beginPath();X.ellipse(e-1246,603-690,21,mix(0,12,F.ch),0,0,TAU);X.fill();}X.strokeStyle='#3b3738';X.lineWidth=4;X.lineCap='round';X.globalAlpha=F.ch;for(const e of[1205,1288]){X.beginPath();X.arc(e-1246,593-690,16,.25*PI,.75*PI);X.stroke();}X.globalAlpha=1;}X.restore();}
  orlo(1);if(F.za>0)for(const e of[[1166,1233,-1],[1259,1326,1]]){const w=e[1]-e[0],y0=681,h=m[1]+m[3]-y0;X.save();const u=e[2]<0?.72:.28,b=bordo(u*zu,1);X.translate(px+(e[0]+w/2-1246)*s,b[1]+3.4+(1-F.za)*5);X.scale(s*F.za,s*F.za);X.beginPath();X.ellipse(0,-h*.42,w*.52,h*.5,0,0,TAU);X.clip();X.drawImage(im,(e[0]-m[0])*r,(y0-m[1])*r,w*r,h*r,-w/2,-h*.9,w,h);X.restore();}}
// ---- la scena
const SG=.45,H1=1.2,H2=2.5,tiro=h=>ss(H1,H1+.35,h)*(1-ss(H1+1.35,H1+1.6,h)),soffio=h=>ss(H2,H2+.12,h)*(1-ss(H2+.75,H2+1.35,h));
let fuT=0,gra=0,T=0,vivo=true,cam=0,fumT=0,parole=[],gia={},fuori=0;
const una=(n,t,f)=>{if(T>=t&&!gia[n]){gia[n]=1;f();}};
// camminata vera: angoli di anca, ginocchio e caviglia di una persona, a ogni decimo di passo (0 = il tallone tocca terra)
const AN=[29,25,16,6,-4,-11,-3,16,28,31],GI=[8,19,20,13,9,15,41,63,49,20],CA=[-1,-5,2,7,10,3,-19,-9,0,2];
const cur=(v,u)=>{u=(u%1+1)%1*10;const i=Math.floor(u),t=u-i,a=v[(i+9)%10],b=v[i%10],c=v[(i+1)%10],d=v[(i+2)%10];return(b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a))))*PI/180;};
const passo=u=>{const a=cur(AN,u)+.05,k=cur(GI,u),c=cur(CA,u);return[a,a-k,a-k+c-.03];};
// punta e tallone rispetto all'anca: chi e' piu' in basso regge il peso
const suolo=l=>{const x=LG[0]*Math.sin(l[0])+LG[1]*Math.sin(l[1]),y=LG[0]*Math.cos(l[0])+LG[1]*Math.cos(l[1]),s=Math.sin(l[2]),c=Math.cos(l[2]),t=[x-18*c+29*s,y+18*s+29*c],p=[x+44*c+29*s,y-44*s+29*c];return t[1]>p[1]?[...t,0]:[...p,1];};
const lerpA=(a,b,t)=>a.map((v,i)=>mix(v,b[i],t));
const VIA=5.2,PAU=1.1,s1=o.grande;
function muovi(dt){T+=dt;
  // zip
  una('z',.25,()=>suona('zip',.9,.93));zu=ss(.25,1.12,T);zv=T<1.2?-.9*Math.sin(PI*ss(.25,1.12,T)):.6*Math.exp(-3*(T-1.2))*Math.sin((T-1.2)*11);
  zh=(T<1.36?1.2*ss(.4,1.05,T):mix(1.2,16,molla((T-1.36)*1.5)))+(T>1.15&&T<1.36?Math.sin((T-1.15)*48)*1.2:0);
  una('sg',TA+.04,()=>suona('affloscia',.8));pallaCade(dt);
  // spunta il muso
  F.za=T<2.8?molla((T-1.44)*1.8):0;F.su=T<1.68?0:T<2.6?molla((T-1.68)*1.35):1-ss(2.6,2.78,T);F.c=T<1.95?0:-ss(1.95,2.1,T)+2*ss(2.24,2.42,T)-ss(2.5,2.62,T);F.ch=ss(2.12,2.17,T)*(1-ss(2.22,2.28,T));
  una('s1',1.46,()=>suona('stoffa',.5));una('s2',2.8,()=>suona('stoffa',.7,1.2));
  // salta fuori, verso destra
  const t0=2.8,d=.76,u=cl((T-t0)/d,0,1);
  if(T>t0){G.vis=1;if(u<1){G.salto=1;G.x=mix(1186,1392,Math.pow(u,1.15));G.y=mix(1975,2012,u);G.h=Math.sin(PI*u)*104+(1-u)*4;const v=ss(0,.35,u),w=ss(.55,1,u);G.t=mix(.4,.08,ss(.2,.8,u))-.16*Math.sin(PI*u);G.c=-.2*(1-u);G.l1=lerpA([1.1,-.3,.2],lerpA([.7,-.7,-.4],[.3,-.05,0],w),v);G.l2=lerpA([.85,-.55,0],lerpA([.1,-1.1,-.8],[-.15,-.45,0],w),v);G.m1=lerpA([100,-70],[80,40],u);G.m2=lerpA([85,-90],[-50,90],u);G.sq=-.05*Math.sin(PI*u);}
    una('at',t0+d,()=>{G.salto=0;G.h=0;G.sq=.2;for(let i=0;i<6;i++)fumo(G.x+caso(-12,12),G.y-2,caso(-50,50),caso(-20,-4),caso(2,3.6),.6,.4);});}
  if(T<VIA)G.hp=Math.max(suolo(G.l1)[1],suolo(G.l2)[1]);
  G.sq=G.salto?G.sq:vai(G.sq,0,11,dt);G.coda+=dt*(G.vx>5?4:2.2);
  if(T>t0+d&&T<VIA){const q=T-t0-d,giu=1-ss(0,.42,q);G.x=1392;G.y=2012;G.l1=[.6*giu+.03,-.5*giu+.02,0];G.l2=[.48*giu-.05,-.55*giu-.05,0];
    // un sospiro solo
    const i1=ss(.42,1.0,q)*(1-ss(1.05,1.6,q)),i2=ss(1.05,1.6,q);G.sp=-15*i1+7*i2;G.t=.06+.3*giu-.12*i1+.07*i2;G.c=.05+.1*giu-.2*i1+.16*i2;G.m1=[8-6*i1,205];G.m2=[-6-6*i1,205];
    una('so',t0+d+1.0,()=>suona('sospira',1));if(q>1.1&&q<1.65&&Math.random()<dt*18){const b=daSch(inBocca);fumo(b[0]+2,b[1],caso(36,70),caso(-6,8),caso(1,1.9),.6,.4);}
    G.faccia=q>1.08&&q<1.8?'soffia':'testa';}
  if(T>=VIA){const q=T-VIA,e=ss(PAU,PAU+.42,q);if(!gia.w){gia.w=1;G.p=.56;G.ini=[G.l1.slice(),G.l2.slice(),G.t,G.c,G.sp];G.vx=0;}
    // il ritmo: circa due passi al secondo, parte piano
    G.p+=(q<PAU?0:dt)*1.06*(1-.14*gra)*o.passo/Math.pow(G.s,.22)*mix(.55,1,e);const a=lerpA(G.ini[0],passo(G.p),e),b=lerpA(G.ini[1],passo(G.p+.5),e);
    const A0=suolo(G.l1),B0=suolo(G.l2),A1=suolo(a),B1=suolo(b),reg=A1[1]>=B1[1],p0=reg?A0:B0,p1=reg?A1:B1;
    // il corpo avanza esattamente quanto il piede d'appoggio va indietro: non scivola
    const f=(l0,l1,k)=>{const u=k?44:-18;const X_=l=>LG[0]*Math.sin(l[0])+LG[1]*Math.sin(l[1])+u*Math.cos(l[2])+29*Math.sin(l[2]);return X_(l0)-X_(l1);},v=f(reg?G.l1:G.l2,reg?a:b,p1[2])*S0*G.s/dt;
    G.l1=a;G.l2=b;G.vx=vai(G.vx,cl(v,0,420),16,dt);G.x+=G.vx*dt;G.hp=vai(G.hp,Math.max(A1[1],B1[1]),34,dt);
    const y1=o.basso-14,pr=ss(1392,mix(1392,o.dx,.8),G.x);G.y=mix(2012,y1,pr);G.s=mix(1,s1,pr);
    // busto, spalle, testa: il busto molleggia, la testa resta quasi ferma
    const P2=G.p*TAU;G.t=mix(G.ini[2],.15+.022*Math.sin(P2*2+.9),e);G.c=mix(G.ini[3],.06-.02*Math.sin(P2*2+.5)+.018*Math.sin(P2),e);G.sp=mix(G.ini[4],3+2.4*Math.sin(P2*2+1.7),e);
    const bra=u=>{const w=Math.cos((u-.04)*TAU),a=(.05-.36*w)-G.t*.35,go=.2+.2*(.5-.5*Math.cos((u+.42)*TAU));return mano([a,a+go]);};
    let m1=lerpA([4,205],bra(G.p),e),m2=lerpA([-8,205],bra(G.p+.5),e);
    // l'accende senza fermarsi
    const h=q+.05,BO=[112,-120],AC=[162,-58],die=ss(0,.25,h)*(1-ss(.32,.62,h)),boc=ss(.32,.62,h)*(1-ss(.78,1.0,h)),acc=ss(.86,1.12,h)*(1-ss(1.72,2.0,h));
    m1=lerpA(m1,[-46,176],die);m1=lerpA(m1,BO,boc);m1=lerpA(m1,AC,acc);m2=lerpA(m2,[104,-84],ss(.95,1.15,h)*(1-ss(1.6,1.85,h))*.0);G.m1=m1;G.m2=m2;
    G.cg=h<.28?0:h<.68?2:1;G.acd=h>.88&&h<1.9?(h>1.14&&h<1.62?2:1):0;una('ac',VIA+1.05,()=>suona('accende',.8));G.ace=h<1.32?0:h<2.2?ss(1.32,1.5,h)*(.6+.4*Math.sin(PI*ss(1.5,2.15,h))):.55+.12*Math.sin(T*3)+.55*tiro(h);
    G.c+=.1*ss(.9,1.15,h)*(1-ss(1.6,1.85,h));
    // mentre se ne va si gratta il sedere: il gomito va indietro, tre grattate, una pausa, altre due
    const gr=ss(2.05,2.4,h-SG)*(1-ss(3.75,4.05,h-SG)),gh=h-2.42-SG,on=(gh>0&&gh<.62)||(gh>.8&&gh<1.22)?1:0;gra=vai(gra,on,18,dt);if(gr>0){const s=Math.sin(T*30);G.m1=lerpA(G.m1,[-90+s*3*gra,178+s*11*gra],gr);G.c-=.05*gr;G.t+=.02*gr;}
    
    // il tiro: inspira (il petto si gonfia, la brace si accende), trattiene, poi soffia fuori il fumo
    
    const ti=tiro(h),so=soffio(h);G.c+=-.07*ti+.05*so;G.t-=.035*ti-.02*so;G.sp-=5*ti;G.faccia=so>.04?'soffia':'testa';
    if(so>.05&&G.vis){fuT-=dt;while(fuT<0){fuT+=.017;const b=daSch(inBocca),z=G.s,c=Math.random();fumo(b[0]+3*z,b[1]+caso(-.6,.6),G.vx+caso(95,170)*z*(.5+.5*so),caso(-26,-4)*z,mix(1.7,3.6,c)*z,caso(1.5,2.6),.5);P[P.length-1].k=.95;}}
    una('fine',1e9,()=>{});if(G.x-56*G.s>o.dx){G.vis=0;G.ace=0;if(!gia.via){gia.via=1;if(A)ug.gain.setTargetAtTime(0,A.currentTime+.1,.35);}fuori+=dt;if(fuori>1.35)chiudi();}}
  if(G.ace>0){fumT-=dt;if(fumT<0){fumT=.1;const b=daSch(punta);fumo(b[0],b[1],caso(-6,2)-G.vx*.05,caso(-34,-20),caso(.8,1.5)*G.s,caso(1.2,1.9),.42);}}
  muoviP(dt);}
function disegna(){X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,cv.width,cv.height);const k=o.k*o.d;X.setTransform(k,0,0,k,o.ox*o.d,o.oy*o.d);
  if(T>=TA){costume(X,T-TA);
    if(G.vis){const a=.26*(1-cl(G.h/150,0,.8))*ss(TA,TA+.25,T);X.fillStyle='rgba(18,44,26,'+a+')';X.beginPath();X.ellipse(G.x+2*G.s,G.y,24*G.s,4*G.s,0,0,TAU);X.fill();gatto();}disP();return;}
  if(T>2.1)gemello(ss(2.12,2.75,T));
  zipDietro();orlo(-1);if(G.vis&&T<TA+.03){X.save();taglioLabbro();gatto();X.restore();orlo(1);tiretto();}else{muso();tiretto();if(G.vis){const a=.26*(1-cl(G.h/150,0,.8));X.fillStyle='rgba(18,44,26,'+a+')';X.beginPath();X.ellipse(G.x+2*G.s,G.y,24*G.s,4*G.s,0,0,TAU);X.fill();gatto();}}
  disP();}
let ora=0;function giro(t){if(!vivo)return;if(!o.ok()){chiudi();return;}const dt=Math.min(.034,ora?(t-ora)/1000:.016);ora=t;if(!api.fermo){muovi(dt/2);muovi(dt/2);disegna();}requestAnimationFrame(giro);}
function chiudi(){if(!vivo)return;vivo=false;if(A&&!o.ctx)try{A.close();}catch(e){}if(A&&o.ctx)ug.disconnect();o.fine();if(GM)GM.via();}
const api={chiudi,uscito:()=>fuori>0,timbro:g=>costume(g,9),muovi,disegna,G,fermo:false,get T(){return T;}};
Promise.all([carica,pronti]).then(()=>requestAnimationFrame(giro));
return api;};
