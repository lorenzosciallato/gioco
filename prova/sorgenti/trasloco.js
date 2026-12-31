// ================= IL MISTER TRASLOCA =================
// si': gli scatoloni gli piovono davanti uno alla volta finche' di lui restano solo gli occhi e i baffi. no: si arrabbia
ZSX.trasloco={I:['b_cortile','indica','bravo','urla','tr1','tr2','tr3','tr4','tr5','tr6'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,pt,spargi,segno}=Z;S.cam0={x:560,fy:1190,vw:900};Z.fondoI('b_cortile');
  const vis=()=>S.base/S.W*1000/S.ks;   // quanto e' alta la scena, nelle nostre misure
  // sugli schermi bassi le figure si stringono: gli scatoloni no, cosi' la parete resta senza fessure
  const PA=[],largo=()=>{for(const b of PA)b.kx=b.sq/S.ks;};
  // una scatola: larghezza e altezza vere, base in (x,y). Cade dall'alto, si schiaccia, rimbalza
  const DM={tr1:[330,220],tr2:[290,220],tr3:[250,220],tr4:[220,220],tr5:[470,190],tr6:[300,150]};
  const sca=(n,x,y,h,z)=>F(n,{sys:'s',x,y,h:h||DM[n][1],z,kx:1});
  const cade=async(n,x,y,h,w,z,ms)=>{const s=sca(n,x,vis()+60,h,z);s.asp=w/h;s.a=(Math.random()-.5)*.24;s.sq=1;PA.push(s);await tw(s,{y,a:0},ms,'i');s.sq=1.07;s.ky=.84;tw(s,{sq:1,ky:1},300,'b');zTonf(.22+Math.random()*.12);zVib(10);Z.scossa(1.1,.14);const p=Z.sP(x,y+8);spargi('tondo',4,{x:p[0],y:p[1],rx:S.W*w/1000*.45,ry:3,v:60,s:13,d:.4,c:['#f3e2bd','#e3cfa0'],g:-20,al:.8,cr:.9});return s;};
  // il mister indica i "due scatoloni"
  const G=F('indica',{sys:'s',x:-620,h:560,z:5,vivo:.8,ax:.2}),br={u:.75,v:.38,r:.42,a:0,pu:.42,pv:.5},te={u:.32,v:.2,r:.3,a:0,pu:.36,pv:.45};G.pin=[br,te];
  const due=[sca('tr1',660,0,200,5.2),sca('tr4',905,0,185,5.1)];for(const d of due)d.asp=d.im.width/d.im.height;
  S.passo=t=>{if(G.n==='indica'&&!no)br.a=Math.sin(t*2.6)*.03;te.a=Math.sin(t*1.5)*.02;largo();};let no=0;
  Z.buio(0);if(S.iris)await S.iris;await tw(G,{x:190},560,'o');zTock(2,.1);
  const s=await zsP({k:'Il mister',t:'Il mister trasloca',x:['Ha detto «solo due scatoloni». Sono quarantasette.'],b:['No','Sì']});
  if(s){ // ---------- SI': la parete di scatoloni
    for(const d of due)tw(d,{x:d.x+760},300,'i');
    Z.cambia(G,'bravo',{ax:.5,h:760});G.vivo=.6;G.pin=[te];Object.assign(te,{u:.54,v:.2,r:.3,pu:.5,pv:.45});tw(G,{x:500},420,'o');await att(160);
    // [disegno, x, y, altezza, larghezza]: due file piene, due ai lati della faccia, una di traverso sulla pelata, e altre fin fuori dallo schermo
    const L=[['tr1',135,-4,222,340],['tr2',455,-4,222,300],['tr3',735,-4,222,260],['tr4',965,-4,222,200],['tr3',95,218,222,260],['tr1',385,218,222,320],['tr2',690,218,222,290],['tr1',995,218,222,320],['tr2',215,440,246,300],['tr4',868,440,246,212],['tr3',-20,440,246,170],['tr2',1070,440,246,190],['tr5',560,686,180,520],['tr6',150,686,172,300],['tr3',905,686,180,170],['tr6',470,866,150,300],['tr1',790,866,190,330],['tr2',175,858,190,280]];
    const T=[];for(let i=0;i<L.length;i++){const [n,x,y,h,w]=L[i];T.push(cade(n,x,y,h,w,6+i*.02,i<3?300:240));await att(i<2?120:i<6?75:i<12?50:40);if(i===5)te.a=0;}
    await Promise.all(T);Z.scossa(3,.3);zVib(30);await att(260);
    C.evN=(C.evN||0)+1;return zsE(C,'Quarantasette scatoloni',[zsK(C,'boss',10),zsNrg(C,-25)],{k:'Il mister'});}
  // ---------- NO: si arrabbia, e basta
  no=1;for(const d of due)tw(d,{x:d.x+760},260,'i');Z.cambia(G,'urla',{ax:.5,h:760});G.x=480;G.vivo=0;const bo={u:.57,v:.43,r:.16,k:1},p1={u:.2,v:.2,r:.28,a:0,pu:.2,pv:.5},p2={u:.87,v:.2,r:.28,a:0,pu:.85,pv:.5},ir={v:1};G.pin=[bo,p1,p2];zVib([60,30,60]);sfx('oh');
  S.passo=t=>{bo.k=1+(.04+.12*Math.sin(t*24))*ir.v;p1.a=Math.sin(t*27)*.1*ir.v;p2.a=-Math.sin(t*25)*.1*ir.v;G.a=Math.sin(t*61)*.006*ir.v;};await att(1050);tw(ir,{v:.12},350);await att(120);
  return zsE(C,'',[zsK(C,'boss',-6)],{k:'Il mister'});}};
