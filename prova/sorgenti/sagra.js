// ================= LA SAGRA: ogni zona festeggia il suo piatto (sta solo nel titolo) =================
const ZSG_={nord:'della polenta',centro:'della porchetta',sud:'del caciocavallo impiccato',sicilia:'degli arancini',sardegna:'del maialetto allo spiedo'};
const zsSagra=C=>{const l=zPaese(String(C.club||'').toUpperCase()),z=zZona(l);return ZSG_[/^(etna|sicilia|saline|ragusa|u_palermo|u_catania)$/.test(l)?'sicilia':/^(sardegna|nuraghe|gallura|u_cagliari)$/.test(l)?'sardegna':z==='nord'||z==='padana'?'nord':z==='sud'||l==='molise'?'sud':'centro'];};
const ZSGH=1230;
ZSX.sagra={I:['b_sagra','sg1','sg4','sg5'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att}=Z;S.cam0={x:500,fy:1010,vw:800};Z.fondoI('b_sagra');
  // solo lui, a mezzo busto e grande: il taglio in basso resta sotto il pannello
  const o={x:500,y:-820,j:0,p:0,ky:1,kx:1,a:0,b:1},B=F('sg1',{sys:'s',z:4,x:500,h:ZSGH});
  S.passo=t=>{const b=Math.abs(Math.sin(t*3.2))*o.b;Object.assign(B,{x:o.x,y:-325+o.y+b*14+o.j+Math.abs(Math.sin(t*9.5))*16*o.p,kx:o.kx,ky:o.ky*(1+(b-.5)*.012*o.b),a:o.a+Math.sin(t*3.2)*.02*o.b});};
  Z.buio(0);if(S.iris)await S.iris;tw(o,{y:0},480,'b');zTock(2,.1);
  const s=await zsP({k:'La squadra',t:'Alla sagra '+zsSagra(C),x:['La squadra ti tiene il posto.'],b:['No','Sì']});
  if(s){for(let i=0;i<2;i++){await tw(o,{ky:.95,kx:1.025},100,'o');tw(o,{ky:1.02,kx:.99,a:i?-.05:.05},140,'o');zNota(420+i*110,560+i*110,.16,.08,'triangle');await tw(o,{j:75},190,'o');await tw(o,{j:0},170,'i');zTonf(.3);zVib(14);}tw(o,{ky:1,kx:1,a:0,b:1.2},240,'b');await att(150);
    C.money=Math.max(0,C.money-2);C.evN=(C.evN||0)+1;return zsE(C,'Che mangiata',[zsK(C,'team',8),zsNrg(C,-20),zRow({label:'Monete',value:'−2',valCol:'var(--red)'})],{k:'La squadra'});}
  // no: ci resta male il giusto, si gira e se ne va
  const posa=n=>{B.n=n;B.im=S.I[n];B.asp=B.im.width/B.im.height;};tw(o,{b:0},120);await tw(o,{ky:.97},110,'io');posa('sg4');o.ky=.985;tw(o,{ky:1},220,'o');await att(420);await tw(o,{ky:.98,a:-.012},110,'io');posa('sg5');tw(o,{ky:1,a:0},180,'o');await att(60);
  o.p=1;for(let i=0;i<3;i++)setTimeout(()=>{if(Z.S===S&&!S.fin)zTonf(.16);},i*230);await tw(o,{x:-480},850,'i');
  return zsE(C,'Sarà per un\'altra volta',[zsK(C,'team',-4)],{k:'La squadra'});}};
