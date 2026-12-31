// ================= IL POKER CON I COMPAGNI =================
// ti invitano e ti guardano. si': contenti. no: ti guardano delusi, tutti e tre
ZSX.poker={I:['b_poker','pm1','pm2','pm3','pn1','pn2','pn3','pktav','fic'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,segno}=Z;S.cam0={x:500,fy:1160,vw:890};Z.fondoI('b_poker');
  const mk=(k,x,z,f)=>{const o={k,x,f,d:0,ky:1,a:0,te:{u:.5,v:.25,r:.42,a:0,pu:.5,pv:.46}};o.B=F('pm'+k,{z,x,y:1034,h:649});o.B.pin=[o.te];return o;},L=[mk(1,212,2,0),mk(2,500,2.4,2),mk(3,792,2.1,4)],vi={v:1};
  F('pktav',{z:3,ay:0,x:500.3,y:844.4,h:397});const fi=[[500,1075,120,1,4],[640,1000,92,-1,3.8]],om=F('px',{z:3.5});for(const [x,y,h,fx,z] of fi)F('fic',{z,x,y,h,fx,ay:.9});
  om.fa=()=>{const q=S.W/S.cam.vw;for(const [x,y,h] of fi){const p=Z.mP(x,y);segno('tondo',p[0],p[1],h*1.45*q,h*.3*q,0,'#163d26',.5);}};
  S.passo=t=>{for(const o of L){o.B.y=1034-o.d;o.B.ky=o.ky*(1+Math.sin(t*2+o.f)*.005);o.te.a=o.a+Math.sin(t*1.3+o.f)*.022*vi.v;}};
  Z.buio(0);if(S.iris)await S.iris;
  const s=await zsP({k:'I compagni',t:'Poker con i compagni',x:['I compagni ti invitano a giocare a poker fino a tardi.'],b:['No','Sì']});
  if(s){for(const o of L){tw(o,{ky:.97},90,'o').then(()=>tw(o,{d:30,ky:1.01},170,'o')).then(()=>tw(o,{d:0,ky:1},200,'i'));await att(90);}zTin(2,.08);zVib(12);await att(620);
    C.evN=(C.evN||0)+1;return zsE(C,'',[zsK(C,'team',10),zsNrg(C,-25)],{k:'I compagni'});}
  tw(vi,{v:.25},200);for(const o of L){const B=o.B;tw(o,{ky:.98},80,'io').then(()=>{B.n='pn'+o.k;B.im=S.I[B.n];return tw(o,{ky:1},200,'o');});await att(110);}zNota(210,150,.4,.1,'sine');await att(900);
  return zsE(C,'',[zsK(C,'team',-4)],{k:'I compagni'});}};
