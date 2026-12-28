// ================= GLI IMPREVISTI, UNO PER UNO =================
const zsK=(C,k,d)=>{C.rel[k]=Math.max(0,Math.min(100,(C.rel[k]||0)+d));return [k,d];};
function zsP(o){return new Promise(ok=>{st='hub';ZDIR='';frame(zHead(o.t,o.k||'',null)+'<div class="zc zak zsn">'+(o.x||[]).map(t=>'<p class="zp1">'+t+'</p>').join('')+'</div>'+(o.b.length===2?'<div class="zg2">'+zBtn('zs0',o.b[0],'')+zBtn('zs1',o.b[1],'',true)+'</div>':zBtn('zs0',o.b[0],'',true)));o.b.forEach((_,i)=>zOn('zs'+i,()=>{for(const b of UI.querySelectorAll('.zsheet button'))b.disabled=true;ok(i);}));});}
// il pannello se ne va e resta solo la scena
function zsVia(){const p=UI.querySelector('.zsheet');if(!p)return Promise.resolve();za(p,[{transform:'none'},{transform:'translateY(105%)'}],{duration:300,easing:'cubic-bezier(.5,0,.75,.2)',fill:'both'});return new Promise(k=>setTimeout(()=>{if(p.isConnected)UI.replaceChildren();k();},ZCALM?0:290));}
function zsE(C,t,R,o){o=o||{};return new Promise(ok=>{st='hub';carSave();const row=([k,d])=>{const e=k==='nrg',v=Math.round(e?C.energy:C.rel[k]||0);return zRow({label:e?'Energia':k==='sk'?'Abilità':esc(rln(C,k)),value:d?(d>0?'+':'−')+Math.abs(d)+(k==='sk'?'':'%'):'intatta',valCol:d?(d>0?'var(--green)':'var(--red)'):'',bar:k==='sk'?null:v,barCol:e?zEnergyCol(v):v>=50?'var(--green)':v>=25?'var(--gold)':'var(--red)'});};
  frame(zHead(t,o.k||'',null)+(o.x?'<div class="zc zak zsn"><p class="zp1">'+o.x+'</p></div>':'')+(R.length?'<div class="zc tight">'+R.map(row).join('')+'</div>':'')+zBtn('zs0','Continua','',true));zOn('zs0',ok);});}
const zsNrg=(C,d)=>{C.energy=Math.max(0,Math.min(100,C.energy+d));return ['nrg',d];};
const ZSX={};
// ---------- attrezzi comuni ----------
// da un punto dello schermo alle coordinate "davanti a noi"
const zsInv=(S,px,py)=>[(px-S.sx*1.4)/S.W*1000,(S.base+4-py+S.sy*1.4)*1000/S.W/(S.ks||1)];
// un oggetto appeso a un punto (u,v) di un personaggio: lo segue anche quando il personaggio si piega
function zsAppeso(G,n,o){const Z=ZSCN,s=Z.figura(n,Object.assign({sys:'s',z:G.z+.1,oy:0},o));s.prima=()=>{const p=Z.pt(G,s.su,s.sv),q=zsInv(Z.S,p[0],p[1]);s.x=q[0];s.y=q[1]+s.oy;if(s.segue){s.al=G.al;s.kx=G.kx;s.ky=G.ky;}};return s;}
// quale fidanzata (1-3) o quale figlia del mister ('f1'-'f4'), e i suoi disegni
const zsGfId=C=>C.gfn==='fm'?'f'+(C.incV||C.fgV||1):''+(C.gfV||1);
const zsGn=(id,k)=>id[0]==='f'?({sogna:'film',chiede:'invita',offesa:'choc',felice:'invita',testa:'testaf'})[k]+id.slice(1):k+id;
const zsGI=id=>['sogna','chiede','offesa','felice','testa'].map(k=>zsGn(id,k));
const ZSDITO={1:[.27,.68],2:[.2,.68],3:[.15,.72]};
// ---------- il pitbull ----------
ZSX.cane={I:['b_cortile','moglie','saluta','snob','trascina','contenta','seduto','girata','pronto','strozza','frena','mastica','siluro','tira','sdraiato','c1','c2','c3','c4','c5','c6','borsetta','occhiali','occhialirotti','vaso','vasorotto','mutande','lenzuolo','calzino','ciabatta2','sedia','annaffiatoio','polvere','scia','botto','chiavi','luce2','luce3'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,GY=1088,r=(a,b)=>a+Math.random()*(b-a),dice=(t,ms)=>typeof zsDice==='function'?zsDice(t,ms):att(ms);
  S.fondo=[.043,.184,.11];S.nero=0;for(const n of ['polvere','botto','scia'])S.F[n]=S.I[n];S.cam0={x:560,fy:1170,vw:820};
  const bg=Z.fondoI('b_cortile'),sera={k:0},U=new Set(),TT=[],mix=(a,k)=>a.map(v=>1+(v-1)*k),W=(n,o)=>{const s=F(n,o);TT.push(s);return s;};S.passo=(t,dt)=>{for(const f of U)f(t,dt);};
  const eL=()=>S.cam.x-S.cam.vw/2,eR=()=>S.cam.x+S.cam.vw/2,inv=p=>{const k=S.W/S.cam.vw;return [(p[0]-S.sx-S.W/2)/k+S.cam.x,(p[1]-S.sy-S.base)/k+S.cam.fy];},bpx=()=>.29*S.H,fr=()=>Math.min(.5,(bpx()+12)/S.H),fyL=vw=>Math.min(GY/(1-fr()),GY+fr()*S.H*vw/S.W);
  // da giorno a sera: il cortile si scurisce e si accendono, una alla volta, il lampione e le finestre
  const LUCI=[[.3,[[346,462,366,496]],[356,480,300]],[.5,[[640,530,810,740,'luce2']],[725,640,380]],[.7,[[640,150,810,350,'luce3']],[725,250,380]]],acc=[0,0,0];
  const luci=F('px',{z:.5});luci.fa=t=>{const k=sera.k,kk=S.W/S.cam.vw;bg.col=mix([.4,.47,.8],k);const c=mix([.64,.68,.94],k);for(const s of TT)s.col=c;LUCI.forEach(([th,R,[x,y,g]],i)=>{if(k<th)return;if(!acc[i]){acc[i]=1;zTin&&zTin(6+i*3,.03);}for(const [x0,y0,x1,y1,m] of R)Z.quad(m?S.I[m]:S.F.px,[Z.mP(x0,y0),Z.mP(x1,y0),Z.mP(x0,y1),Z.mP(x1,y1)],m?[1,1,1]:[1,.84,.45],1);const p=Z.mP(x,y);segno('bagliore',p[0],p[1],g*kk,g*kk,0,[1,.76,.38],.45*(.92+.08*Math.sin(t*3+x)),true);});};
  // il cane
  const POSE={seduto:[262,.5],girata:[262,.5],pronto:[225,.6],strozza:[205,.72],frena:[210,.4],mastica:[232,.5],siluro:[150,.6],tira:[250,.5],sdraiato:[285,.5],c:[235,.651]},COL={seduto:[.52,.515],girata:[.5,.42],pronto:[.85,.72],strozza:[.75,.33],tira:[.75,.42],mastica:[.55,.3],c:[.651,.42],frena:[.3,.33],siluro:[.8,.3],sdraiato:[.5,.45]},ch=n=>/^c\d$/.test(n)?'c':n;
  const D=W('seduto',{x:640,y:GY,h:262,z:3,vivo:.9}),posa=(n,pin)=>{const p=POSE[ch(n)];D.n=n;D.im=S.I[n];D.asp=D.im.width/D.im.height;D.h=p[0];D.ax=p[1];D.pin=pin||[];D.vivo=0;D.a=0;D.y=GY;},pop=(kx,ky,ms)=>{D.kx=kx;D.ky=ky;return tw(D,{kx:1,ky:1},ms||260,'b');};
  const om=F('tondo',{z:1});om.fa=()=>{const p=Z.mP(D.x,GY-3),k=S.W/S.cam.vw;segno('tondo',p[0],p[1],D.h*D.asp*.62*k,26*k,0,'#5d4a30',.3);};
  const tst={u:.45,v:.22,r:.4,a:0,pu:.48,pv:.42},oc1={u:.31,v:.285,r:.075,ky:1},oc2={u:.585,v:.2,r:.075,ky:1},coda={u:.04,v:.82,r:.2,a:0,pu:.12,pv:.92};D.pin=[tst,oc1,oc2,coda];
  // prima del tocco sta seduto, buonissimo: scodinzola, inclina la testa, sbatte gli occhi
  const buono=t=>{if(D.n!=='seduto')return;coda.a=Math.sin(t*11)*.4*(.55+.45*Math.sin(t*1.3));tst.a=Math.sin(t*.9)*.09+Math.sin(t*2.3)*.02;oc1.ky=oc2.ky=t%3.1<.13?.12:1;};U.add(buono);
  // la corsa: sei pose a sedici al secondo, stessa grandezza e stesso appoggio; dietro la scia e le nuvolette
  let run=null,vx=0,px0=D.x,pol=0;const sc=F('scia',{z:2.9,h:80,ax:1,ay:.5,al:0});
  U.add((t,dt)=>{vx=dt>0?(D.x-px0)/dt:0;px0=D.x;const fast=Math.abs(vx)>900;sc.al=fast?1:0;if(fast){const d=vx>0?1:-1;sc.fx=d;sc.x=D.x-d*D.h*D.asp*.36;sc.y=GY-D.h*.42+r(-8,8);sc.kx=r(.8,1.5);sc.col=TT[0].col;}
    if(run){run.f+=dt*16;const n='c'+((run.f|0)%6+1);if(D.n!==n){D.n=n;D.im=S.I[n];}D.fx=run.dir;}
    pol+=dt;if((run||D.n==='siluro'||D.n==='frena')&&Math.abs(vx)>300&&pol>.06){pol=0;const p=Z.mP(D.x-(vx>0?1:-1)*D.h*.5,GY-12);Z.spargi('polvere',1,{x:p[0],y:p[1],v:50,s:D.n==='frena'?44:30,d:.42,c:'#ffffff',g:-50,a:-1.57,da:.9,w:1.5,cr:-.75});}});
  const corri=(x0,x1,ms,e)=>{posa('c1');run={dir:x1>x0?1:-1,f:r(0,6)};D.fx=run.dir;D.x=x0;D.kx=1.08;return tw(D,{x:x1},ms,e||'l').then(()=>{run=null;D.kx=1;});};
  const sfreccia=(x0,x1,ms)=>{run=null;posa('siluro');D.fx=x1>x0?1:-1;D.x=x0;D.kx=1.25;D.ky=.9;zNota(700,240,ms/1000,.06,'sawtooth');return tw(D,{x:x1},ms,'l').then(()=>{D.kx=D.ky=1;});};
  // quello che porta in bocca
  const boc=W('mutande',{z:3.1,h:90,ax:.1,ay:.1,al:0});boc.prima=t=>{if(!boc.al)return;const q=inv(pt(D,.84,.44));boc.x=q[0];boc.y=q[1];boc.fx=-D.fx;boc.a=D.fx*(.5+Math.sin(t*38)*.3);};const porta=(n,h)=>{if(!n){boc.al=0;return;}boc.n=n;boc.im=S.I[n];boc.asp=boc.im.width/boc.im.height;boc.h=h||90;boc.al=1;};
  // le cose che volano e restano per terra
  const vola=(n,o)=>{const s=W(n,{x:o.x0,y:o.y0,h:o.h,z:o.z||2.5,ax:.5,ay:.5}),p={u:0};s.prima=()=>{const u=p.u;s.x=o.x0+(o.x1-o.x0)*u;s.y=o.y0+(o.y1-o.y0)*u-Math.sin(u*Math.PI)*o.alt;s.a=(o.giri||0)*u*6.283+(o.a1||0);};return tw(p,{u:1},o.ms,'l').then(()=>{s.prima=null;s.kx=1.25;s.ky=.7;tw(s,{kx:1,ky:1},300,'b');zTock(3,.1);return s;});};
  const botto=(x,y,s)=>{const p=Z.mP(x,y);Z.spargi('botto',1,{x:p[0],y:p[1],v:0,s:s||70,d:.22,g:0,w:0,c:'#ffffff',cr:.5});Z.spargi('polvere',4,{x:p[0],y:p[1],v:170,s:38,d:.5,g:-30,w:2,c:'#ffffff',cr:-.6});};
  const vaso=W('vaso',{x:470,y:1082,h:140,z:2}),bors=W('borsetta',{x:795,y:1084,h:104,z:2.2});
  // la signora e il guinzaglio
  const Mo=F('moglie',{sys:'s',x:235,h:640,z:6,ax:.45,vivo:1}),tm={u:.45,v:.25,r:.4,a:0,pu:.5,pv:.48};Mo.pin=[tm];U.add(t=>{tm.a=Math.sin(t*1.4)*.04;});
  const parla=(M,x)=>{const u=S.W/1000*S.ks;return tw(M,{h:(bpx()+18)/u,y:.45*bpx()/u,x},320,'o');};
  const cat={on:1,A:()=>pt(Mo,.93,.985),t:0,n:15};const ca=F('px',{z:4});ca.fa=()=>{if(!cat.on)return;const cc=COL[ch(D.n)],a=cat.A(),b=pt(D,cc[0],cc[1]),L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=S.W/S.cam.vw,n=cat.n,T=cat.t,fl=Math.max(0,1-T)*70*k,vb=T>.9?(T-.8)*5*k:0,ang=Math.atan2(b[1]-a[1],b[0]-a[0]),c=T>1.05?[1,.7,.62]:TT[0].col;let px=a[0],py=a[1];
    for(let i=1;i<=n;i++){const u=i/n,x=a[0]+(b[0]-a[0])*u-Math.sin(ang)*Math.sin(u*Math.PI*3+S.t*70)*vb,y=a[1]+(b[1]-a[1])*u+Math.sin(u*Math.PI)*fl+Math.cos(ang)*Math.sin(u*Math.PI*3+S.t*70)*vb,l=Math.hypot(x-px,y-py);segno(i%2?'maglia':'taglio',(x+px)/2,(y+py)/2,l*1.5,Math.min(l*1.35,17*k*1.35)/(T>1?1+(T-1)*1.2:1),Math.atan2(y-py,x-px),c,1);px=x;py=y;}};
  S.oy=.77;
  const s=await zsP({k:'Imprevisto',t:'È buonissimo',x:['La moglie del mister ti chiede di tenerle il cane fino a stasera.'],b:['No','Va bene']});S.oy=.7;zsVia();
  // le tre pose di passaggio: gira la testa con gli occhi a fessura, si abbassa pronto, parte
  const occhiata=async d=>{posa('girata');D.fx=d;pop(.9,1.1,220);zTock(6,.12);await att(330);},pronto=async d=>{posa('pronto',[{u:.25,v:.25,r:.4,a:0,pu:.35,pv:.7}]);D.fx=d;const cu=D.pin[0],f=t=>{cu.a=Math.sin(t*34)*.09;};U.add(f);D.kx=1.18;D.ky=.8;tw(D,{kx:1.06,ky:.92},240,'o');await tw(D,{x:D.x-d*26},240,'o');U.delete(f);};
  if(!s){ // ---------- NO: lei fa la snob, lui le distrugge la borsetta e se la porta via
    tw(S.cam0,{x:500,fy:GY/(1-fr()),vw:760},350,'o');Z.cambia(Mo,'snob',{ax:.5});Mo.pin=[tm];tm.u=.6;tm.pu=.6;parla(Mo,150);const oc=zsAppeso(Mo,'occhiali',{su:.72,sv:.07,ax:.5,ay:.5,h:50,a:.3});oc.prima0=oc.prima;oc.prima=()=>{oc.prima0();oc.h=Mo.h*.09;};
    const fine=dice('Va bene, io e mio marito ne terremo conto',3200);
    await att(150);await occhiata(1);await pronto(1);await corri(D.x,690,110,'i');
    // la borsetta
    bors.al=0;posa('mastica',[{u:.78,v:.45,r:.45,a:0,pu:.6,pv:.3}]);D.fx=1;pop(1.2,.82,200);zVib([20,30,20,30,20]);const te=D.pin[0];let k=0;const mord=(t,dt)=>{const q=Math.sin(t*34);te.a=q*.3;D.x=690+q*7;D.a=q*.03;k+=dt;if(k>.05){k=0;const p=pt(D,.82,.6);Z.spargi(['px','px','tondo'],2,{x:p[0],y:p[1],v:330,s:9,d:.8,c:['#e0a526','#1f8f8c','#f7f3e3','#c98f1c'],a:-1.57,da:1.4,q:1.2,g:S.H*.9,w:14});if(Math.random()<.4)zNota(130+Math.random()*60,70,.08,.1,'sawtooth');}};U.add(mord);
    await att(300);vola('chiavi',{x0:760,y0:1000,x1:560,y1:GY-22,alt:260,giri:1.5,h:70,ms:520});await att(600);U.delete(mord);
    // la molla, poi via
    Object.assign(bors,{al:1,x:770,y:GY-18,ay:.5,a:1.9,ky:.55,h:96});posa('pronto');D.fx=1;D.kx=1.2;D.ky=.78;tw(S.cam0,{x:651},400);await tw(D,{x:D.x-30,kx:1.05,ky:.94},200,'o');cat.t=.2;tw(cat,{t:1},150,'i');await corri(D.x,830,150,'i');
    posa('tira',[{u:.68,v:.33,r:.3,k:1.25}]);D.fx=1;D.kx=1.3;D.ky=.85;cat.t=1.35;zTonf(.6);zVib([30,20,60]);Z.scossa(6,.3);await tw(D,{kx:.92,ky:1.06,x:812},170,'b');await att(140);
    // lei parte impettita; gli occhiali restano un attimo per aria
    const hp=pt(Mo,.72,.07),hq=zsInv(S,hp[0],hp[1]);oc.prima=null;oc.x=hq[0];oc.y=hq[1];Z.cambia(Mo,'trascina',{ax:.3});Mo.pin=[];Mo.kx=1.25;Mo.ky=.9;cat.A=()=>pt(Mo,.97,.5);cat.t=1.1;sfx('oh');zVib(40);
    const via=[corri(D.x,eR()+500,420,'i'),tw(Mo,{x:1500,a:.1},430,'i')];tw(oc,{a:6.6},330,'l');await att(260);await tw(oc,{y:zsInv(S,0,Z.mP(0,GY-10)[1])[1]},230,'i');
    {const p=Z.sP(oc.x,oc.y),q=inv(p);oc.al=0;const g=W('occhialirotti',{x:q[0],y:q[1],h:44,z:2.4,ax:.5,ay:.7,a:.15});g.kx=1.4;tw(g,{kx:1},260,'b');Z.spargi('botto',1,{x:p[0],y:p[1],v:0,s:60,d:.2,g:0,w:0,c:'#ffffff',cr:.5});Z.spargi('px',8,{x:p[0],y:p[1],v:260,s:7,d:.6,c:['#0a2442','#7ba7d3'],a:-1.57,da:1.2,w:14});}zNota(2400,900,.1,.14,'triangle');zTonf(.3);await Promise.all(via);cat.on=0;await fine;S.oy=.8;tw(S.cam0,{fy:1200,x:560,vw:560},420,'o');
    return zsE(C,'Se l\'è legata al dito',[zsK(C,'boss',-12)]);}
  // ---------- SÌ: lei saluta e va, lo strappo, il finimondo mentre viene sera, gli occhioni, lei torna
  tw(S.cam0,{x:560,fy:1250,vw:900},400);Z.cambia(Mo,'saluta');Mo.ax=.45;cat.A=()=>Z.mP(385,772);const man={u:.15,v:.1,r:.32,a:0,pu:.2,pv:.45};Mo.pin=[man];const sal=t=>{man.a=Math.sin(t*15)*.22;};U.add(sal);
  (async()=>{await att(520);await tw(Mo,{x:-520},330,'i');U.delete(sal);Mo.al=0;})();
  await att(430);await occhiata(1);await att(120);await pronto(1);
  // lo strappo: uno solo. La testa si ferma, il resto no
  cat.t=.3;tw(cat,{t:1},110,'i');await corri(D.x,770,120,'i');
  {const co={u:.75,v:.36,r:.13,kx:.5},cul={u:.2,v:.6,r:.5,a:0,dx:0,pu:.6,pv:.45};posa('strozza',[co,cul]);D.fx=1;cat.t=1.5;zTonf(.6);zVib([30,20,30,20,60]);Z.scossa(5,.3);sfx('oh');const f=t=>{cul.a=Math.sin(t*46)*.16;cul.dx=.03+Math.sin(t*46)*.02;cat.t=1.35+Math.sin(t*30)*.2;if(Math.random()<.5){const p=Z.mP(385,772);Z.spargi('px',1,{x:p[0],y:p[1],v:200,s:5,d:.35,c:['#e0a526','#f7f3e3'],g:300});}};U.add(f);
    D.x=812;D.kx=1.28;D.ky=.84;await tw(D,{x:782,kx:.96,ky:1.03},150,'o');await tw(D,{x:820,kx:1.32,ky:.82},170,'io');await tw(D,{x:790,kx:1},110,'o');U.delete(f);}
  cat.on=0;{const p=pt(D,.6,.35);Z.spargi(['maglia','taglio'],15,{x:p[0]-S.W*.25,y:p[1]+10,rx:S.W*.25,ry:16,v:480,s:20,d:1,a:-1.5,da:1.3,w:16});}botto(385,772,60);zTonf(.75);zVib([40,30,70]);Z.scossa(10,.4);
  const M=260;tw(sera,{k:1},3300,'l');
  tw(bors,{x:eR()+300,y:GY-260,a:5},260,'l');await sfreccia(D.x,eR()+M,170);
  // 1: torna da destra con le mutande, rompe il vaso
  botto(eR()-10,GY-120,90);Z.scossa(7,.3);zTonf(.5);vola('sedia',{x0:eR()+80,y0:GY-200,x1:800,y1:GY-70,alt:230,giri:-1.25,h:150,ms:420,z:2.1});vola('calzino',{x0:eR()+40,y0:GY-260,x1:610,y1:GY-28,alt:330,giri:1.6,h:64,ms:560});
  porta('mutande',96);(async()=>{await att(290);vaso.al=0;const v=W('vasorotto',{x:480,y:1086,h:92,z:2});v.kx=1.3;tw(v,{kx:1},250,'b');botto(470,GY-70,70);zNota(1800,700,.1,.13,'triangle');const p=Z.mP(470,GY-60);Z.spargi('px',9,{x:p[0],y:p[1],v:330,s:9,d:.7,c:['#d55d38','#5f9a55','#4a3526'],a:-1.57,da:1.2,w:14});})();
  await corri(eR()+M,eL()-M,470);porta(null);
  // 2: da sinistra come un siluro; lenzuolo sul lampione, annaffiatoio
  botto(eL()+10,GY-130,90);Z.scossa(7,.3);zTonf(.5);(async()=>{const l=await vola('lenzuolo',{x0:eL()-60,y0:GY-180,x1:372,y1:520,alt:330,giri:.5,a1:0,h:150,ms:520,z:2.6}),t0=S.t;l.ay=.05;l.y-=70;l.prima=()=>{const e=S.t-t0;l.a=Math.sin(e*6)*.25*Math.exp(-e*.9);};})();vola('annaffiatoio',{x0:eL()-60,y0:GY-240,x1:420,y1:GY-44,alt:260,giri:1.3,h:100,ms:560});
  await sfreccia(eL()-M,eR()+M,300);
  // 3: da destra con la ciabatta, e un salto sopra la sedia
  botto(eR()-10,GY-150,80);Z.scossa(5,.25);zTonf(.4);vola('mutande',{x0:eR()+40,y0:GY-300,x1:735,y1:300,alt:160,giri:1,h:110,ms:480,z:.9}).then(m=>{m.ay=.1;const t0=S.t;m.prima=()=>{const e=S.t-t0;m.a=Math.sin(e*5)*.2*Math.exp(-e);};});
  porta('ciabatta2',84);{const sal={u:0};tw(sal,{u:1},440,'l');const f=()=>{D.y=GY-Math.max(0,Math.sin((sal.u-.1)*Math.PI/.5))*(sal.u>.1&&sal.u<.6?120:0);};U.add(f);await corri(eR()+M,eL()-M,440);U.delete(f);}porta(null);
  // 4: ancora da sinistra, col lenzuolo dell'altro mondo: la bambola non si vede ancora
  botto(eL()+10,GY-110,80);Z.scossa(5,.25);zTonf(.4);vola('ciabatta2',{x0:eL()-40,y0:GY-200,x1:560,y1:GY-30,alt:300,giri:-2,h:66,ms:520});
  await sfreccia(eL()-M,eR()+M,260);botto(eR()-10,GY-120,90);Z.scossa(8,.3);zTonf(.55);
  // rientra da sinistra, frena, scivola, si siede con gli occhioni
  await corri(eL()-M,430,230);posa('frena',[]);D.fx=1;D.kx=1.2;D.ky=.86;zNota(900,300,.3,.09,'sawtooth');tw(S.cam0,{x:640,fy:1190,vw:430},700,'o');await tw(D,{x:640,kx:1,ky:1},330,'o');
  const o1={u:.365,v:.24,r:.08,ky:1},o2={u:.635,v:.24,r:.08,ky:1},tt={u:.5,v:.25,r:.42,a:0,pu:.5,pv:.5};posa('sdraiato',[o1,o2,tt]);D.fx=1;D.vivo=.8;pop(1.22,.76,420);zTock(9,.2);const dolce=t=>{tt.a=Math.sin(t*2.2)*.08;};U.add(dolce);
  const t0=S.t;S.sopra=()=>{const e=S.t-t0-.25;if(e<0)return;for(const [u,v] of [[.385,.222],[.655,.222]]){const p=pt(D,u,v),k=Math.max(0,Math.sin(e*3.1))*S.W*.055;segno('stella',p[0],p[1],k,k,e*1.2,'#ffffff',.95);}};zTin&&zTin(12,.05);
  await att(620);o1.ky=o2.ky=.1;await att(110);o1.ky=o2.ky=1;await att(380);
  // torna lei, contenta
  Z.cambia(Mo,'contenta',{ax:.5});Mo.pin=[tm];tm.u=.5;tm.pu=.5;Mo.al=1;Mo.col=[.8,.82,.98];{const u=S.W/1000*S.ks;Mo.h=(bpx()+18)/u/.86;Mo.y=.3*bpx()/u;}Mo.x=-400;const fine=dice('Grazie tesoro, sapevo che potevo contare su di te',2700);setTimeout(()=>tw(S.cam0,{x:D.x-95,fy:fyL(430)},320,'o'),90);await tw(Mo,{x:225},420,'b');await att(900);o1.ky=o2.ky=.1;await att(110);o1.ky=o2.ky=1;await fine;S.sopra=null;tw(S.cam0,{fy:1200},260);
  await zsE(C,'Non è rimasto niente',[zsK(C,'boss',10),zsNrg(C,-30)]);}};
// ---------- il dito gonfio ----------
ZSX.dito={I:['b_stanza','dito','ciuccia','contento','offeso'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z;S.cam0={x:560,fy:1120,vw:900};Z.fondoI('b_stanza');
  const G=F('dito',{sys:'s',x:500,h:20,z:5,vivo:1}),P={u:.2,v:.18,r:.26,k:1},bo={u:.42,v:.36,r:.14,kx:1};let su=1;G.h=860;G.y=-900;G.pin=[P];
  const alo=F('bagliore',{z:4.9});alo.fa=()=>{if(!su)return;const p=pt(G,P.u,P.v),k=(P.k-1)*S.W*2.6;segno('bagliore',p[0],p[1],k,k,0,'#d55d38',.6);};
  // il dito pulsa come un cuore: due colpi e una pausa
  const bat=t=>{const u=(t*1.15)%1;return Math.max(0,Math.sin(u*Math.PI*4.2))*(u<.24?1:u<.48?.7:0);};
  S.passo=t=>{P.k=1+.28*bat(t)*su;if(G.n==='ciuccia'){bo.kx=1-.1*Math.max(0,Math.sin(t*6));}};
  let giri=true;(async()=>{let n=0;while(giri&&!S.fin){await att(2600);if(!giri||S.fin)return;n++;if(n%2){Z.cambia(G,'ciuccia');P.u=.33;P.v=.33;P.r=.16;G.pin=[P,bo];}else{Z.cambia(G,'dito');P.u=.2;P.v=.18;P.r=.26;G.pin=[P];}}})();
  Z.buio(0);await tw(G,{y:0},680,'b');zTonf(.2);
  const s=await zsP({k:'Imprevisto',t:'Una martellata',x:['Un compagno si è gonfiato un dito e ti chiede una mano per montare un mobile.'],b:['Non posso','Ti aiuto']});giri=false;
  if(!s){su=0;Z.cambia(G,'offeso');G.pin=[];await att(650);return zsE(C,'Se lo monta da solo',[zsK(C,'team',-6),['nrg',0]]);}
  await zsVia();Z.cambia(G,'contento');const b={u:.13,v:.15,r:.34,a:0,pu:.27,pv:.55},c2={u:.9,v:.22,r:.34,a:0,pu:.72,pv:.55};G.pin=[P,b,c2];P.u=.13;P.v=.1;P.r=.16;S.passo=t=>{b.a=Math.sin(t*9)*.12;c2.a=-Math.sin(t*9)*.12;P.k=1+.25*bat(t);G.y=Math.abs(Math.sin(t*7))*26*S.sal;};S.sal=1;await att(950);await tw(G,{x:-460},420,'i');
  tw(S.cam0,{x:680,fy:900,vw:560},500);await att(420);for(let i=0;i<4;i++){const p=Z.mP([560,790,640,740][i],[520,430,720,300][i]);Z.scossa(5,.22);zTonf(.42);zNota(1500,700,.05,.16,'square');zVib(25);Z.spargi('stella',5,{x:p[0],y:p[1],v:330,s:26,d:.45,c:['#e0a526','#f7f3e3'],g:100});Z.spargi('tondo',7,{x:p[0],y:p[1],v:130,s:26,d:.7,c:'#efe6cf',g:-30,al:.75,cr:1.3});await att(300);}
  await att(260);S.sal=0;tw(S.cam0,{x:560,fy:1120,vw:900},500);G.x=1460;await tw(G,{x:500},520,'b');S.sal=.5;tw(S,{sal:0},900);
  await zsE(C,'Sta in piedi',[zsK(C,'team',10),zsNrg(C,-15)]);}};
// ---------- il lombrico ----------
const ZLOM=[['lombrico','un lombrico'],['scatola','una scatola'],['lavatrice','una lavatrice'],['cetriolo','un cetriolo'],['piccione','un piccione']];
// dove si attacca la testa su ogni oggetto, e il collo di ogni testa (più quanto è grande)
const ZLOMA={lombrico:[.63,.05],scatola:[.5,.27],lavatrice:[.5,.05],cetriolo:[.5,.04],piccione:[.84,.09]},ZLOMT={testa1:[.72,.9,1],testa2:[.52,.97,1.05],testa3:[.52,.97,1.22],testaf1:[.5,.97,1],testaf2:[.45,.97,1],testaf3:[.5,.97,1],testaf4:[.6,.97,1]};
ZSX.lombrico={I:C=>{const fr=!!C.rel.mo&&!hasGf(C)?'mo':'gf';C.zsG=fr==='mo'?(C.moV||zsGfId(C)):zsGfId(C);return ['b_belvedere'].concat(zsGI(''+C.zsG),ZLOM.map(l=>l[0]));},async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,fr=!!C.rel.mo&&!hasGf(C)?'mo':'gf',id=''+C.zsG,gn=k=>zsGn(id,k),fm=id[0]==='f';S.cam0={x:470,fy:1080,vw:900};Z.fondoI('b_belvedere');
  const G=F(gn('sogna'),{sys:'s',x:-400,h:650,z:5,vivo:1}),te={u:.5,v:.28,r:.5,a:0,pu:.5,pv:.55},B={k:0},O=F('lombrico',{sys:'s',x:705,y:630,h:230,z:7,ay:.5,al:0});G.pin=[te];
  const tn=gn('testa'),ta=ZLOMT[tn],T=zsAppeso(O,tn,{su:.5,sv:0,ax:ta[0],ay:ta[1],h:118*ta[2],z:7.1,al:0,segue:1});
  // la nuvoletta del pensiero
  const nu=F('tondo',{z:6});nu.fa=t=>{if(B.k<.01)return;const c=Z.sP(705,700),k=S.W/1000*B.k,w=Math.sin(t*1.7)*3;for(const [x,y,r] of [[-300,-205,26],[-245,-150,42]]){segno('tondo',c[0]+x*k,c[1]-y*k+w,r*2*k,r*2*k,0,'#f7f3e3',.96);}for(const [x,y,r] of [[0,0,190],[-120,50,120],[115,70,125],[-90,-75,125],[95,-70,130],[0,105,120],[0,-100,125]])segno('tondo',c[0]+x*k,c[1]-y*k+w,r*2*k,r*2*k,0,'#f7f3e3',1);};
  S.passo=t=>{te.a=Math.sin(t*1.1)*.045;const n=O.n;O.a=0;T.a=0;T.oy=0;
    if(n==='lombrico'){O.pin=[{u:.5,v:.75,r:.7,a:Math.sin(t*4)*.16,pu:.5,pv:.45},{u:.3,v:.92,r:.5,dx:Math.sin(t*5)*.07},{u:.63,v:.1,r:.4,a:-Math.sin(t*4)*.14,pu:.6,pv:.35}];T.a=-Math.sin(t*4)*.12;}
    else if(n==='scatola'){const q=Math.max(0,Math.sin(t*3.4));O.pin=[{u:.15,v:.2,r:.3,a:-q*.12,pu:.2,pv:.35},{u:.85,v:.2,r:.3,a:q*.12,pu:.8,pv:.35}];T.oy=q*16-6;T.a=Math.sin(t*3.4)*.06;}
    else if(n==='lavatrice'){O.pin=[{u:.5,v:.6,r:.9,dx:Math.sin(t*47)*.008}];O.a=Math.sin(t*39)*.014;T.a=Math.sin(t*47)*.05;T.oy=Math.sin(t*43)*2;}
    else if(n==='cetriolo'){O.pin=[];O.a=Math.sin(t*2.6)*.14;T.a=O.a;}
    else{const q=Math.max(0,Math.sin(t*5));O.pin=[{u:.1,v:.65,r:.35,a:Math.sin(t*7)*.08,pu:.4,pv:.6}];T.a=q*.3;T.oy=-q*4;}};
  const chi=async i=>{Z.cambia(G,gn('chiede'));const d=ZSDITO[id];G.pin=d?[te,{u:d[0],v:d[1],r:.24,k:1.07}]:[te];const nm=ZLOM[i][0],im=S.I[nm],a=ZLOMA[nm];O.n=nm;O.im=im;O.asp=im.width/im.height;O.pin=[];O.h=Math.min(225,230/O.asp);T.su=a[0];T.sv=a[1];O.al=0;O.kx=O.ky=.2;O.y=630;zTock(4+i*2,.22);await tw(B,{k:1},420,'b');O.al=1;await tw(O,{kx:1,ky:1},420,'b');};
  Z.buio(0);await tw(G,{x:300},700,'o');await att(350);
  for(let i=0;i<ZLOM.length;i++){chi(i);const s=await zsP({k:fr==='mo'?'Tua moglie':esc(rln(C,'gf')),t:'Mi ameresti…',x:['…anche se fossi '+ZLOM[i][1]+'?'],b:['No','Sì']});
    if(!s){Z.cambia(G,gn('offesa'));G.pin=[te];tw(O,{ky:.05,al:0},380,'i');await tw(B,{k:0},420,'i');Z.scossa(3,.2);await att(250);return zsE(C,'«Ecco, lo sapevo»',[zsK(C,fr,-10)],{x:'Non mi ami.'});}
    const p=pt(O,.5,.2);Z.spargi('cuore',7,{x:p[0],y:p[1],v:190,s:30,d:.9,c:['#d55d38','#e8866a'],g:-160,a:-1.57,da:1.2,w:2});zTin(i*2,.02);if(i<ZLOM.length-1){Z.cambia(G,gn('sogna'));G.pin=[te];tw(O,{al:0,kx:.3,ky:.3},260,'i');tw(B,{k:.0},340,'i');await att(460);}}
  await zsVia();Z.cambia(G,gn('felice'));G.pin=[te];tw(G,{x:500,h:820},650);tw(O,{al:0},200);tw(B,{k:0},300);const c=Z.sP(500,400);for(let i=0;i<3;i++){Z.spargi('cuore',12,{x:c[0],y:c[1],rx:S.W*.4,ry:60,v:120,s:34,d:1.5,c:['#d55d38','#e8866a','#f7f3e3'],g:-170,a:-1.57,da:.8,w:2});await att(320);}
  await zsE(C,'Le basta',[zsK(C,fr,12)]);}};
// ---------- il mister ti vuole arretrato ----------
ZSX.arretrato={I:['b_spogliatoio','indica','urla','bravo','freddo'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z;S.cam0={x:700,fy:1010,vw:800};Z.fondoI('b_spogliatoio');
  const G=F('indica',{sys:'s',x:-520,h:540,z:5,vivo:.8,ax:.2}),br={u:.75,v:.38,r:.42,a:0,pu:.42,pv:.5};G.pin=[br];const io={x:782,y:262},pal=[[705,300],[855,290],[725,400],[840,410],[782,500]];let sc=0;
  // la lavagna: le pedine, la tua che scende e la freccia
  const lav=F('px',{z:1});lav.fa=t=>{const k=S.W/S.cam.vw,m=(x,y,r,c,b)=>{const p=Z.mP(x,y);segno('tondo',p[0]+1.5*k,p[1]+3*k,r*2.1*k,r*2.1*k,0,'#0a2442',.35);segno('tondo',p[0],p[1],r*2*k,r*2*k,0,b,1);segno('tondo',p[0],p[1],r*1.5*k,r*1.5*k,0,c,1);};for(const [x,y] of pal)m(x,y,13,'#efe6cf','#f7f3e3');
    const n=Math.round(sc*9);for(let i=1;i<=n;i++){const p=Z.mP(782,262+i*22);segno('px',p[0],p[1],5*k,12*k,0,'#e0a526',.95);}if(sc>.95){const p=Z.mP(782,474),d=10*k;segno('px',p[0]-d*.8,p[1],5*k,20*k,-.75,'#e0a526',1);segno('px',p[0]+d*.8,p[1],5*k,20*k,.75,'#e0a526',1);}
    const q=1+Math.max(0,Math.sin(t*4))*.12;m(io.x,io.y,19*q,'#d55d38','#f7f3e3');};
  S.passo=t=>{br.a=G.n==='indica'?Math.sin(t*2.6)*.035-.02:0;};
  Z.buio(0);await tw(G,{x:180},680,'o');await att(150);(async()=>{while(S&&!S.fin&&G.n==='indica'){sc=0;io.y=262;await att(700);await Promise.all([tw(io,{y:492},950),(async()=>{for(let i=1;i<=9;i++){sc=i/9;await att(95);}sc=1;})()]);zTock(2,.12);await att(1500);}})();
  const s=await zsP({k:'Il mister',t:'Oggi giochi più arretrato',b:['No, mister','Va bene, mister'],x:[]});
  if(s){Z.cambia(G,'bravo',{ax:.45,x:330,h:620});C.arr=C.year+'.'+C.round+(C.xm?'x':'');const p=pt(G,.3,.5);Z.spargi('stella',6,{x:p[0],y:p[1],v:220,s:22,d:.6,c:'#e0a526',g:0});G.pin=[{u:.3,v:.6,r:.25,k:1.08}];await att(650);return zsE(C,'Bravo',[zsK(C,'boss',8),zsK(C,'team',6)]);}
  await zsVia();Z.cambia(G,'freddo',{ax:.5});G.pin=[];tw(G,{x:500,h:860},520);await att(1100);const r=Math.random(),K=C.zsR!=null?C.zsR:r<.34?0:r<.67?1:2;
  if(K===0){Z.scossa(3,.2);C.outM=C.year+'.'+C.round+(C.xm?'x':'');return zsE(C,'«Allora non giochi»',[zsK(C,'boss',-10),zsK(C,'team',-5)],{k:'Il mister'});}
  if(K===1){Z.cambia(G,'urla',{h:740});const bo={u:.57,v:.43,r:.16,k:1},p1={u:.2,v:.2,r:.28,a:0,pu:.2,pv:.5},p2={u:.87,v:.2,r:.28,a:0,pu:.85,pv:.5};G.pin=[bo,p1,p2];zVib([60,30,60,30,60]);sfx('oh');S.passo=t=>{bo.k=1.04+.12*Math.sin(t*24);p1.a=Math.sin(t*27)*.1;p2.a=-Math.sin(t*25)*.1;const q=S.ur||0;S.sx=Math.sin(t*61)*3*q;S.sy=Math.cos(t*53)*3*q;if(q>.3&&Math.random()<.5){const p=pt(G,.6,.45);Z.spargi('tondo',1,{x:p[0],y:p[1],v:360,s:7,d:.5,c:'#f7f3e3',a:-.2,da:.6});}};S.ur=1;await att(1500);tw(S,{ur:0},700);
    return zsE(C,'Ti insulta, ma giochi',[zsK(C,'boss',-8),zsK(C,'team',-4)],{k:'Il mister'});}
  Z.cambia(G,'bravo',{h:800});G.pin=[{u:.3,v:.6,r:.25,k:1.1}];{const p=pt(G,.3,.5);Z.spargi('stella',9,{x:p[0],y:p[1],v:300,s:28,d:.8,c:'#e0a526',g:0});}zTin(7,.02);await att(800);return zsE(C,'«Bravo, che carattere»',[zsK(C,'boss',10),zsK(C,'team',8)],{k:'Il mister'});}};
// ---------- la figlia del mister ----------
// entra piano, da diva: passo di fianco, testa inclinata, le chiavi di casa che dondolano sul dito, uno sguardo lungo
const ZQDITA={1:[.95,.3],2:[.93,.32],3:[.93,.34],4:[.93,.32],mx:[.93,.3]},ZSVEST={1:'#1f8f8c',2:'#e0a526',3:'#1a3a6b',4:'#d55d38',mx:'#1f8f8c'};
async function zsInvita(v){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt}=Z,n='invita'+v,ft=ZQDITA[v];
  const G=F(n,{sys:"s",x:1480,h:905,z:5,vivo:1.1}),te={u:.5,v:.2,r:.36,a:0,pu:.5,pv:.44},sp={u:.2,v:.62,r:.34,dx:0,dy:0},bi={u:.9,v:.36,r:.24,a:0,pu:.82,pv:.62};G.pin=[te,sp,bi];
  const K=zsAppeso(G,'chiavi',{su:ft[0],sv:ft[1],ax:.39,ay:.1,h:190,a:0}),o={pa:1,dn:.9,ti:0};G.zo=o;const prec=S.passo;
  S.passo=(t,dt)=>{if(prec)prec(t,dt);const w=Math.sin(t*3.1);G.a=w*.022*o.pa;G.y=Math.abs(w)*14*o.pa-34;te.a=-.05*o.ti+Math.sin(t*1.3)*.02;sp.dx=Math.sin(t*1.55)*.012+.012*o.ti;sp.dy=-.01*o.ti;bi.a=Math.sin(t*2.1)*.05;K.a=Math.sin(t*4.4)*.42*o.dn+bi.a;};
  Z.buio(0);await tw(G,{x:520},1500,'o');tw(o,{pa:0},500);tw(o,{dn:.3},1400);
  // lo sguardo lungo, la testa che si inclina, l'occhiolino che brilla
  tw(S.cam0,{vw:S.cam0.vw*.9,fy:S.cam0.fy-40},1500,'o');await tw(o,{ti:1},700);await att(350);{const p=pt(G,.56,.2);Z.spargi('stella',3,{x:p[0],y:p[1],v:70,s:24,d:.7,c:'#f7f3e3',g:0,w:3});zTin&&zTin(9,.04);}o.dn=.75;tw(o,{dn:.3},900);await att(750);return G;}
// il bacio soffiato: un cuore solo, che viene verso di noi
function zsBacio(G){const Z=ZSCN,S=Z.S,p=Z.pt(G,.6,.31);Z.spargi('cuore',1,{x:p[0],y:p[1],v:150,s:20,d:1.5,c:'#d55d38',g:-30,a:-.5,da:.1,w:.8,cr:2.6});}
// il salotto. Non si vede nessuno: volano i vestiti, tremano le coppe del padre
async function zsSala(C,mx,becca){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z;S.L.length=0;S.P.length=0;S.passo=S.sopra=null;S.cam0={x:480,fy:1160,vw:900};const bg=Z.fondoI(mx?'b_salottomx':'b_salotto'),v=mx?'mx':C.fgV,
    Q=mx?{cre:437,cx:[350,500,640],lam:[756,276],sof:552,fin:[50,240,110,630],por:[868,190,120,915,985]}:{cre:469,cx:[372,500,612],lam:[790,336],sof:569,fin:[40,205,125,650],por:[866,206,137,905,965]};
  const not=[.7,.78,1],G=F(mx?'figliamx':'film'+v,{sys:'s',x:300,h:760,z:5,vivo:1}),man={u:.76,v:.42,r:.2,a:0,pu:.85,pv:.66},te={u:.5,v:.2,r:.36,a:0,pu:.5,pv:.44};G.pin=[man,te];let tv=1,col=[.55,.75,1],fr=1;
  // le coppe sul mobile
  const tr={k:0,giu:-1},CP=[0,1,2].map(i=>F('coppa'+(i+1),{x:Q.cx[i],y:Q.cre+2,h:[104,66,96][i],z:1.5,col:not,f:i*2.1}));
  // il televisore illumina la stanza a scatti
  let nx=0,l=.5,lt=.5;const lu=F('px',{z:4});lu.fa=t=>{if(t>nx){nx=t+(.12+Math.random()*.5)/fr;lt=.25+Math.random()*.75;if(Math.random()<.35)col=[[.55,.75,1],[1,.72,.5],[.6,1,.85],[.8,.65,1]][Math.random()*4|0];}l+=(lt-l)*.25;segno('bagliore',S.W*.45,S.base,S.W*2,S.H*.95,0,col,.3*l*tv,true);G.col=[.72+.28*l*tv,.74+.26*l*tv,.84+.16*l*tv].map(q=>q*(.55+.45*tv));};
  const base=t=>{const q=Math.max(0,Math.sin(t*2.2));man.a=-.3*q*q;man.dx=-.05*q*q;const b=Math.pow(Math.max(0,Math.sin(t*6.5)),2);CP.forEach((c,i)=>{if(i===tr.giu)return;c.a=Math.sin(t*41+c.f)*.055*tr.k*(.35+.65*b);c.y=Q.cre+2-Math.abs(Math.sin(t*41+c.f))*3*tr.k*b;});};S.passo=base;
  // un vestito che vola: parte da sotto, fa la sua parabola girando e atterra
  const lancia=(n,o)=>{const s=F(n,{x:o.x0,y:o.y0,h:o.h,z:o.z||2,ax:.5,ay:.5,col:o.col||not}),p={u:0};s.prima=()=>{const u=p.u;s.x=o.x0+(o.x1-o.x0)*u;s.y=o.y0+(o.y1-o.y0)*u-Math.sin(u*Math.PI)*o.alt;s.a=o.a0+(o.a1-o.a0)*u;if(o.onda)s.kx=1+Math.sin(u*18)*.08;};zNota(300,720,.16,.05,'sine');return tw(p,{u:1},o.ms,'l').then(()=>{s.prima=null;s.kx=1.12;s.ky=.86;tw(s,{kx:1,ky:1},420,'b');zTock(3,.14);return s;});};
  const cade=i=>{const c=CP[i];tr.giu=i;c.ax=.85;c.x+=c.h*.25;zTin&&zTin(14,.02);tw(c,{a:1.5},330,'i').then(()=>{zTonf(.3);zNota(1900,900,.12,.12,'triangle');Z.scossa(2,.15);c.a=1.38;tw(c,{a:1.5,x:c.x+16},500,'b');});};
  Z.buio(0,500);await att(1500);tw(te,{a:-.06},500);await att(900);
  // esce di scena; resta il salotto vuoto
  await tw(G,{x:-470},800,'i');tw(S.cam0,{x:545,fy:1010,vw:520},1500);await att(1100);
  await lancia('maglia',{x0:470,y0:1130,x1:645,y1:Q.sof+18,alt:330,a0:-.9,a1:.22,h:150,ms:880,onda:1});tw(tr,{k:.5},900);fr=1.8;await att(420);
  // la scarpa col tacco resta appesa alla lampada e dondola
  const vl=!mx&&v===1; // il vestito verde sul divano verde non si vede: quello va sulla lampada, e la scarpa sul divano
  if(vl)await lancia('scarpa',{x0:560,y0:1130,x1:410,y1:Q.sof-4,alt:300,a0:0,a1:6.6,h:66,ms:820,z:2.2});
  else{const s=await lancia('scarpa',{x0:560,y0:1130,x1:Q.lam[0]+4,y1:Q.lam[1]+26,alt:260,a0:0,a1:7.2,h:66,ms:820,z:2.2}),t0=S.t;s.ax=.12;s.ay=.2;s.x-=18;s.y-=14;s.prima=()=>{const e=S.t-t0;s.a=7.2+Math.sin(e*7)*.5*Math.exp(-e*.8);};}
  if(becca){ // il mister apre la porta a metà di tutto
    await att(500);const por={k:0},[x0,yt0,yt1,yb0,yb1]=Q.por,lp=F('px',{z:1});lp.fa=()=>{if(por.k<.01)return;const X=q=>x0+(1000-x0)*q,k=por.k;Z.quad(S.F.px,[Z.mP(X(0),yt0),Z.mP(X(k),yt0+(yt1-yt0)*k),Z.mP(X(0),yb0),Z.mP(X(k),yb0+(yb1-yb0)*k)],[.97,.8,.45],1);const p=Z.mP(900,560);segno('bagliore',p[0],p[1],S.W*1.7*k,S.W*1.9*k,0,[1,.72,.35],.55*k,true);};
    tw(S.cam0,{x:640,fy:1160,vw:760},350,'o');zTonf(.6);zVib([60,40,90]);sfx('oh');Z.scossa(9,.45);tr.k=0;fr=1;cade(1);await tw(por,{k:1},190,'o');
    // lei sbuca vestita e spettinata
    Z.cambia(G,mx?'chocmx':'choc'+v);G.pin=[];G.x=240;G.y=-900;tw(G,{y:0},300,'b');await att(160);const pp=pt(G,.5,.5);Z.spargi('pop',24,{x:pp[0],y:pp[1],rx:40,v:600,s:22,d:1.5,a:-1.57,da:.9,w:12});
    const Mi=F(mx?'mistermx':'ciabatta',{sys:'s',x:1500,h:860,z:6,fx:mx?1:-1,vivo:.6}),br=mx?{u:.22,v:.15,r:.34,a:0,pu:.2,pv:.45}:{u:.2,v:.12,r:.34,a:0,pu:.2,pv:.45},bo=mx?{u:.47,v:.52,r:.12,k:1}:{u:.57,v:.55,r:.12,k:1};Mi.pin=[br,bo];S.ur=1;S.passo=t=>{base(t);br.a=Math.sin(t*17)*.2*(.3+.7*S.ur);bo.k=1+.16*Math.sin(t*23)*S.ur;const q=S.ur;S.sx=Math.sin(t*61)*2.4*q;S.sy=Math.cos(t*53)*2.4*q;if(q>.4&&Math.random()<.35){const p=pt(Mi,bo.u,bo.v);Z.spargi('tondo',1,{x:p[0],y:p[1],v:330,s:7,d:.5,c:'#f7f3e3',a:mx?-.2:3.3,da:.6});}};
    await tw(Mi,{x:mx?820:730},430,'b');zTonf(.45);await att(1500);tw(S,{ur:.12},900);return G;}
  // va tutto liscio: il vestito, le coppe a ritmo, lo scarpino che ne butta giù una
  await att(450);tw(tr,{k:1},1400);fr=3;{const cv=Z.hex(ZSVEST[v]).map((q,i)=>Math.min(1,q*1.15)*(.5+.5*not[i]));if(vl){const s=await lancia('vestito',{x0:520,y0:1140,x1:Q.lam[0]-6,y1:Q.lam[1]+112,alt:300,a0:1.2,a1:.06,h:200,ms:1050,onda:1,z:2.4,col:cv}),t0=S.t;s.ay=.06;s.y-=s.h*.44;s.prima=()=>{const e=S.t-t0;s.a=.06+Math.sin(e*5)*.22*Math.exp(-e*.7);};}else await lancia('vestito',{x0:500,y0:1140,x1:420,y1:Q.sof+6,alt:400,a0:.8,a1:-.25,h:215,ms:1050,onda:1,col:cv});}
  await att(900);{const s=await lancia('scarpino',{x0:520,y0:1130,x1:Q.cx[2]-26,y1:Q.cre-52,alt:210,a0:0,a1:-5.4,h:52,ms:640,z:2.3});cade(2);const p={u:0},x0=s.x,y0=s.y;s.prima=()=>{s.x=x0+150*p.u;s.y=y0-Math.sin(p.u*Math.PI)*90+420*p.u*p.u;s.a=-5.4-p.u*6;s.al=p.u>.8?(1-p.u)*5:1;};tw(p,{u:1},700,'l');}
  await att(1300);tw(tr,{k:0},1200);fr=1;
  // la luna, la tenda che si chiude, buio
  const [fx0,fx1,fy0,fy1]=Q.fin,ten={k:0},tf=F('px',{z:3});tf.fa=()=>{if(ten.k<.005)return;const w=(fx1-fx0)*ten.k,N=Math.max(1,Math.ceil(w/26));for(let i=0;i<N;i++){const a=fx0+w*i/N,b=fx0+w*(i+1)/N;Z.quad(S.F.px,[Z.mP(a,fy0),Z.mP(b+.5,fy0),Z.mP(a,fy1),Z.mP(b+.5,fy1)],i%2?[.1,.47,.48]:[.08,.38,.4],1);}};
  tw(S.cam0,{x:(fx0+fx1)/2+60,fy:fy1+110,vw:400},1700);const tick=(async()=>{for(let i=0;i<20;i++){tv=1-i/19*.8;await att(60);}})();await att(1500);await tick;zNota(500,260,.5,.05,'sine');await tw(ten,{k:1},900,'io');
  for(let i=0;i<2;i++){const p=Z.mP((fx0+fx1)/2,fy0+120);Z.spargi('cuore',2,{x:p[0],y:p[1],rx:30,v:60,s:22,d:1.5,c:['#d55d38','#e8866a'],g:-60,a:-1.57,da:.5,w:1.5});await att(380);}await att(300);return G;}
// ogni volta una figlia diversa: C.fgV dice quale (1-4)
const ZSSALA=['chiavi','maglia','scarpa','scarpino','vestito','coppa1','coppa2','coppa3'];
ZSX.film={I:C=>{C.fgV=((C.fgN=(C.fgN||0)+1)-1)%4+1;return ['b_campo','invita'+C.fgV,'b_salotto','film'+C.fgV,'choc'+C.fgV,'ciabatta'].concat(ZSSALA);},async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z;S.cam0={x:500,fy:1170,vw:880};Z.fondoI('b_campo');
  const G=await zsInvita(C.fgV);
  const s=await zsP({k:'La figlia del mister',t:'Un film da me?',x:['Stasera. I suoi non ci sono.'],b:['Meglio di no','Ci vengo']});C.filmW=C.week;
  if(!s){await zsVia();G.zo.ti=0;await att(250);G.zo.pa=.7;await tw(G,{x:-480},1100,'i');return zsE(C,'I compagni ti sfottono',[zsK(C,'team',-10)]);}
  await zsVia();zsBacio(G);G.zo.dn=1;tw(G.zo,{dn:.3},900);await att(950);G.zo.pa=.8;await tw(G,{x:1500},900,'i');await Z.buio(1,350);const be=C.zsR!=null?!!C.zsR:Math.random()<.45;await zsSala(C,0,be);if(Math.random()<(C.zsI!=null?C.zsI:.4)){C.inc=C.week+12;C.incV=C.fgV;}
  if(!be){await Z.buio(1,600);const u=[['power',10],['pace',5],['tech',5]];for(const [k,d] of u)C.sk[k]=Math.min(100,(C.sk[k]||0)+d);return zsE(C,'Bel film',[],{x:'Ti senti fortissimo: '+u.map(([k,d])=>CAR_SK.find(q=>q[0]===k)[1].toLowerCase()+' +'+d).join(', ')+'.'});}
  const d=30+(Math.random()*11|0);return zsE(C,'Il mister era a casa',[zsK(C,'boss',-d),zsK(C,'team',d)]);}};
// ---------- è incinta ----------
ZSX.incinta={I:C=>['b_campo','incinta'+(C.incV||1),'valigia'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z;S.cam0={x:500,fy:1170,vw:880};Z.fondoI('b_campo');C.inc=0;
  const G=F('incinta'+(C.incV||1),{sys:'s',x:1450,h:900,z:5,vivo:1}),fo={u:.82,v:.38,r:.24,a:0,pu:.85,pv:.62},pa={u:.62,v:.85,r:.28,k:1};G.pin=[fo,pa];const al=F('bagliore',{z:4.8});al.fa=t=>{const p=pt(G,.82,.38),k=S.W*(.5+.05*Math.sin(t*3));segno('bagliore',p[0],p[1],k,k,0,'#f7f3e3',.45);};
  S.passo=t=>{fo.a=Math.sin(t*2)*.06;pa.k=1+.035*Math.max(0,Math.sin(t*2.4));};Z.buio(0);await tw(G,{x:480},900,'o');await att(250);zTock(7,.16);
  const s=await zsP({k:'Tre mesi dopo',t:'È incinta',x:['La figlia del mister aspetta un bambino. Il padre sei tu.'],b:['Vai in Messico','Rimani']});
  if(s){await zsVia();const c=pt(G,.5,.3);for(let i=0;i<3;i++){Z.spargi('cuore',11,{x:c[0],y:c[1],rx:S.W*.35,ry:80,v:120,s:32,d:1.5,c:['#d55d38','#e8866a','#f7f3e3'],g:-170,a:-1.57,da:.8,w:2});await att(280);}C.gfn='fm';C.rel.gf=Math.max(60,C.rel.gf||0);C.gfw0=C.week;return zsE(C,'Rimani con lei',[zsK(C,'boss',20),zsK(C,'team',10),zsK(C,'fans',10)],{x:'Adesso è la tua fidanzata.'});}
  await zsVia();await tw(G,{x:-520},700,'i');const V=F('valigia',{sys:'s',x:500,y:1500,h:400,z:6,vivo:0}),cop={u:.5,v:.15,r:.75,dy:0};V.pin=[cop];await tw(V,{y:120},480,'i');zTonf(.5);Z.scossa(5,.25);tw(V,{ky:.8,kx:1.12},90,'o').then(()=>tw(V,{ky:1,kx:1},380,'b'));await att(420);for(let i=0;i<2;i++){await tw(cop,{dy:.09},130,'i');zTonf(.3);zVib(20);await tw(cop,{dy:0},170,'o');}await att(120);await tw(V,{x:-420},420,'i');await Z.buio(1,260);C.zsMx=1;}};
// ---------- il volo ----------
async function zsVolo(ritorno){const Z=ZSCN;await Z.apri(['aereo','#t_voloit','#t_volomx']);const S=Z.S;if(!S)return;const {figura:F,tw,att,segno}=Z;S.cam0={x:500,fy:1250,vw:1000};S.nero=1;const q={v:ritorno?1:0};
  const cl=(a,b,u)=>a+(b-a)*u,Cz=Z.hex('#8fcbec'),Cm=Z.hex('#6db9ee');const cielo=F('px',{z:0});cielo.fa=()=>{const u=q.v,N=10;for(let i=0;i<N;i++){const y=S.H*i/N,k=i/N*.75;segno('px',S.W/2,y+S.H/N/2,S.W*1.02,S.H/N+1.5,0,[0,1,2].map(j=>cl(cl(Cz[j],Cm[j],u),[1,.95,.85][j],k)),1);}};
  const W=S.W,H=S.H;
  const mare=F('px',{z:1});mare.fa=t=>{segno('px',W/2,H*.9,W*1.02,H*.24,0,'#3f93b8',1);segno('px',W/2,H*.79,W*1.02,H*.012,0,'#a9dbe6',.9);for(let i=0;i<26;i++){const y=H*(.81+.19*((i*37%100)/100)),x=((i*.173+q.v*2.6*(.6+(i%5)*.2)+t*.01)%1.2)*W;segno('px',x-W*.1,y,W*(.05+.05*(i%3)),H*.0035,0,'#bfe6ee',.55);}};
  const isola=(n,x,g)=>{const im=S.I[n],w=2.6*W,h=w*im.height/im.width,f=F(n,{z:2.5});f.fa=()=>{const X=x()*W,y=H*.8-h*g;if(X>W+w/2||X<-w/2)return;Z.quad(im,[[X-w/2,y],[X+w/2,y],[X-w/2,y+h],[X+w/2,y+h]],[1,1,1],1);};};
  isola('#t_voloit',()=>.5+q.v*4.2,.5069);isola('#t_volomx',()=>.5-(1-q.v)*4.2,.5790);
  const nub=[[.2,.16,.3,.7],[.75,.3,.42,1.1],[.4,.44,.26,1.6],[1.1,.1,.36,.9],[.95,.55,.5,2.2]];for(const [x,y,w,v] of nub){const f=F('nube',{z:v>1.500?7:4});f.fa=t=>{const X=((x+q.v*v*4.5+t*.02*v)%2.1)-.4;segno('nube',X*W,y*H,w*W,w*W*.9,0,null,v>1.500?.92:.8);};}
  const A=F('aereo',{sys:'s',x:ritorno?-300:1300,y:1250,h:150,z:5,fx:ritorno?-1:1});S.passo=t=>{A.y=S.ay+Math.sin(t*1.7)*18;A.a=(ritorno?-1:1)*(S.aa+Math.sin(t*1.1)*.03);if(Math.random()<.5){const p=Z.pt(A,.98,.5);Z.spargi('tondo',1,{x:p[0],y:p[1],v:20,s:20,d:.8,c:'#ffffff',g:0,al:.55,cr:1.2});}};S.ay=1150;S.aa=.05;
  const rom=setInterval(()=>{if(Z.S===S)zNota(92,88,.42,.05,'sawtooth');else clearInterval(rom);},380);Z.buio(0,400);await tw(A,{x:500},900,'o');tw(S,{aa:0},900);await tw(q,{v:ritorno?0:1},ritorno?3300:4600);tw(S,{ay:ritorno?900:820,aa:-.09},900);await tw(A,{x:ritorno?1300:-350},1000,'i');clearInterval(rom);}
// la gente a bordo campo si muove, i festoni ondeggiano, il banchetto fuma
function zMxPosto(S){const Z=ZSCN;S.cam0={x:500,fy:1130,vw:880};const b=Z.fondoI('b_messico');b.fa=null;Object.assign(b,{ax:.5,ay:1,x:500,y:1250,h:1250});const P=[];for(let i=0;i<9;i++)P.push({u:.035+i*.088,v:.635,r:.06,dy:0,f:i*1.7});const fe=[{u:.14,v:.37,r:.16,dy:0,a:0},{u:.38,v:.37,r:.16,dy:0,a:0},{u:.62,v:.37,r:.16,dy:0,a:0},{u:.86,v:.37,r:.16,dy:0,a:0}];b.pin=P.concat(fe);let k=0;S.passo=(t,dt)=>{for(const p of P)p.dy=-Math.max(0,Math.sin(t*4+p.f))*.006;fe.forEach((p,i)=>{p.dy=Math.sin(t*1.7+i*1.3)*.004;p.a=Math.sin(t*1.3+i)*.012;});k+=dt;if(k>.16){k=0;const z=Z.mP(890,700);Z.spargi('tondo',1,{x:z[0],y:z[1],v:20,s:10,d:1.6,c:'#f7f3e3',g:-30,a:-1.4,da:.3,al:.55,cr:2.2});}};}
ZSX.mxfilm={I:['b_salottomx','invitamx','figliamx','chocmx','mistermx','b_messico'].concat(ZSSALA),async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att}=Z;zMxPosto(S);const G=await zsInvita('mx');C.mx.v=1;
  await zsP({k:'La hija del míster',t:'¿Una película en mi casa?',x:['Esta noche. Sus papás no están.'],b:['Voy']});await zsVia();zsBacio(G);await att(950);G.zo.pa=.8;await tw(G,{x:1500},900,'i');await Z.buio(1,350);await zsSala(C,1,true);
  const s=await zsP({k:'El míster',t:'Otra vez',x:['Te cachó. ¿Qué haces?'],b:['Regreso a Italia','Me quedo']});
  if(s)return zsE(C,'Te quedas',[zsK(C,'boss',-Math.min(22,Math.max(0,Math.round(C.rel.boss)-28)))]);
  await zsVia();await Z.buio(1,300);C.mxR=1;}};
// ---------- la proposta ----------
const ZSLAMP=[[200,175],[360,162],[495,131],[645,137],[780,119],[910,81]];
function zsTratt(Z,S){const ta=Z.figura('#tavolo',{z:3});ta.fa=()=>{const a=Z.mP(0,0),b=Z.mP(1000,1250);Z.quad(ta.im,[a,[b[0],a[1]],[a[0],b[1]],b],[1,1,1],1);};const o={fe:1};
  // la candela trema, le lampadine respirano
  const lu=Z.figura('bagliore',{z:1});lu.fa=()=>{const p=Z.mP(500,610),k=S.W/S.cam.vw;Z.segno('bagliore',p[0],p[1],900*k,820*k,0,'#3f8fa6',.95,true);};const fi=Z.figura('bagliore',{z:4});fi.fa=t=>{const p=Z.mP(500,722),k=S.W/S.cam.vw,f=.8+.12*Math.sin(t*11)+.08*Math.sin(t*23);Z.segno('bagliore',p[0],p[1],380*k*f,380*k*f,0,'#e0a526',.42,true);for(const [x,y] of ZSLAMP){const q=Z.mP(x,y),g=(.75+.25*Math.sin(t*2.3+x))*o.fe;Z.segno('bagliore',q[0],q[1],140*k*g,140*k*g,0,'#f2cf7a',.5,true);}};return o;}
ZSX.proposta={I:C=>{C.zsG=zsGfId(C);return ['b_trattoria','anello','#tavolo'].concat(zsGI(C.zsG));},async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,id=''+C.zsG,gn=k=>zsGn(id,k);S.cam0={x:500,fy:1160,vw:860};S.hmin=720;Z.fondoI('b_trattoria');C.prW=C.week;
  const G=F(gn('sogna'),{x:500,y:922,h:445,z:2,vivo:1,al:1,col:[1,.93,.84]}),te={u:.5,v:.28,r:.5,a:0,pu:.5,pv:.55};G.pin=[te];S.passo=t=>{te.a=Math.sin(t*1.1)*.04;};const L=zsTratt(Z,S);
  Z.buio(0,600);await att(800);const s=await zsP({k:esc(rln(C,'gf')),t:'Che bella serata',x:['«C\'è qualcosa che vuoi chiedermi?»'],b:['Tutto regolare','Vuoi sposarmi?']});
  if(!s){Z.cambia(G,gn('offesa'));await att(650);return zsE(C,'Il dolce lo prende da asporto',[zsK(C,'gf',-25)]);}
  await zsVia();const A=F('anello',{sys:'s',x:500,y:-560,h:460,z:8}),cop={u:.5,v:.2,r:.5,ky:.35,pu:.5,pv:.47};A.pin=[cop];await tw(A,{y:210},560,'b');zTock(9,.2);await att(220);await tw(cop,{ky:1},460,'b');const t0=S.t;S.sopra=t=>{const p=pt(A,.5,.42),k=Math.max(0,Math.sin((t-t0)*2.4))*S.W*.34;segno('stella',p[0],p[1],k,k,(t-t0)*.5,'#ffffff',.95);segno('bagliore',p[0],p[1],k*2,k*2,0,'#f7f3e3',.5);};for(let i=0;i<4;i++)zTin(i*4,.06+i*.08);
  Z.cambia(G,gn('felice'));await att(1700);S.sopra=null;await tw(A,{y:-620},380,'i');S.hmin=640;tw(S.cam0,{x:500,fy:1060,vw:600},1000);tw(G,{h:470},600);L.fe=1.6;for(let i=0;i<5;i++){const c=Z.mP(500,640);Z.spargi(['cuore','cuore','tondo'],10,{x:c[0],y:c[1],rx:S.W*.45,ry:90,v:120,s:28,d:1.700,c:['#d55d38','#e0a526','#f7f3e3'],g:-150,a:-1.57,da:.9,w:2});await att(240);}
  C.rel.mo=70;C.rel.gf=0;C.gfw=C.week+8;C.moW=C.week;C.moV=id;return zsE(C,'Vi sposate',[['mo',70]],{x:'Da oggi è tua moglie: vorrà più tempo.'});}};
// ---------- la moglie ti becca ----------
ZSX.amante={I:C=>{const a=zsGfId(C);let m=''+(C.moV||'');if(!m||m===a)m=a[0]==='f'?'1':''+(+a%3+1);C.zsG=[a,m];return ['b_trattoria','#tavolo'].concat(zsGI(a),zsGI(m));},async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,[ia,im]=C.zsG;S.cam0={x:520,fy:1160,vw:860};Z.fondoI('b_trattoria');
  const G=F(zsGn(ia,'sogna'),{x:500,y:922,h:445,z:2,vivo:1,col:[1,.93,.84]}),te={u:.5,v:.28,r:.5,a:0,pu:.5,pv:.55};G.pin=[te];zsTratt(Z,S);let di=null;S.passo=t=>{te.a=Math.sin(t*1.1)*.04;if(di)di.k=1.05+.07*Math.sin(t*8);};
  Z.buio(0,500);await att(1500);const M=F(zsGn(im,'chiede'),{sys:'s',x:-480,h:860,z:6,vivo:.6}),d=ZSDITO[im];if(d){di={u:d[0],v:d[1],r:.3,k:1};M.pin=[di];}zTonf(.5);await tw(M,{x:330},420,'b');Z.scossa(8,.4);sfx('oh');zVib([50,40,80]);Z.cambia(G,zsGn(ia,'offesa'));const p=pt(G,.5,.3);Z.spargi('stella',9,{x:p[0],y:p[1],v:300,s:24,d:.7,c:['#f7f3e3','#e0a526'],g:0});await att(1300);return zsE(C,'Tua moglie vi ha visti',[zsK(C,'mo',-45),zsK(C,'gf',-40)]);}};
