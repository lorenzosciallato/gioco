// ================= LA RADIO ALLE SEI =================
// si': si accende la luce rossa e lo speaker fa festa al microfono. no: la luce si spegne e lui si affloscia sul bancone
ZSX.radio={I:['b_radio','ra1','ra3','radesk','mic'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,segno}=Z;S.cam0={x:560,fy:880,vw:765};Z.fondoI('b_radio');const qui=()=>Z.S===S&&!S.fin;
  const o={y:882,x:548,b:.55,j:0,a:0,ky:1,kx:1},G=F('ra1',{z:3,h:707,vivo:.5});F('radesk',{z:4,ay:0,y:798.7,h:256.9});const mc={a:0},M=F('mic',{z:6,x:560,y:838,h:158,ay:.94}),L=F('px',{z:1}),lu={v:0,l:1,g:0};
  // la luce rossa: nella domanda lampeggia, poi si decide
  L.fa=()=>{const p=Z.mP(886.6,141),q=S.W/S.cam.vw,v=lu.l?(Math.sin(S.t*5)>0?.75:.12):lu.v;segno('px',p[0],p[1],122*q,56*q,0,'#43161c',(1-v)*.92);if(lu.g>.01)segno('bagliore',p[0],p[1],620*q,460*q,0,[1,.32,.24],lu.g*(.5+.12*Math.sin(S.t*9)),true);};
  const hd={u:.5,v:.2,r:.34,a:0,pu:.5,pv:.4};G.pin=[hd];
  S.passo=t=>{const b=Math.abs(Math.sin(t*5))*o.b;Object.assign(G,{x:o.x,y:o.y-b*16-o.j,a:o.a+Math.sin(t*5)*.022*o.b,ky:o.ky,kx:o.kx});hd.a=Math.sin(t*2.5)*.05*o.b;M.a=mc.a;};
  Z.buio(0);if(S.iris)await S.iris;
  const s=await zsP({k:'Ore 6:00',t:'Alla radio',x:['La radio locale ti vuole in diretta alle sei del mattino.'],b:['No','Sì']});
  if(s){lu.l=0;lu.v=1;tw(lu,{g:1},140,'o').then(()=>tw(lu,{g:.45},700,'io'));zTin(2,.1);zVib(20);await att(60);
    for(let i=0;i<2;i++){await tw(o,{ky:.93,kx:1.035},110,'o');tw(o,{ky:1.05,kx:.98,a:i%2?-.07:.07},150,'o');await tw(o,{j:56-i*6},210,'o');for(const n of [0,4,7])setTimeout(()=>{if(qui())zNota(392*Math.pow(2,(n+i*2)/12),392*Math.pow(2,(n+i*2)/12),.16,.07,'triangle');},n*14);await tw(o,{j:0},190,'i');zTonf(.35);zVib(14);Z.scossa(3,.18);tw(mc,{a:i%2?-.09:.09},70,'o').then(()=>tw(mc,{a:0},420,'b'));}
    tw(o,{ky:1,kx:1,a:0,b:1.2},260,'b');await att(180);
    C.evN=(C.evN||0)+1;return zsE(C,'In diretta',[zsK(C,'fans',10),zsNrg(C,-20)],{k:'Ore 6:00'});}
  tw(o,{b:0},240);lu.l=0;lu.v=.75;await att(120);lu.v=.1;zTock(-9,.3);await att(110);lu.v=.7;await att(130);lu.v=0;zTock(-12,.35);await att(160);
  await tw(o,{ky:.93},130,'o');G.n='ra3';G.im=S.I.ra3;G.asp=G.im.width/G.im.height;G.h=523;G.vivo=.35;G.pin=[];o.ky=1.08;tw(o,{ky:1},460,'b');zTonf(.3);zNota(260,150,.6,.12,'sine');await att(620);
  return zsE(C,'Niente diretta',[zsK(C,'fans',-2)],{k:'Ore 6:00'});}};
