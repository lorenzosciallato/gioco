// ================= KO: IL GIORNO DOPO LA POZIONE =================
// Minghioni ammanettato, di schiena, cammina verso il furgone con un agente che lo spinge; l'altro tiene la porta. Punta i piedi; tocchi Continua, lo fanno salire e il cerchio si chiude mentre sta ancora salendo
ZSX.ko={I:['b_strada','kv','kao','kd','kdg','kh0','ka','kag','kab','kaf','kagf'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,segno}=Z;S.cam0={x:500,fy:1100,vw:760};Z.fondoI('b_strada');
  // ogni pezzo e' appeso ai piedi del suo personaggio: cornice del disegno [x0,y0,x1,y1], terra a 1270. Piu' si allontanano piu' rimpiccioliscono
  const BX={kd:[-260,470,260,985],kdg:[-212,896,10,1274],kh0:[-190,196,190,640],ka:[-284,150,190,940],kag:[-168,850,8,1274],kab:[90,500,290,780],kaf:[-284,150,190,940],kagf:[-168,850,8,1274]},K=y=>(y-697)*1.5/1045,VY=880,VK=.47;
  const pez=(n,z,fx)=>{const b=BX[n],s=F(n,{z,fx:fx||1,ax:-b[0]/(b[2]-b[0]),ay:(1270-b[1])/(b[3]-b[1])});s.hp=b[3]-b[1];return s;},met=(s,x,y,k,a)=>{s.x=x;s.y=y;s.h=s.hp*k;s.a=a||0;};
  const q={y:1075,pa:1,in:0,gi:0,ay:0,sp:0},v={d:0},om=F('px',{z:1.9}),PX=500+(146+62)*VK/.446;
  const V=F('kv',{z:2,ay:1040/1048,x:500}),an=[-1,1].map(s=>F('kao',{z:s>0?2.6:2.2,ax:0,ay:0,fx:s})),lu=F('px',{z:2.1});
  const D={g1:pez('kdg',3),g2:pez('kdg',3,-1),h:pez('kh0',3.05),b:pez('kd',3.1)},A={g1:pez('kag',3.2),g2:pez('kag',3.2,-1),b:pez('ka',3.3),m:pez('kab',3.4)},B={g1:pez('kagf',2.3),g2:pez('kagf',2.3,-1),b:pez('kaf',2.4,-1),m:pez('kab',2.7,-1)};
  om.fa=()=>{const o=(x,y,w)=>{const p=Z.mP(x,y),k=S.W/S.cam.vw;segno('tondo',p[0],p[1],w*k,w*.2*k,0,'#22384f',.26);};o(500,VY-3,860*VK);o(B.x,VY+14,380*K(VY+14));};
  const om2=F('px',{z:2.95});om2.fa=()=>{const o=(x,y,w,a)=>{const p=Z.mP(x,y),k=S.W/S.cam.vw;segno('tondo',p[0],p[1],w*k,w*.2*k,0,'#22384f',.26*a);};o(500,q.y,430*K(q.y),1-q.in);o(A.x,A.y,390*K(A.y),1);};
  lu.fa=t=>{const kk=S.W/S.cam.vw;for(const s of [-1,1]){const on=Math.sin(t*11+(s>0?Math.PI:0))>0?1:.12,p=Z.mP(500+s*262*VK,VY+v.d-1000*VK);segno('bagliore',p[0],p[1],620*VK*kk,620*VK*kk,0,[.25,.55,1],.75*on,true);segno('bagliore',p[0],p[1],170*VK*kk,170*VK*kk,0,[.8,.93,1],.8*on,true);}};
  let fa=0,ult=0;
  S.passo=(t,dt)=>{fa+=dt*9.4*q.pa;const s1=Math.sin(fa),su=Math.max(0,s1)*44*q.pa,giu=Math.max(0,-s1)*44*q.pa,ph=Math.abs(s1)*9*q.pa,ro=s1*.022*q.pa,re=Math.sin(t*2.2)*2.5*(1-q.pa);
    if(q.pa>.6&&q.in<=0&&Math.floor(fa/Math.PI)!==ult){ult=Math.floor(fa/Math.PI);zNota(120,70,.07,.12,'sine');}
    V.y=VY+v.d;V.h=1048*VK;an.forEach((a,i)=>{const s=i?1:-1;a.x=500+s*328*VK;a.y=VY+v.d-883*VK;a.h=648*VK;a.kx=.4;});
    // lui: a terra, poi sul pianale. Quando punta i piedi si butta indietro
    const k0=K(q.y),fl=VY+v.d-235*VK,kf=.262,e=q.in,k=k0+(kf-k0)*e,y=q.y+(fl-q.y)*e-Math.sin(e*Math.PI)*16,g=q.gi;
    met(D.g1,500,y-su*k,k);met(D.g2,500,y-giu*k,k);met(D.b,500,y-(ph+re)*k,k,ro+g);met(D.h,500,y-(ph*1.15+re)*k,k,ro*.6+g*1.5);if(e>0){D.g1.z=D.g2.z=2.42;D.h.z=2.44;D.b.z=2.46;}
    // l'agente che spinge: un passo dietro di lui, la mano sulla schiena
    A.y=q.y+12-e*0;const ka=K(A.y);A.x=500-(345-q.sp*70)*ka;const w=q.pa*(1-e*.4);met(A.g1,A.x,A.y-giu*(e?.5:1)*ka,ka);met(A.g2,A.x,A.y-su*(e?.5:1)*ka,ka);met(A.b,A.x,A.y-(ph*w+re*.6)*ka,ka,-ro*.7+q.sp*.03);met(A.m,A.x+q.sp*26*ka,A.y-(ph*w+re*.6)*ka-e*46*ka,ka,-ro*.7+q.sp*.03);
    // l'altro: fermo accanto alla porta, la tiene
    const yb=VY+14,kb=K(yb);B.x=500+(328*1.4*VK)+232*kb;met(B.g1,B.x,yb,kb);met(B.g2,B.x,yb,kb);const r2=(Math.sin(t*1.8)+1)*.9;met(B.b,B.x,yb-r2*kb,kb);met(B.m,B.x,yb-r2*kb,kb);};
  S.passo(0,0);let vivo=1;(async()=>{while(vivo&&Z.S===S&&!S.fin){zNota(620,620,.24,.035,'triangle');await att(300);if(!vivo||S.fin)break;zNota(470,470,.24,.035,'triangle');await att(300);}})();
  Z.buio(0);if(S.iris)await S.iris;
  const fine=zsE(C,'La pozione del dottor Minghioni ti ha fatto male',[],{k:'<span class="zkoy">KO</span>',x:'Salti questa partita',dopo:1700});
  tw(S.cam0,{vw:690,fy:1006,x:528},1500,'io');await tw(q,{y:925},1500,'io');await tw(q,{pa:0},160);
  // punta i piedi, l'agente insiste
  let aspetta=1,am=Promise.resolve();const spinta=async()=>{tw(q,{sp:1},150);zNota(150,90,.09,.12,'sine');await tw(q,{gi:.05},150);tw(q,{sp:0},260,'b');await tw(q,{gi:0},300,'b');};
  (async()=>{while(aspetta&&!S.fin){am=spinta();await am;await att(900);}})();
  await fine;aspetta=0;await am;await zsVia();
  // su: lo spinge dentro e il cerchio si chiude mentre sta ancora salendo
  S.oy=.5;q.pa=.8;tw(q,{sp:1},220,'l');zNota(180,420,.22,.18,'sine');tw(q,{in:1},1500,'io');setTimeout(()=>{zTonf(.4);tw(v,{d:5},110).then(()=>tw(v,{d:0},420,'b'));},900);await att(420);setTimeout(()=>{vivo=0;},1200);
}};
