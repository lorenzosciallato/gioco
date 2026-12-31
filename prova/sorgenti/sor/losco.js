// ================= IL LOSCO CON LA BUSTA =================
// parcheggio, ore 23. La faccia non si vede mai: solo cappello, bavero e guanti. Il lampione fa il montaggio: si spegne, si riaccende, e lui non c'e' piu'
ZSX.losco={I:['b_losco','lol','lob','loc','lou','los','lod','loz'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,spargi}=Z,OF=8+C.srLvl*3,qui=()=>Z.S===S&&!S.fin;S.fondo=[.05,.11,.2];S.cam0={x:470,fy:1100,vw:900};
  const bg=Z.fondoI('b_losco'),L=F('lol',{x:360,y:1250,h:1100,z:.5}),lu={k:1,tr:0};L.fa=()=>{const k=Math.max(0,lu.k)*(1-lu.tr);if(k<.02)return;const a=Z.mP(0,150),b=Z.mP(720,1250);Z.quad(L.im,[a,[b[0],a[1]],[a[0],b[1]],b],[1,1,1],k);};
  const mix=(a,k)=>a.map(v=>v+(1-v)*k);
  // il corpo: ogni pezzo sta nella sua cornice 1000x900 [x,y,w,h, perno x, perno y]
  const BX={lob:[0,250,1000,650,500,900],loc:[136,4,728,360,500,330],lou:[320,510,360,390,500,880],los:[160,740,270,170,300,900],lod:[570,740,270,170,700,900],loz:[660,210,340,690,900,900]},D={};for(const [n,z] of [['lob',5],['loc',6],['loz',6.5],['lou',7],['los',7.2],['lod',7.2]]){const b=BX[n];D[n]=F(n,{sys:'s',z,ax:(b[4]-b[0])/b[2],ay:(b[5]-b[1])/b[3]});}
  const q={x:1500,y:0,h:955,ca:0,cy:0,ma:0,ap:0,bx:0,by:0,bk:1,ba:0,bz:0,om:0,su:0,no:0};
  const metti=(s,X,Y,r,k)=>{const b=BX[s.n],K=q.h/900*(k||1);s.x=q.x+(X-500)*q.h/900*S.ks;s.y=q.y-132+(900-Y)*q.h/900;s.h=b[3]*K;s.a=r||0;};
  S.passo=(t,dt)=>{const vh=S.base/S.W*S.cam.vw;S.cam0.fy=Math.min(1190,Math.max(850,92+vh));   // il lampione sta sempre in cima alla scena
    // luce: trema da sola, ogni tanto perde un colpo
    lu.tr=lu.k>.9?(t%4.3<.07||(t%4.3>.16&&t%4.3<.2)?.75:Math.sin(t*37)*.02+.02):0;const k=Math.max(0,lu.k)*(1-lu.tr);bg.col=mix([.42,.46,.58],k);const c=mix([.16,.18,.26],Math.max(0,k*(1-q.om)));for(const n in D)D[n].col=c;
    const r=Math.sin(t*1.9)*4;metti(D.lob,500,900-r*.3);D.lob.ky=1+Math.sin(t*1.9)*.004;metti(D.loc,500,330-r+q.cy,q.ca);
    const m=(1-q.ma)*420-92,g=Math.sin(t*2.4)*5;metti(D.los,300-q.ap*130,900+m-g,0);metti(D.lod,700+q.ap*130,900+m-g,0);metti(D.lou,500+q.bx,880+m-g+q.by,q.ba+Math.sin(t*2.4)*.012,q.bk);D.lou.al=q.no?0:q.bk>1.01?1:Math.min(1,q.ma*4);metti(D.loz,900,900+(1-q.su)*760-r,(1-q.su)*.25);D.loz.al=q.su>.01?1:0;
    const vi=q.no||q.x>1450?0:1;for(const n of ['lob','loc','los','lod'])D[n].al=n[2]==='s'||n[2]==='d'?vi*Math.min(1,q.ma*4):vi;if(!vi)D.lou.al=D.loz.al=0;};
  const colpo=v=>{lu.k=v;zTock(v?9:4,.06);};
  const spento=async ms=>{colpo(0);await att(70);colpo(.8);await att(60);lu.k=0;zTonf(.12);await att(ms);},acceso=async()=>{colpo(.9);await att(60);lu.k=.1;await att(80);colpo(1);zNota(118,118,.5,.02,'sawtooth');};
  Z.buio(0);if(S.iris)await S.iris;await att(120);
  // esce dal buio: passi lenti, si vede bene solo quando arriva sotto la luce
  q.om=.9;q.x=1440;(async()=>{for(let i=0;i<2;i++){zNota(95,60,.1,.13,'sine');zTock(-9,.05);await att(390);}})();tw(q,{om:0},950,'i');tw(q,{y:14},300,'io').then(()=>tw(q,{y:0},300,'io')).then(()=>tw(q,{y:12},300,'io')).then(()=>tw(q,{y:0},300,'io'));await tw(q,{x:500},950,'o');
  // si guarda intorno
  await tw(q,{ca:-.075,cy:6},220,'io');await att(110);await tw(q,{ca:.075},280,'io');await att(90);tw(q,{ca:0,cy:0},300,'io');await tw(q,{ma:1},380,'b');zTin(3,.04);let idle=1;
  (async()=>{while(idle&&qui()){await att(1900);if(!idle||!qui())return;tw(q,{ca:-.06},240,'io');await att(520);if(!idle||!qui())return;tw(q,{ca:.02},260,'io');tw(q,{by:-26},130,'o').then(()=>tw(q,{by:0},300,'b'));}})();
  const s=await zsP({k:'Parcheggio, ore 23',t:'Una busta',x:['Ti offre '+OF+' monete se domenica non vincete.'],b:['Vada via','Prendo']});idle=0;
  if(s){ // ---------- PRENDO: la busta viene verso di te, lui si tocca la tesa e il lampione se lo mangia
    C.bst={v:OF,g:Math.random()<.22};carSave();
    D.lou.z=9;await tw(q,{by:-40,bk:1.12},170,'o');tw(q,{ap:1},260,'o');zNota(300,620,.22,.06,'sine');await tw(q,{bk:1.62,by:-60,ba:-.05},300,'o');tw(q,{ma:0},300,'i');const da=q.by;await tw(q,{by:1500,ba:.1},320,'i');zTin(7,.06);zVib(16);q.no=0;D.lou.al=0;q.by=5000;
    await spento(160);q.no=1;await acceso();await att(160);
    return zsE(C,'',[zRow({label:'Se domenica non vincete',value:zCoin('+'+OF)})],{k:'Parcheggio, ore 23'});}
  // ---------- VADA VIA: ritira la busta, buio; quando torna la luce non c'e' piu' nessuno
  C.bstN=(C.bstN||0)+1;const R=zsK(C,'boss',3);cpObj(C);carSave();
  tw(q,{ma:0,by:200},360,'i');tw(q,{ca:-.05,cy:26},260,'o');await att(120);tw(q,{h:890,om:.5},420,'io');await spento(200);q.no=1;await acceso();await att(200);
  return zsE(C,'',[R],{k:'Parcheggio, ore 23'});}};
