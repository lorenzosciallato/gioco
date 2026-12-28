// ================= LA FIGLIA DEL MISTER =================
// la maglia che vola è la tua: colori della squadra e numero di adesso, la stessa di quando firmi
function zsMaglia(C){const c=document.createElement('canvas');c.width=440;c.height=440;const g=c.getContext('2d'),K=kitOf(carTeam(C.club),null);zDivisa(g,20,14,400,K);zNumM(g,20,14,400,K,C.nm||10);return c;}
const zsTinta=(im,h)=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);g.globalCompositeOperation='multiply';g.fillStyle=h;g.fillRect(0,0,c.width,c.height);g.globalCompositeOperation='destination-in';g.drawImage(im,0,0);return c;};
// il cuore del bacio cresce fino a riempire tutto, poi si apre e dentro c'è già il posto nuovo
async function zsCuore(x,y,cambio){const Z=ZSCN,S=Z.S,C1=[.835,.365,.22],o={x,y,k:S.W*.03,b:0};S.sopra=()=>{if(!o.b){Z.segno('cuore',o.x,o.y,o.k,o.k,0,C1,1);return;}const r=o.b,k=r*2.6,W=S.W,H=S.H,cx=W/2,cy=H*.46;Z.segno('buco',cx,cy,k,k,0,C1,1);const h=k/2-1;if(h<cx+1){Z.segno('px',(cx-h)/2,H/2,cx-h+2,H*1.1,0,C1,1);Z.segno('px',W-(W-cx-h)/2,H/2,W-cx-h+2,H*1.1,0,C1,1);}if(h<H){Z.segno('px',cx,(cy-h)/2,W*1.1,Math.max(0,cy-h+2),0,C1,1);Z.segno('px',cx,H-(H-cy-h)/2,W*1.1,Math.max(0,H-cy-h+2),0,C1,1);}};
  Z.tw(o,{x:S.W*.5,y:S.H*.5},620,'io');zNota(320,900,.5,.05,'sine');if(S.pan.v)Z.att(230).then(()=>Z.tw(S.pan,{v:0},260,'i'));await Z.tw(o,{k:S.H*4.4},720,'i');cambio();o.b=S.W*.12;await Z.att(30);Z.tw(o,{b:S.H*3.4},780,'i').then(()=>{S.sopra=null;});await Z.att(430);}
async function zsSalotto(C,becca){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,v=C.fgV,r=(a,b)=>a+Math.random()*(b-a);S.L.length=0;S.P.length=0;S.passo=null;S.cam0={x:470,fy:1160,vw:900};S.F.polvere=S.I.polvere;
  const TOP=562,SX=[189,800],MOB=469,vest=Z.hex(ZSVEST[v]),lu={tv:1,l:.6,la:0,c:[1,.74,.38]},bg=Z.fondoI('b_sala'),OG=[],og=(n,o)=>{const s=F(n,o);OG.push(s);return s;};
  // il divano copre quello che gli cade dietro
  const div=F('b_sala',{x:494.5,y:640,h:640-TOP,uv:[SX[0]/1000,TOP/1250,SX[1]/1000,640/1250],z:1.9});div.fa=()=>{const [a,b]=[Z.mP(SX[0],TOP+2),Z.mP(SX[1],640)],s=div;Z.quadUV(s.im,[a,[b[0],a[1]],[a[0],b[1]],b],[SX[0]/1000,(TOP+2)/1250,SX[1]/1000,.512],bg.col);};
  const mob=og('mobile',{x:494.4,y:561.1,h:98.15,z:1.2}),QD=[['quadro1',366.7,235.2,131.5],['quadro2',503.7,221.3,152.8],['quadro3',647.7,266.7,100]].map(([n,x,y,h])=>({s:og(n,{x,y,h,ay:.02,z:1}),a:0,w:0,r:0,x,y})),lam={s:og('lampada',{x:778,y:561.1,h:235.2,ax:.502,z:1.4}),a:0,w:0,x:0},man=F('maniglia',{x:884,y:469,h:27.8,ax:.12,ay:.5,z:1.05});
  const COP=[[372,104,.2,.33],[500,66,.21,.36],[612,96,.25,.3]].map(([x,h,b],i)=>{const s=og('coppa'+(i+1),{x,y:MOB+2,h,z:1.5});return {s,x,b:h*s.asp*b,a:0,w:0,i,corpo:null};}),CORPI=[],TEL=[];
  const tin=(f)=>{zNota(1500+Math.random()*900,900,.07,.05*f,'triangle');};
  const cadi=(c,d)=>{if(c.corpo)return;const s=c.s,W=s.h*s.asp;s.x+=(.5-s.ax)*W*Math.cos(s.a)+(s.h*.5)*Math.sin(s.a);s.y-=s.h*.5*Math.cos(s.a);s.ax=s.ay=.5;c.corpo=zsDuro(s,{rx:W*.42,ry:s.h*.48,vx:d*60,vy:-20,w:d*3.4,e:.3,piani:()=>[[MOB,288,700]],tocco:f=>{zTonf(.25*f);tin(1+f);}});CORPI.push(c.corpo);};
  // terremoto: ogni cosa si muove per conto suo
  const q={k:0};let tp=0;const urtiDiv=(P,a)=>{const x=P[a],y=P[a+1],z=P[a+2];let c=0;if(x>SX[0]&&x<SX[1]&&y>TOP-6&&y<900&&z<9&&z>-52){const dt=y-(TOP-6),df=9-z,db=z+52;if(dt<df&&dt<db){P[a+1]=TOP-6;c=2;}else if(df<db){P[a+2]=9;c=1;}else{P[a+2]=-52;c=1;}}if(P[a+2]>0&&P[a+1]>708&&x>SX[0]&&x<SX[1]){P[a+1]=708;c=1;}if(P[a+2]<-120)P[a+2]=-120;return c;};
  const urtiLam=(P,a)=>{const lx=778+Math.sin(lam.a)*190,y=P[a+1],x=P[a]-lx,z=P[a+2];if(y>326&&y<416){const R=33+(y-330)/82*27,d=Math.sqrt(x*x+z*z);if(d<R){if(y-326<R-d&&y<344){P[a+1]=326;return 2;}const k=R/(d||1);P[a]=lx+x*k;P[a+2]=z*k;return y<350?2:1;}}return urtiDiv(P,a);};
  const nasc=(x,y,z)=>z<-8&&y>TOP-1&&x>SX[0]-8&&x<SX[1]+8,nascL=(x,y,z)=>{if(nasc(x,y,z))return true;const lx=778+Math.sin(lam.a)*190;return z<-4&&y>330&&y<415&&Math.abs(x-lx)<33+(y-330)/82*25;};
  let nx=0,lt=.6,tc=[.55,.75,1];S.passo=(t,dt)=>{const k=q.k,n=()=>Math.random()*2-1;
    if(t>nx){nx=t+r(.1,.5);lt=r(.3,1);if(Math.random()<.35)tc=[[.55,.75,1],[1,.72,.5],[.6,1,.85],[.8,.65,1]][Math.random()*4|0];}lu.l+=(lt-lu.l)*.25;
    const T=lu.tv,A=lu.la;bg.col=[.62+.3*lu.l*T+.62*A*lu.c[0],.66+.3*lu.l*T+.42*A*lu.c[1],.78+.22*lu.l*T+.2*A*lu.c[2]];for(const s of OG)s.col=bg.col;if(A>.02)lam.s.col=[1+.5*A*lu.c[0],.9+.5*A*lu.c[1],.7+.5*A*lu.c[2]];man.col=bg.col;
    if(k>.01){S.sx=(Math.sin(t*83)+Math.sin(t*57+1))*4.2*k*k*S.W/360;S.sy=(Math.sin(t*71+2)+Math.sin(t*97))*3.4*k*k*S.W/360;tp+=dt;if(tp>.05){tp=0;if(Math.random()<k){const p=Z.mP(r(280,850),r(60,90));Z.spargi('tondo',1,{x:p[0],y:p[1],v:30,s:r(3,7),d:1.5,c:['#5b7ea3','#86a3bd','#3f638a'],g:S.H*.5,a:1.57,da:.4,al:.8});}for(const e of TEL)if(Math.random()<.5)e.scuoti(n()*1.1*k,r(0,1.3)*k);}if(Math.random()<k*.3)zVib(12);if(Math.random()<k*.16)zTonf(.12+.25*k);}
    mob.x=494.4+n()*3.2*k;mob.y=561.1-Math.random()*2.6*k;man.a+=((q.man||0)*(1+.15*Math.sin(t*40)*(q.man?1:0))-man.a)*Math.min(1,dt*14);
    for(const e of QD){if(e.corpo)continue;e.w+=(-62*(e.a-e.r)-(1.7+2.6*(1-k))*e.w+n()*125*k)*dt;e.a+=e.w*dt;if(Math.abs(e.a)>.62){e.a=Math.sign(e.a)*.62;e.w*=-.3;}e.r=Math.max(-.34,Math.min(.34,e.r+e.w*dt*.16*k));e.s.a=e.a;e.s.x=e.x+n()*1.6*k;e.s.y=e.y+n()*1.6*k;}
    lam.w+=(-88*lam.a-(1.9+1.4*(1-k))*lam.w+n()*130*k)*dt;lam.a+=lam.w*dt;lam.a=Math.max(-.3,Math.min(.3,lam.a));lam.s.a=lam.a;{const x=Math.sin(lam.a)*225;if(S.ves){if(S.ves.volo)S.ves.volo.b[0]=781+x;else S.ves.segui(x-lam.x);}lam.x=x;}
    for(const c of COP){if(c.corpo)continue;if(k>.05&&Math.random()<dt*22*k)c.w+=n()*2.6*k;if(c.a||c.w){const g=c.a>0?1:c.a<0?-1:Math.sign(c.w);c.w-=g*(15-c.a*g*26)*dt;const a=c.a+c.w*dt;if(a*g<=0){c.a=0;const f=Math.abs(c.w);c.w*=.8;if(f>.25)tin(Math.min(1.4,f*.7));if(f<.22)c.w=0;else c.a=Math.sign(c.w)*1e-4;}else c.a=a;}const g=c.a>=0?1:-1,W=c.s.h*c.s.asp;c.s.ax=.5+g*c.b/W;c.s.x=c.x+g*c.b;c.s.a=c.a;c.s.y=MOB+2-(k>.2?Math.random()*3*k:0);if(Math.abs(c.a)>.56){if(c.i===1&&!q.fine){c.a=g*.5;c.w=-g*.6;}else cadi(c,g);}}
    for(const b of CORPI){if(k>.3&&Math.random()<.2){b.sveglia();b.vy-=70*k;b.w+=n()*1.5*k;}b.vai(dt);}for(const e of TEL){e.col=e===S.ves?bg.col.map(w=>w*1.3):bg.col;e.vai(dt);}};
  const luc=F('px',{z:4});luc.fa=()=>{if(lu.tv>.02)segno('bagliore',S.W*.45,S.base,S.W*2,S.H*.95,0,tc,.32*lu.l*lu.tv,true);if(lu.la>.02){const p=Z.mP(778+Math.sin(lam.a)*190,372),k=S.W/S.cam.vw;segno('bagliore',p[0],p[1],900*k,900*k,0,lu.c,.34*lu.la,true);}};
  // ---------- il film: guarda la tele, poi guarda te
  const PU=ZPU_P[v],G=PU?zpuCrea(PU.d,{sys:'s',x:300,h:760,z:5,vivo:1}):F('film'+v,{sys:'s',x:300,h:760,z:5,vivo:1}),mano=PU?{u:.86,v:.36,r:.21,a:0,pu:.86,pv:.74}:{u:.76,v:.42,r:.2,a:0,pu:.85,pv:.66},te=PU?Object.assign({a:0},PU.td):{u:.5,v:.2,r:.36,a:0,pu:.5,pv:.44},vi=G.vi,cap={u:.2,v:.42,r:.26,dx:0},ms={x:0,v:0};G.pin=PU?[mano,te,cap]:[mano,te];
  if(PU)Object.assign(vi,{os:'D',od:'D',b:'D'});   // guarda il film
  const lg=F('px',{z:4.9});let lt0=0;lg.fa=t=>{const dt=Math.min(.05,t-lt0);lt0=t;if(PU){ms.v+=((te.a-ms.x)*70-ms.v*7)*dt;ms.x+=ms.v*dt;cap.dx=(ms.x-te.a)*.5;}else{const m=Math.max(0,Math.sin(t*3));mano.a=-.3*m*m;}const k=lu.l*lu.tv;G.col=q.fine?[1,.985,.95]:[.62+.36*k+.3*lu.la,.66+.32*k+.2*lu.la,.8+.2*k];};
  return {man,Z,S,G,te,att,tw,pt,lu,q,COP,QD,lam,TEL,CORPI,cadi,vest,F,r,async film(){
      if(!PU){await att(850);Z.cambia(G,'divano'+v);G.pin=[te];zTock(9,.12);tw(te,{a:-.07},300,'o');await att(820);}
      else{// l'intermezzo sul divano, tutto in faccia e nei tempi. Guarda il film e porta un popcorn alla bocca
        tw(mano,{a:-.3},240,'io');await att(260);tw(te,{a:.025},90,'o');await att(110);tw(mano,{a:0},280,'io');tw(te,{a:0},110,'io');await att(130);tw(te,{a:.02},90,'o');await att(110);tw(te,{a:0},120,'io');await att(190);
        // si ferma. Prima gli occhi scivolano su di te, poi la testa, poi il mezzo sorriso
        vi.os=vi.od='A';await att(170);zTock(9,.12);tw(te,{a:-.075},380,'o');await att(150);vi.b='A';await att(260);
        // sguardo socchiuso, un attimo di silenzio
        vi.os=vi.od='B';await att(560);
        // la risatina: testa un po' indietro, le spalle che sussultano tre volte
        Object.assign(vi,{os:'E',od:'E',b:'E'});tw(te,{a:-.02},150,'o');zNota(820,1040,.07,.03,'sine');for(let i=0;i<3;i++){tw(G,{ky:1.02-.004*i,kx:.992},75,'o');await att(80);if(i)zNota(760+i*90,980+i*90,.06,.025,'sine');tw(G,{ky:1,kx:1},95,'io');await att(100);}
        Object.assign(vi,{os:'B',od:'B',b:'A'});tw(te,{a:-.085},300,'io');await att(330);
        // l'occhiolino lento
        tw(te,{a:-.11},200,'o');await att(110);vi.os='C';vi.od='A';zTin&&zTin(9,.03);await att(450);vi.os='A';tw(te,{a:-.08},260,'io');await att(240);}
      // telecomando: la tele si spegne, resta la lampada
      zTock(12,.25);tw(lu,{tv:0},140);tw(lu,{la:1},260);await att(260);if(PU)Object.assign(vi,{os:'E',od:'E',b:'E'});tw(G,{y:-40,ky:.93,kx:1.05},130,'o');await att(130);const p=pt(G,.5,.55);Z.spargi('pop',42,{x:p[0],y:p[1],rx:50,ry:20,v:820,s:20,d:1.5,a:-1.57,da:.8,w:13});zNota(260,760,.18,.08,'sine');zVib(25);S.hmin=1000;tw(S.cam0,{x:becca?578:Math.min(578,856-Math.max(560,1000*S.W/S.H)/2),fy:1165,vw:560},760,'io');await tw(G,{y:-1500,x:430,a:.35,kx:.9,ky:1.15},330,'i');G.al=0;lg.al=0;},
    async vestiti(){// la maglia: pesa, sale, si apre e resta a cavallo dello schienale
      const mg=zsStoffa(zsMaglia(C),{h:198,posa:.1,apri:.2,z:2.2,aria:.9,gira:3,urti:urtiDiv,nascosto:nasc,rig:.05,presa:0,bordo:TOP-6,zb:11});TEL.push(mg);zNota(240,620,.16,.07,'sine');tw(q,{k:.16},900);mg.lancia([400,1190,260],[580,622,13],180,.62,-.7).then(()=>{zTock(3,.2);q.k=Math.max(q.k,.2);});await att(430);
      // lo scarpino: parte teso, prende la coppa e la butta giù
      {const s=F('scarpino',{x:560,y:1230,h:54,ax:.5,ay:.5,z:2.6});OG.push(s);const T=.46,c=COP[2],b=zsDuro(s,{rx:40,ry:22,vx:(596-560)/T,vy:(425-1230-1500*T*T)/T,w:-15,piani:()=>b.dopo?[[MOB,288,700]]:[],tocco:f=>zTonf(.35*f)});CORPI.push(b);zNota(300,900,.12,.06,'sine');att(T*1000).then(()=>{b.dopo=1;s.z=1.6;b.vx=-190;b.vy=-330;b.w=9;c.w=4.6;c.a=.05;zTonf(.5);tin(2);zVib(30);const p=Z.mP(612,430);Z.spargi('stella',4,{x:p[0],y:p[1],v:170,s:18,d:.4,c:'#e0a526',g:0});});}
      await att(330);
      // la scarpa col tacco: sbatte sul paralume, la lampada dondola, lei ricade sul divano
      {const s=F('scarpa',{x:610,y:1230,h:66,ax:.5,ay:.5,z:2.7});OG.push(s);const T=.48,b=zsDuro(s,{rx:30,ry:30,vx:(730-610)/T,vy:(372-1230-1500*T*T)/T,w:13,e:.42,piani:()=>!b.dopo?[]:s.y<TOP+4&&!b.giu?[[TOP,SX[0],SX[1]]]:[[706,SX[0],SX[1]]],tocco:(f,x,y)=>{if(y<TOP+9){b.giu=1;b.vx-=60;}zTonf(.3*f);zTock(5,.12);}});CORPI.push(b);zNota(340,1000,.12,.05,'sine');att(T*1000).then(()=>{b.dopo=1;b.vx=-250;b.vy=-140;b.w=-7;lam.w+=4.4;zTock(4,.3);zTonf(.3);});}
      tw(q,{k:.42},1300);await att(420);
      // il vestito: leggero, plana, si gonfia e scende sulla lampada, che prende il suo colore
      const ve=zsStoffa(zsTinta(S.I.vestito,v===3?'#3f74c9':ZSVEST[v]),{h:270,posa:-.05,apri:.02,z:2.4,aria:4.2,g:1500,gira:-2,urti:urtiLam,nascosto:nascL,rig:.02,presa:0,bordo:327,zb:30});TEL.push(ve);zNota(200,520,.4,.05,'sine');S.ves=ve;await ve.lancia([500,1230,240],[781,420,46],250,1.02,.7);zTock(2,.16);lam.w+=1.3;tw(lu,{la:.8},500);tw(lu.c,{0:.55+.45*vest[0],1:.2+.62*vest[1],2:.12+.6*vest[2]},700);},
    async terremoto(){await tw(q,{k:1},1500,'i');cade2();await att(1150);},
    ferma(ms){return tw(q,{k:0},ms||160,'o');},
    // il silenzio, e l'ultima coppa che ci pensa un po' e poi va giù
    async ultima(){q.fine=1;const c=COP[1];if(!c.corpo){c.w=1.9;c.a=.02;await att(950);if(!c.corpo){c.w=3.9;c.a=Math.max(c.a,.12);}await att(620);if(!c.corpo)cadi(c,1);await att(300);}else await att(700);}};
  function cade2(){const e=QD[1];if(e.corpo)return;const s=e.s,h=s.h;s.x+=Math.sin(-s.a)*h*.48;s.y+=h*.48;s.ax=s.ay=.5;s.z=1.45;e.corpo=zsDuro(s,{rx:h*s.asp*.5,ry:h*.5,w:.5,vy:20,e:.22,piani:()=>[[MOB,288,700]],tocco:f=>{zTonf(.5*f);zNota(2100,600,.09,.08,'triangle');}});CORPI.push(e.corpo);zTock(7,.2);}}
// la ragazza "a pupazzo" (ZPU_P): un corpo solo col viso disegnato in più espressioni (ZPU_E), il braccio con le chiavi che ruota sul gomito.
// Il bacio e il soffio sono due disegni interi messi esattamente sopra lo stesso busto: si passa dall'uno all'altro dentro un gesto, con anticipo e assestamento
ZSX.film={I:C=>{C.fgV=((C.fgN=(C.fgN||0)+1)-1)%4+1;const v=C.fgV,P=ZPU_P[v];return ['b_campo','b_sala'].concat(P?[P.c,P.bk.n,P.ab.n,P.as.n,P.nu,P.v,P.d,P.l,ZPU_E[P.c].atl,ZPU_E[P.v].atl,ZPU_E[P.d].atl]:['invita'+v,'guarda'+v,'bacio'+v,'soffio'+v,'volta'+v,'divano'+v,'film'+v,'lenz'+v],['ciabatta','chiavi','scarpa','scarpino','vestito','coppa1','coppa2','coppa3','quadro1','quadro2','quadro3','lampada','maniglia','mobile','polvere']);},async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,v=C.fgV,P=ZPU_P[v];S.cam0={x:500,fy:1150,vw:820};S.fuoco=.25;Z.fondoI('b_campo');
  if(!P)return zsFilmVecchio(C);
  // è già lì che ti guarda con gli occhi socchiusi, le chiavi infilate nel dito: respira, la testa inclinata, i capelli seguono in ritardo
  const G=zpuCrea(P.c,{sys:'s',x:462,y:-34,h:905,z:5,vivo:1.2}),vi=G.vi,te=Object.assign({a:0},P.te),ca={u:.2,v:.4,r:.26,dx:0,a:0,pu:.3,pv:.2},cd={u:.78,v:.42,r:.2,dx:0};G.pin=[te,ca,cd];Object.assign(vi,{os:'B',od:'B',b:'B'});
  const A=zpuPezzo(G,P.bk,P.gom[0],P.gom[1]),K=zsAppeso(A,'chiavi',{su:P.bk.dito[0],sv:P.bk.dito[1],ax:.41,ay:.27,h:150,a:.4}),ex={te:0,br:0,k:1},mo={x:0,v:0,kx:0,kv:0};{const kp=K.prima;K.prima=()=>{A.prima&&A.prima();kp();};}let vivo=1,tp=0;const su=()=>vivo&&Z.S===S&&!S.fin;
  S.passo=(t,dt)=>{const a=(Math.sin(t*1.25)*.035-.05)*ex.k+ex.te;te.a=a;
    // i capelli e le chiavi sono molle: partono dopo e si assestano dopo
    mo.v+=((a-mo.x)*70-mo.v*7)*dt;mo.x+=mo.v*dt;ca.dx=(mo.x-a)*.5-Math.sin(t*1.25-.5)*.008;cd.dx=(mo.x-a)*.35;
    A.r=Math.sin(t*2.1)*.03*ex.k+ex.br;if(K.prima){const b=.42+A.r*.6;mo.kv+=((b-mo.kx)*46-mo.kv*2.4)*dt+(A.r-tp)*-9;mo.kx+=mo.kv*dt;K.a=mo.kx+Math.sin(t*3.9)*.06*ex.k;tp=A.r;}};mo.kx=.42;
  const batti=()=>G.fila([[110,{os:'C',od:'C'}],[0,{os:'B',od:'B'}]]);
  // uno sguardo aperto per un attimo (le interessi), poi di nuovo socchiuso
  const apre=()=>G.fila([[340,{os:'A',od:'A',b:'A'}],[0,{os:'B',od:'B',b:'B'}]]);
  // l'occhiolino lento e sicuro: la testa si inclina un filo prima, l'occhio vicino si chiude, tiene, riapre
  const occhiolino=async()=>{tw(ex,{te:-.04},200,'o');await att(120);if(!su())return;if(!await G.fila([[470,{os:'C',od:'B',b:'A'}],[0,{os:'B',b:'B'}]]))return;zTin&&zTin(9,.03);tw(ex,{te:0},360,'io');await att(360);};
  (async()=>{await att(1000);while(su()){await occhiolino();if(!su())break;await att(1500);if(!su())break;await batti();await att(1300);if(!su())break;await apre();await att(1200);if(!su())break;await batti();await att(900);}})();
  const s=await zsP({k:'La figlia del mister',t:'Un film da me?',x:['Stasera. I suoi non ci sono.'],b:['Meglio di no','Certo']});C.filmW=C.week;vivo=0;S.fuoco=0;
  if(!s){// ci resta male (occhi aperti un attimo, poi socchiusi), abbassa il braccio. Anticipo, giro stretto su se stessa, ed è di spalle che ti guarda da sopra la spalla
    zsTesto(140);
    G.fila([[260,{os:'A',od:'A',b:'A'}],[0,{os:'B',od:'B',b:'A'}]]);tw(ex,{k:0,te:.03,br:.12},260,'io');zTock(6,.1);await att(400);
    tw(ex,{te:-.09},150,'o');tw(G,{kx:1.04,a:-.03},150,'o');tw(ex,{br:.5},260,'i');await att(150);tw(ex,{te:.16},130,'i');tw(ca,{dx:-.07},130,'i');await tw(G,{kx:.86,a:.035,x:G.x+14},120,'i');A.vis=0;K.al=0;K.prima=null;G.metti(P.nu);Object.assign(te,P.tv);const cv={u:.2,v:.45,r:.3,dx:.09};G.pin=[te,cv];G.fila([[0,{os:'A',od:'A',b:'A'}]]);
    S.passo=(t,dt)=>{const a=ex.te;te.a=a;G.y=-34-Math.abs(Math.sin((t-ex.t0)*7.5))*13*ex.br;cv.dx=ex.cv+Math.sin((t-ex.t0)*7.5)*.012*ex.br;};ex.te=-.1;ex.br=0;ex.cv=.15;ex.t0=S.t;
    // ti volta proprio le spalle e i capelli frustano; un attimo, poi gira la testa e ti guarda
    tw(G,{kx:1.02,a:-.012},260,'b');tw(ex,{te:.03},300,'b');tw(ex,{cv:-.05},300,'io');await att(330);tw(ex,{te:-.13},110,'i');tw(ex,{cv:.05},130,'i');await att(110);G.metti(P.v);ex.te=.13;zTock(5,.06);
    tw(G,{kx:1,a:0},300,'b');tw(ex,{te:-.03},380,'b');tw(ex,{cv:0},520,'b');await att(330);
    // lo dice lei, da sopra la spalla: un filo offesa ma maliziosa. Le labbra si muovono mentre la frase compare; la riga dei compagni arriva quando è uscita
    const fz=zsE(C,'Me lo guardo da sola',[zsK(C,'team',-20)],{x:'I compagni non ci credono',dopo:2500});G.fila([[110,{b:'0'}],[100,{b:'A'}],[110,{b:'0'}],[90,{b:'A'}],[120,{b:'0'}],[100,{b:'A'}],[110,{b:'0'}],[0,{b:'A'}]]);await att(1150);
    // l'occhiolino da sopra la spalla, e via ondeggiando
    G.fila([[420,{os:'C'}],[0,{os:'A'}]]);zTin&&zTin(9,.03);await att(320);ex.t0=S.t;tw(ex,{br:1},260,'io');tw(G,{x:1500,a:.04},950,'i');await att(950);return fz;}
  // ---------- Certo: gli occhi si aprono un attimo, poi ti lancia le chiavi (braccio indietro, scatto, le chiavi partono ad arco verso di te)
  zsTesto(140);G.fila([[420,{os:'A',od:'A',b:'A'}],[0,{os:'B',od:'B',b:'A'}]]);tw(ex,{k:0,te:-.02},220,'o');await att(160);
  // un colpetto di polso e le chiavi fanno un giro attorno al dito; restano appese alla mano per tutto il gesto, dondolando
  zNota(700,1300,.3,.04,'sine');await tw(ex,{br:.1},150,'o');mo.kv-=15;zTin&&zTin(9,.025);await tw(ex,{br:-.02},260,'io');
  // il corpo resta sempre lo stesso: si muove l'avambraccio, che gira sul gomito. Quando cambia la mano il braccio è già in corsa, alla stessa inclinazione
  const mano=(B,r)=>{A.metti(B);K.z=A.z-.01;K.su=B.dito[0];K.sv=B.dito[1];ex.br=r;tp=r;};
  // il bacio: abbassa le palpebre, la mano sale alle labbra
  G.fila([[90,{os:'B',od:'B',b:'B'}],[0,{os:'C',od:'C',b:'C'}]]);tw(ex,{te:.055},330,'io');await tw(ex,{br:-.33},150,'i');mano(P.ab,.075);await tw(ex,{br:P.ab.r},240,'b');await att(170);
  // "mwah": un piccolo tocco
  zNota(900,500,.3,.04,'sine');tw(G,{ky:.99,kx:1.006},100,'o').then(()=>tw(G,{ky:1,kx:1},240,'b'));await tw(ex,{br:P.ab.r-.02},100,'o');await att(150);
  // la mano si stacca dalle labbra, il palmo si apre e scende sotto il mento; gli occhi si riaprono socchiusi
  G.fila([[120,{os:'C',od:'C',b:'C'}],[0,{os:'B',od:'B',b:'C'}]]);await tw(ex,{br:P.ab.r+.12},120,'i');mano(P.as,-.2);tw(ex,{te:.03},420,'io');await tw(ex,{br:.02},330,'b');await att(60);
  // stringe le labbra e soffia: il busto spinge avanti un filo, e un cuoricino nasce sul palmo prima di crescere
  tw(G,{ky:1.012,kx:.994},120,'o').then(()=>tw(G,{ky:1,kx:1},260,'io'));
  {const p=pt(A,P.as.palmo[0],P.as.palmo[1]),o={k:0,y:0};S.sopra=()=>Z.segno('cuore',p[0],p[1]-S.W*.02-o.y,o.k,o.k,0,[.835,.365,.22],1);zNota(700,1000,.12,.03,'sine');tw(o,{y:S.W*.012},260,'o');await tw(o,{k:S.W*.03},260,'b');}
  const b=pt(A,P.as.palmo[0],P.as.palmo[1]),be=C.zsR!=null?!!C.zsR:Math.random()<.45;let X=null;await zsCuore(b[0],b[1]-S.W*.032,()=>{X=null;S.pan.v=0;zsSalotto(C,be).then(x=>{X=x;});});while(!X)await att(16);
  return zsFilmDopo(C,X,be);}};
async function zsFilmVecchio(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,v=C.fgV;
  // è già lì che ti guarda: respira, inclina la testa, ogni tanto l'occhiolino
  const G=F('guarda'+v,{sys:'s',x:490,y:-34,h:905,z:5,vivo:1.2}),te={u:.5,v:.2,r:.36,a:0,pu:.5,pv:.44},fi={u:.35,v:.62,r:.36,dx:0},ca={u:.18,v:.3,r:.24,dx:0},br={u:.9,v:.36,r:.24,a:0,pu:.82,pv:.62};G.pin=[te,fi,ca,br];const ft=ZQDITA[v],K=zsAppeso(G,'chiavi',{su:ft[0],sv:ft[1],ax:.39,ay:.1,h:190,a:0});let oc=1.5,di=1;
  S.passo=t=>{te.a=Math.sin(t*1.25)*.05-.02;fi.dx=Math.sin(t*1.7)*.018;ca.dx=-Math.sin(t*1.25-.5)*.02;br.a=Math.sin(t*2.1)*.05;K.a=Math.sin(t*4.4)*.4+br.a;if(di&&t>oc){const chi=t<oc+.34;const n=(chi?'invita':'guarda')+v;if(G.n!==n){G.n=n;G.im=S.I[n];G.asp=G.im.width/G.im.height;if(chi){const p=pt(G,.56,.2);Z.spargi('stella',3,{x:p[0],y:p[1],v:80,s:22,d:.6,c:'#f7f3e3',g:0,w:3});zTin&&zTin(9,.03);}else oc=t+2.6;}}};
  const s=await zsP({k:'La figlia del mister',t:'Un film da me?',x:['Stasera. I suoi non ci sono.'],b:['Meglio di no','Certo']});C.filmW=C.week;di=0;K.al=0;const posa=(n,p)=>{Z.cambia(G,n+v);G.pin=p||[te];};
  if(!s){S.fuoco=0;posa('volta');G.ky=.96;const f=zsE(C,'Me lo guardo da sola',[zsK(C,'team',-20)],{x:'I compagni non ci credono',dopo:900});await att(420);await tw(G,{x:1500,a:.05},760,'i');return f;}
  // il bacio
  S.fuoco=0;zsTesto(140);posa('bacio');tw(te,{a:-.08},260,'o');await att(620);posa('soffio');zNota(900,500,.3,.04,'sine');await att(160);const b=pt(G,.62,.32),be=C.zsR!=null?!!C.zsR:Math.random()<.45;let X=null;await zsCuore(b[0],b[1],()=>{X=null;S.pan.v=0;zsSalotto(C,be).then(x=>{X=x;});});while(!X)await att(16);
  return zsFilmDopo(C,X,be);}
async function zsFilmDopo(C,X,be){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno}=Z,v=C.fgV,P=ZPU_P[v];
  const {lu,q,COP,lam,man:man_}=X;await X.film();await X.vestiti();if(Math.random()<(C.zsI!=null?C.zsI:.4)){C.inc=C.week+12;C.incV=v;}
  if(!be){await X.terremoto();await X.ferma(180);await att(520);await X.ultima();
    // il finale buono: silenzio sulla stanza a soqquadro. La lampada col vestito sopra si spegne con un clic, e da dietro il divano sale un cuore. Niente porte, niente tende
    await att(380);zTock(12,.28);zVib(10);await tw(lu,{la:0},110,'o');await att(420);
    for(let i=0;i<2;i++){const p=Z.mP(i?548:500,566);Z.spargi('cuore',1,{x:p[0],y:p[1],v:S.H*.12,s:i?30:44,d:1.9,c:[i?'#e8866a':'#d55d38'],g:-S.H*.02,a:-1.57,da:.12,w:.5});zNota(i?780:620,i?980:820,.22,.035,'sine');await att(300);}await att(520);
    {const b=Math.max(S.H*.3,S.H-S.ph);await tw(S.cam0,{x:505},420,'io');tw(S.cam0,{x:520,fy:Math.min(1165,330+600*b/S.W)},560,'io');tw(S,{hmin:600*b/S.W},560,'io');}C.sk.power=Math.min(100,(C.sk.power||0)+10);return zsE(C,'Bel film',[['pot',10],zsNrg(C,-40)]);}
  // ---------- vi beccano: passi, luce sotto la porta, la maniglia che gira. Tutto si ferma
  const por={k:0,l:0},[x0,yt0,yt1,yb0,yb1]=[866,206,137,905,965],lp=F('px',{z:1.02});lp.fa=()=>{if(por.l>.01&&por.k<.01){const a=Z.mP(890,706),d=Z.mP(1000,756);Z.quad(S.F.px,[a,d,[a[0],a[1]+7*S.W/S.cam.vw],[d[0],d[1]+9*S.W/S.cam.vw]],[1,.82,.45],por.l);const p=Z.mP(930,740),k=S.W/S.cam.vw;segno('bagliore',p[0],p[1],420*k,180*k,.4,[1,.72,.35],.6*por.l,true);}
    if(por.k<.01)return;man_.al=0;const E=e=>x0+(1000-x0)*e,k=por.k;Z.quad(S.F.px,[Z.mP(E(0),yt0),Z.mP(E(k),yt0+(yt1-yt0)*k),Z.mP(E(0),yb0),Z.mP(E(k),yb0+(yb1-yb0)*k)],[.97,.8,.45],1);const p=Z.mP(900,560);segno('bagliore',p[0],p[1],S.W*1.7*k,S.W*1.9*k,0,[1,.72,.35],.55*k,true);};
  tw(q,{k:.95},700,'i');await att(700);tw(S.cam0,{x:716,fy:1165,vw:600},620,'io');await att(330);tw(por,{l:1},120);zTonf(.55);await att(260);zTonf(.7);await att(200);q.man=.75;zTock(4,.3);await X.ferma(90);await att(430);
  zTonf(.7);zVib([60,40,90]);sfx('oh');Z.scossa(9,.45);tw(lu,{la:.55},200);tw(por,{k:1},170,'o');tw(S.cam0,{x:668,fy:1165,vw:700},320,'o');await att(130);const G2=X.G,tr={k:1};G2.al=1;if(P){G2.metti(P.l);
    // i popcorn rimasti tra i capelli: gli stessi che volano
    const pc=F('px',{z:7.03});pc.fa=()=>{if(G2.al<.01)return;for(const [u,w,d,a] of P.pop){const p=pt(G2,u,w),k=d*G2.h/760*S.W/1000*S.ks;segno('pop',p[0],p[1],k,k,a+G2.a,G2.col,G2.al);}};}else Z.cambia(G2,'lenz'+v);
  q.fine=1;Object.assign(G2,{pin:[],x:P?212:200,y:-900,a:0,h:P?620:610,z:7,kx:1,ky:1,col:[1,.95,.86]});tw(G2,{y:0},230,'o').then(()=>{tw(G2,{ky:1.05,kx:.98},90,'o').then(()=>tw(G2,{ky:1,kx:1},260,'b'));});att(260).then(()=>X.ultima());const pp=pt(G2,.5,.5);await att(140);Z.spargi('pop',20,{x:pp[0],y:pp[1]-S.H*.2,rx:40,v:520,s:20,d:1.4,a:-1.57,da:.9,w:12});
  // il padre: la ciabatta alzata che minaccia, la bocca che urla e i baffi che ballano. Lei trema, guarda lui, poi guarda te
  const Mi=F('ciabatta',{sys:'s',x:1500,h:800,z:6,fx:-1,vivo:.6}),bz={u:.2,v:.12,r:.34,a:0,pu:.2,pv:.45},bo={u:.57,v:.545,r:.1,ky:1,kx:1},ba={u:.57,v:.46,r:.13,dy:0,a:0};Mi.pin=[bz,ba,bo];const ur={k:1},pr=S.passo,gx0=G2.x;
  S.passo=(t,dt)=>{pr(t,dt);const u=ur.k,m=Math.sin(t*15);bz.a=(Math.sin(t*10.5)*.17+.05*Math.sin(t*23))*(.35+.65*u);bo.ky=1+(.34*Math.max(0,m)-.12*Math.max(0,-m))*(.4+.6*u);bo.kx=1-.06*m*u;ba.dy=-.012*Math.max(0,m)*(.4+.6*u);ba.a=.05*Math.sin(t*7.5)*u;G2.x=gx0+Math.sin(t*61)*2.2*tr.k;};
  await tw(Mi,{x:P?590:578,kx:1.06},320,'b');tw(Mi,{kx:1},200);zTonf(.45);Z.scossa(4,.25);
  await att(650);tw(tr,{k:.5},900);tw(ur,{k:.3},900);S.fuoco=.36;const d=30+(Math.random()*11|0);return zsE(C,'Il mister è tornato a casa',[zsNrg(C,-40),zsK(C,'boss',-d),zsK(C,'team',d)]);}
