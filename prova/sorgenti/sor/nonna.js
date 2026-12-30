// ---------- la nonna con la teglia di lasagne, un'ora prima della partita ----------
// quattro disegni della stessa nonna nella stessa cornice (teglia, delusa, piange, felice): si scambiano senza che la testa si muova
const zLasOggi=C=>C.year+'.'+C.round+(C.xm?'x':'');
ZSX.nonna={I:['b_cucina','nn1','nn2','nn3','nn4','nnt','nnv','cuoricino'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,spargi,segno}=Z;S.cam0={x:480,fy:985,vw:900};S.F.cuoricino=S.I.cuoricino;
  // il fumo (tre riccioli piatti) e la lacrima, fatti sul momento con la stessa mano
  const fogl=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c;};
  S.F.vapore=fogl(96,256,g=>{g.fillStyle='#fff';g.beginPath();for(let i=0;i<=60;i++){const u=i/60,x=48+Math.sin(u*6.6)*20;g.lineTo(x-13*Math.sin(Math.PI*u),6+u*244);}for(let i=60;i>=0;i--){const u=i/60,x=48+Math.sin(u*6.6)*20;g.lineTo(x+13*Math.sin(Math.PI*u),6+u*244);}g.fill();});
  S.F.lacrima=fogl(96,128,g=>{g.fillStyle='#7ba7d3';g.beginPath();g.moveTo(48,4);g.bezierCurveTo(56,34,88,58,88,86);g.bezierCurveTo(88,110,70,124,48,124);g.bezierCurveTo(26,124,8,110,8,86);g.bezierCurveTo(8,58,40,34,48,4);g.fill();});
  Z.fondoI('b_cucina');const qui=()=>Z.S===S&&!S.fin;
  const Y=-330,H=1270,G=F('nn1',{sys:'s',x:-520,y:Y,h:H,z:5}),te={u:.37,v:.2,r:.24,a:0,pu:.38,pv:.37},tg={u:.62,v:.64,r:.25,dx:0,dy:0,k:1};G.pin=[te,tg];
  const q={x:-520,y:0,te:0,tg:0,fu:1,sal:0,pia:0,dondola:1};const Fu=F('px',{z:6,sys:'s'});let fk=0;Fu.fa=t=>{fk+=((q.fu&&G.x>380?1:0)-fk)*.08;if(fk<.02)return;for(let i=0;i<3;i++){const u=(t*.34+i*.37)%1,o=pt(G,.53+i*.09,.6),k=S.W/360;segno('vapore',o[0]+Math.sin(t*1.3+i*2)*3*k,o[1]-(26+u*46)*k,(i%2?-1:1)*19*k,(34+u*22)*k,Math.sin(t+i)*.08,'#fffaf0',.62*fk*Math.sin(Math.PI*u));}};
  S.passo=(t,dt)=>{const s=Math.abs(Math.sin(t*6.6)),p=q.pia?Math.pow(Math.max(0,Math.sin(t*7.4)),3)*(.55+.45*Math.sin(t*1.7))*q.pia:0;
    te.a=Math.sin(t*1.5)*.03*q.dondola+q.te+p*.03;tg.dy=Math.sin(t*2.2)*.006*q.dondola-q.tg*.012;tg.k=1+q.tg*.1;
    G.x=q.x;G.y=Y+q.y+s*34*q.sal-p*14;G.ky=1+(s-.45)*.03*q.sal+Math.sin(t*2)*.004-p*.016;G.kx=1/Math.sqrt(G.ky);};
  // cambia espressione: un battito, e la faccia e' un'altra
  const volto=async n=>{await tw(q,{te:.05,y:-16},110,'io');G.n=n;G.im=S.I[n];tw(q,{te:0,y:0},300,'b');},salta=async n=>{await tw(q,{y:-46},120,'o');G.n=n;G.im=S.I[n];zTonf(.14);tw(q,{y:0},420,'b');};
  Z.buio(0);if(S.iris)await S.iris;await att(120);await tw(q,{x:500},640,'b');zTin(2,.05);tw(q,{tg:1},240,'o').then(()=>tw(q,{tg:0},420,'b'));
  const s=await zsP({k:'La nonna',t:'Vuoi le lasagne?',x:['Tra un\'ora c\'è la partita.'],b:['No, nonna','Sì, nonna']});
  if(!s){zTonf(.12);await volto('nn2');q.dondola=.35;tw(q,{te:-.035},900,'io');await att(1050);q.fu=0;await salta('nn3');Object.assign(tg,{r:.001});tw(q,{te:.02,pia:1},500,'io');zVib([20,60,20]);
    (async()=>{for(let i=0;qui();i++){const o=pt(G,i%2?.5:.675,.315);spargi('lacrima',1,{x:o[0],y:o[1],v:14,s:15,d:.95,c:'#ffffff',a:1.57,da:.1,g:S.H*.42,w:0});S.P[S.P.length-1].r=0;await att(i<8?330:620);}})();
    await att(1500);return zsE(C,'Hai fatto piangere la nonna',[zsK(C,'fans',-10)],{k:'La nonna',x:'I tifosi lo sono venuti a sapere.'});}
  // la teglia arriva davanti a te e sparisce a cucchiaiate
  zTin(5,.05);tw(q,{tg:2,y:-10},200,'o');await att(170);const o=pt(G,.6,.72),i0=zsInv(S,o[0],o[1]),hT=300,asp=S.I.nnt.width/S.I.nnt.height,tq={x:i0[0],y:i0[1],h:215,a:-.1,k:1},V=F('nnv',{sys:'s',z:8,al:0}),T=F('nnt',{sys:'s',z:8.1,al:0});let c=0;
  const pass=S.passo;S.passo=(t,dt)=>{pass(t,dt);const w=tq.h*asp*tq.k;for(const e of [V,T]){e.h=tq.h;e.y=tq.y;e.a=tq.a;e.kx=tq.k;e.ky=1/tq.k;e.x=tq.x;}T.uv=[c,0,1,1];T.asp=asp*(1-c);const d=w*c/2;T.x=tq.x+Math.cos(tq.a)*d;T.y=tq.y-Math.sin(tq.a)*d;};
  V.al=T.al=1;q.fu=0;salta('nn4');tg.r=.001;tw(tq,{h:hT,a:0},460,'b');await tw(tq,{x:500,y:26},460,'b');zTock(-3,.2);zVib(16);await att(260);
  for(const u of [.355,.625,.97]){tw(tq,{k:1.07,a:u<.5?.03:-.03},90,'o').then(()=>tw(tq,{k:1,a:0},260,'b'));zTock(4,.22);zVib(18);const m=pt(V,(c+u)/2,.35);c=u;spargi('tondo',7,{x:m[0],y:m[1],rx:26,ry:8,v:210,s:8,d:.6,c:['#e0a526','#d55d38','#c8321f'],a:-1.57,da:1.2});await att(u>.9?160:330);}
  T.al=0;zTin(9,.07);tw(q,{sal:1},260,'o');zVib([14,40,14]);for(let i=0;i<3;i++){zcCuori(Z,S,pt(G,.38,.02),5,90,190);zTin(4+i*3,.05);await att(270);}tw(q,{sal:.22},1500,'io');
  C.las=zLasOggi(C);await zsE(C,'Che mangiata',[zsNrg(C,-20),zRow({label:'Tutte le abilità',value:'−10',valCol:'var(--red)'})],{k:'La nonna',x:'Solo per questa partita.'});}};
