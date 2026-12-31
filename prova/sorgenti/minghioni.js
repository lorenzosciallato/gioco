
// ================= DOTTOR MINGHIONI E LA POZIONE =================
// sì: potenza +50 per una partita, quella dopo stai male (non giochi e non recuperi). no: la beve lui, diventa un culturista e poi un mostro, e il cerchio si chiude mentre cresce ancora
ZSX.mingh={I:['b_infermeria','mg1','mg2','mg3','mg4','mg5','mg7','mgc','mga','mgh','mgo','mge','mgn','mgl'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,segno,spargi}=Z;S.cam0={x:540,fy:1010,vw:880};const B=Z.fondoI('b_infermeria');
  // il temporale: il cielo si accende dietro la finestra, poi tutta la stanza. V: quanto è acceso, N: quanto si è fatto buio
  const L={v:0,n:0,f:0,verde:0,sag:[]},fin=F('px',{z:.5});fin.fa=()=>{const k=S.W/S.cam.vw;
    if(L.v>.01){const a=Z.mP(259,251),b=Z.mP(479,614);Z.quad(S.F.px,[a,[b[0],a[1]],[a[0],b[1]],b],[.86,.94,1],L.v*.62);for(const [x,y,l,r] of L.sag){const p=Z.mP(x,y);segno('px',p[0],p[1],7*k,l*k,r,'#fff3b8',Math.min(1,L.v*1.4));}}
    if(L.verde>.01){const p=pt(G,G.n==='mg1'?.277:.5,G.n==='mg1'?.53:.45);segno('bagliore',p[0],p[1],760*k,760*k,0,[.35,.95,.3],L.verde*(.42+.08*Math.sin(S.t*3)),true);}};
  const ve=F('px',{z:9});ve.fa=()=>{if(L.f>.01)segno('px',S.W/2,S.H/2,S.W*1.2,S.H*1.2,0,[.9,.96,1],L.f);};
  const lampo=(forte)=>{const x0=300+Math.random()*130;let x=x0,y=262;L.sag=[];for(let i=0;i<5;i++){const r=(i%2?-1:1)*(.45+Math.random()*.35),l=70+Math.random()*24;L.sag.push([x-Math.sin(r)*l/2,y+Math.cos(r)*l/2,l+8,r]);x-=Math.sin(r)*l;y+=Math.cos(r)*l;}
    L.v=1;L.f=forte;tw(L,{v:.15},110,'l').then(()=>{L.v=.85;return tw(L,{v:0},420,'l');});tw(L,{f:0},forte>.6?300:200,'l');for(let i=0;i<4;i++)zNota(62-i*6,30,.55+i*.25,.34-i*.05,i%2?'triangle':'sine',.09+i*.14);zVib(forte>.6?[40,40,80]:20);Z.scossa(forte>.6?9:4,.35);};
  // lui. M: respiro, tremito, risata; i perni sono testa, mani/muscoli, naso e occhio
  const M={r:1,tr:0,ri:0,gu:0,mu:0,on:1,cr:0,mo:0,st:0},G=F('mg1',{sys:'s',x:500,y:-1250,h:1015,z:6,al:0}),b={x:500,y:-1250,h:1015},te={u:.498,v:.17,r:.3,pu:.498,pv:.34,a:0},m1={u:.276,v:.5,r:.17,k:1},m2={u:.79,v:.55,r:.16,a:0,pu:.72,pv:.5},na={u:.5,v:.18,r:.075,k:1},oc={u:.46,v:.14,r:.07,k:1};
  const CU=[[.5,.225,.26,.33],[.154,.263,.25],[.843,.263,.25],[.4985,.232,.07],[.453,.209,.062]],PE={mg1:[[.498,.22,.3,.4],[.277,.53,.17],[.86,.57,.16,.74,.5],[.5,.25,.09],[.44,.21,.05]],mg2:[[.498,.22,.3,.4],[.445,.49,.15],[.545,.49,.15],[.5,.25,.09],[.44,.21,.05]],mg3:[[.498,.22,.3,.4],[.445,.5,.15],[.545,.5,.15],[.5,.25,.09],[.44,.21,.05]],mg4:[[.52,.22,.3,.4],[.49,.63,.3],[.6,.8,.1],[.48,.25,.09],[.44,.21,.05]],mg5:CU,mg7:CU};
  // i pezzi staccati che crescono a dismisura, uno alla volta: ognuno e' un disegno suo, attaccato al corpo nel suo punto
  const PZ=(n,u,v,ax,ay,fh,z,fx,w,o)=>({u,v,fh,w,k:1,on:0,a:0,o,s:F(n,{sys:'s',z,al:0,ax,ay,fx:fx||1})}),bs=PZ('mga',.2546,.339,0.7238,0.7073,0.3406,5.95,1,6.1),bd=PZ('mga',.7454,.339,0.7238,0.7073,0.3406,5.94,-1,7.3),gam=PZ('mgl',.578,.737,.304,.02,.29,6.1,1,5.2),hd=PZ('mgh',.4985,.335,0.5265,0.9226,0.2350,6.05,1,6.7),
    cz=PZ('mgc',0.5265,0.4909,.5,.62,1.75,5.96,1,9,hd),ore=PZ('mgo',0.9077,0.4514,.1,.58,0.2010,5.98,1,8.7,hd),oc2=PZ('mge',0.3360,0.3871,.62,.66,0.1878,6.2,1,10.3,hd),nas=PZ('mgn',0.5265,0.3756,.5,.3,0.3130,6.3,1,9.1,hd),TP=[bs,bd,gam,hd,cz,ore,oc2,nas];
  const perni=n=>{const [t,a,b,c,d]=PE[n];Object.assign(te,{u:t[0],v:t[1],r:t[2],pu:t[0],pv:t[3]});for(const [q,w] of [[m1,a],[m2,b],[na,c],[oc,d]])Object.assign(q,{u:w[0],v:w[1],r:w[2],pu:w[3],pv:w[4],dy:0,a:0},{k:1});G.pin=n==='mg7'?[te]:[te,m1,m2,na,oc];};
  const posa=(n,o)=>{Z.cambia(G,n,o);perni(n);};G.pin=[te,m1,m2,na,oc];
  let bol=0;S.passo=(t,dt)=>{const T=Math.sin(t*2.1),n=G.n,h=Math.abs(Math.sin(t*9.2)),trem=M.tr*Math.sin(t*57);if(M.cr){b.h+=b.h*M.cr*dt;M.mo+=dt;}
    G.x=b.x+trem*5;G.y=b.y+M.ri*h*14;G.h=b.h;te.a=T*.022*M.r+M.ri*Math.sin(t*4.6)*.05+trem*.012;te.dy=-M.ri*h*.008;G.a=M.ri*Math.sin(t*4.6)*.012+trem*.006;
    if(n==='mg1'){m1.a=Math.sin(t*3.1)*.09;m1.dy=Math.sin(t*2.4)*.008;m2.a=Math.sin(t*2.4+1)*.07;L.verde=G.al*.9;if((bol+=dt)>.22){bol=0;const p=pt(G,.28,.4);spargi('tondo',1,{x:p[0],y:p[1],rx:12,v:60,a:-1.57,da:.4,s:11,d:1.1,c:['#8be86a','#46cf3a'],g:-60});}}
    else if(n==='mg2'||n==='mg3'){const q=Math.max(0,Math.sin(t*(n==='mg2'?7:9.2)));m1.dy=m2.dy=-.012*q;m1.k=m2.k=1+.05*q;}
    else if(n==='mg4'){m1.k=1+M.gu*(.06+.09*Math.max(0,Math.sin(t*13)));}
    else if(n==='mg5'){m1.k=1+M.mu*.17*Math.max(0,Math.sin(t*5.4));m2.k=1+M.mu*.17*Math.max(0,-Math.sin(t*5.4));}
    else if(n==='mg7'){te.k=te.b||1;te.a+=Math.sin(t*5.1)*.03+M.st*.6;G.a+=M.st;}
    const N=L.n,l=L.v*.5;B.col=[1-.42*N+l*N,1-.34*N+l*N,1-.12*N+l*N];G.col=[1-.1*N*(1-L.v),1-.07*N*(1-L.v),1];
    for(const q of TP){const e=q.s;if(!q.on){e.al=0;continue;}const p=pt(q.o?q.o.s:G,q.u,q.v),f=1000/S.W,g=Math.min(1,Math.max(0,q.k-1)),y=Math.sin(t*q.w);e.al=1;e.x=p[0]*f;e.y=(S.base+4-p[1])*f/(S.ks||1);e.h=(q.o?q.o.s.h:b.h)*q.fh*q.k;e.ky=1+y*.045*g;e.kx=1-y*.045*g;e.a=(q.o?q.o.s.a:G.a)+(q===hd?te.a:0)+q.a+Math.sin(t*q.w*.7+1)*.05*g;e.col=G.col;}};
  Z.buio(0);if(S.iris)await S.iris;await att(60);C.mgW=C.week;G.al=1;zTonf(.28);await tw(b,{y:-300},420,'b');zTin(9,.05);
  const s=await zsP({k:'Dottor Minghioni',t:'Il dottor Minghioni ti offre la sua pozione magica, accetti?',x:[],b:['No','Sì']});
  if(s){// si toccano le punte delle dita, poi ride come i cattivi dei film
    C.mgP=1;await zsTesto(160);tw(L,{n:1,verde:0},700);tw(S.cam0,{vw:760,fy:985,x:530},900,'io');posa('mg2');zTock(-5,.18);await att(620);lampo(.4);await att(90);posa('mg3');M.ri=1;
    const HA=()=>{for(let i=0;i<5;i++){zNota(i?235:150,i?165:140,i?.13:.24,.2,'sawtooth',i?.2+i*.17:0);}};HA();await att(260);
    const r=zsE(C,'«Mu ha ha ha ha!»',[],{k:'Dottor Minghioni',x:'<span class="zmgb"><b>+50 potenza</b><i></i>una partita</span>'});
    (async()=>{await att(1500);if(!S.fin){lampo(.3);HA();}})();return r;}
  // ---------- «ce n'è di più per me»: beve e in tre secondi e mezzo gli cresce tutto. Ogni fulmine una cosa nuova
  M.r=1.6;tw(b,{h:1040},300,'b');await zsDice('Dottor Minghioni','Meglio, ce n\'è di più per me!',650);S.oy=.47;tw(b,{y:-60,h:1015},420,'io');tw(S.cam0,{vw:940,fy:1130,x:520},520,'io');tw(L,{n:1},1000);await zsVia();
  posa('mg4');M.r=.5;M.gu=1;L.verde=0;for(let i=0;i<3;i++)zNota(190+i*44,120+i*34,.1,.26,'sine',.06+i*.16);await att(520);M.tr=1;zNota(70,240,.32,.24,'triangle');await tw(m1,{k:1.3},280,'i');
  const boom=(n,h,f,su)=>{lampo(f);posa(n);b.h*=.93;tw(b,{h},420,'b');M.gu=0;zTonf(.55);const p=pt(G,.5,su||.3);spargi('stella',9,{x:p[0],y:p[1],rx:S.W*.32,v:360,s:27,d:.65,c:['#e0a526','#fff3b8'],g:0});};
  // culturista: più alto, bicipiti, faccia fiera
  boom('mg5',1180,.7);M.tr=0;M.mu=1;{const p=pt(G,.5,.45);spargi('px',12,{x:p[0],y:p[1],rx:S.W*.28,v:620,s:24,d:.8,c:['#3aa8a3','#277f86']});}for(let i=0;i<3;i++)zTin(i*5+4,.1+i*.08);await att(900);
  // e adesso un pezzo alla volta, a dismisura: braccio, orecchio, occhio, gamba, l'altro braccio, naso, capelli. Lui si spaventa e si storce dalla parte che pesa
  M.mu=0;G.n='mg7';G.im=S.I.mg7;perni('mg7');bs.on=bd.on=1;M.tr=.15;let gi=0;
  const cresce=async(q,k,st,x,ms)=>{gi++;q.on=1;zNota(150+gi*36,380+gi*80,.18,.22,'sine');zNota(400+gi*70,250+gi*50,.13,.13,'sine',.18);zVib(18);Z.scossa(3,.2);tw(M,{st},300,'b');tw(b,{x},320,'o');tw(q,{k},340,'b').then(()=>tw(q,{k:k*1.12},2600,'l'));await att(ms);};
  // la testa resta com'e': crescono solo i pezzi
  hd.on=1;await cresce(bs,2.7,-.07,640,430);await cresce(ore,5.4,.05,560,330);await cresce(oc2,2.9,-.05,520,340);await cresce(gam,1.9,.06,470,330);await cresce(bd,3,.08,400,360);await cresce(nas,2,-.03,470,320);
  // la chioma esplode: e cresce tutto ancora mentre il cerchio si chiude
  lampo(.45);zTonf(.6);zVib([20,30,40]);cz.on=1;cz.k=.3;tw(cz,{k:1.1},380,'b').then(()=>tw(cz,{k:1.75},1700,'l'));for(const [q,k] of [[bs,3.6],[bd,3.9],[ore,7.4],[oc2,3.9],[nas,2.6],[gam,2.5]])tw(q,{k},2100,'l');tw(M,{st:.03},400,'b');tw(b,{x:500},500,'io');M.tr=.45;M.cr=.05;await att(620);
}};
