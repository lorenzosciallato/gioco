// ================= SCUOLA CALCIO: TRE BAMBINI A PALLA =================
// il cappellino e' staccato dal bambino, l'elica dal cappellino: con la pallonata parte e se lo porta via
ZSX.bimbi={I:['b_campo','bia0','biar','biao','biat','bia3','bia1','biac','bib0','bibr','bibo','bibt','bib3','bib1','bibc','bic0','bicr','bico','bict','bic3','bic1','bicc','bielica','pallone'],async fa(C){const Z=ZSCN,S=Z.S,{figura:F,tw,att,spargi,segno}=Z;S.cam0={x:500,fy:1046,vw:974};Z.fondoI('b_campo');
  const H=350,G=1012,qui=()=>Z.S===S&&!S.fin,U=H/764,mk=(k,x,g,f)=>{const o={k,x,g,f,j:0,s:0,a:0,dx:0,cx:0,cy:0,ca:0,ca1:1,w:5,sal:.35,rid:0,te:0};o.B=F('bi'+k+'0',{z:4,ay:760/764,x,y:g,h:H});o.C=F('bi'+k+'c',{z:4.1,ay:760/764,x,y:g,h:H});if(k==='b')o.E=F('bielica',{z:4.2,x,y:g,h:120*U,ay:.5});return o;};
  const a=mk('a',222,G-14,.4),b=mk('b',500,G+18,1.9),c=mk('c',778,G-14,3.1),L=[a,b,c],pl={x:706,y:G-34,a:0,r:44,al:1,om:G+10},P=F('pallone',{z:5,x:0,y:0,h:88,ay:.5,al:0}),om=F('px',{z:3.5});
  const om_=(x,y,w,al)=>{const p=Z.mP(x,y),q=S.W/S.cam.vw;segno('tondo',p[0],p[1],w*q,w*.2*q,0,'#2f5d35',al);};
  om.fa=()=>{for(const o of L)om_(o.x+o.dx,o.g-2,250*(1-Math.min(.4,o.y/300||0)),.3);if(pl.al)om_(pl.x,pl.om,86*Math.max(.45,1-(pl.om-pl.y)/700),.28);};
  let giro=0;S.passo=(t,dt)=>{for(const o of L){const u=Math.abs(Math.sin(t*(o.rid?9:3.1)+o.f)),sa=u*(o.rid?26:16)*o.sal+o.j,q=(u-.5)*(o.rid?.05:.03)*o.sal-o.s;o.y=sa;const ky=1+q,kx=1/Math.sqrt(Math.max(.5,ky)),an=o.a+Math.sin(t*2.1+o.f)*.018*o.sal+(o.rid?Math.sin(t*9+o.f)*.02:0),x=o.x+o.dx,y=o.g-sa;Object.assign(o.B,{x,y,ky,kx,a:an});
      const s=Math.sin(an),d=Math.cos(an);Object.assign(o.C,{x:x+o.cx,y:y-o.cy,ky,kx,a:an+o.ca});
      if(o.E){giro+=dt*o.w;const h=742*U*ky,aa=an+o.ca;o.E.x=x+o.cx+Math.sin(aa)*h;o.E.y=y-o.cy-Math.cos(aa)*h;o.E.a=aa;const c_=Math.cos(giro);o.E.kx=(c_<0?-1:1)*Math.max(.12,Math.abs(c_));o.E.ky=1;}}
    P.x=pl.x;P.y=pl.y;P.a=pl.a;P.al=pl.al;P.kx=pl.kx||1;P.ky=pl.ky||1;};
  const vol=(o,f)=>{o.B.n='bi'+o.k+f;o.B.im=S.I['bi'+o.k+f];},botto=(o,v)=>tw(o,{s:.16},70,'o').then(()=>tw(o,{s:0},v||420,'b'));
  Z.buio(0);if(S.iris)await S.iris;
  const s=await zsP({k:'Scuola calcio',t:'Alleni i più piccoli per un giorno?',x:[],b:['No','Sì']});
  if(!s){for(const o of L){vol(o,'t');o.sal=.08;tw(o,{s:.05},400,'o');await att(70);}zNota(330,180,.5,.12,'sine');tw(b,{w:.25},900,'o');tw(pl,{x:1160,a:11},2300,'io');for(let i=0;i<3;i++)setTimeout(()=>{if(qui())zTonf(.08);},i*420+200);await att(850);
    return zsE(C,'Ci sono rimasti male',[zsK(C,'fans',-4)],{k:'Scuola calcio'});}
  // la pallonata: parte dal piede di lei e arriva in faccia a quello con l'elica
  const lancia=async(da,su,ms)=>{const v=da.x<su.x?1:-1;await tw(da,{a:-.16*v,dx:-14*v},190,'o');tw(da,{a:.2*v,dx:16*v},90,'i').then(()=>tw(da,{a:0,dx:0},420,'b'));await att(60);zTonf(.55);zVib(18);
    const x0=pl.x,y0=pl.y,x1=su.x-v*20,y1=su.g-425*U,p={k:0};const fermo=S.passo,F_=()=>{const k=p.k;pl.x=x0+(x1-x0)*k;pl.y=y0+(y1-y0)*k-Math.sin(Math.PI*k)*90;pl.a=-v*k*-9;};const id=setInterval(F_,8);await tw(p,{k:1},ms,'l');clearInterval(id);F_();
    vol(su,'3');zTock(-9,.5);zTonf(.8);zVib([40,30,20]);Z.scossa(9,.3);pl.kx=.62;pl.ky=1.25;const q=Z.mP(x1,y1);spargi('stella',7,{x:q[0],y:q[1],v:190,s:22,d:.6,c:'#fff3b8',g:0,w:4});tw(su,{a:.22*v,dx:26*v,s:.2},80,'o');return{v,x1,y1};};
  tw(a,{sal:.1},200);tw(b,{sal:.1},200);tw(c,{sal:.1},200);await att(180);const h=await lancia(c,b,330);vol(a,'o');
  // l'elica parte e il cappellino se ne va come un elicottero
  tw(b,{w:46},260,'i');await att(190);tw(b,{cy:36,ca:.12},260,'o').then(()=>{tw(b,{cy:900,cx:210,ca:-.3},1900,'i');});for(let i=0;i<9;i++)setTimeout(()=>{if(qui())zNota(150+i*16,120+i*16,.07,.06,'square');},i*110);
  pl.kx=pl.ky=1;tw(b,{a:0,dx:0,s:0},520,'b');tw(pl,{y:pl.om-pl.r,x:h.x1+h.v*-60},300,'i').then(async()=>{zTonf(.3);await tw(pl,{y:pl.om-110},190,'o');await tw(pl,{y:pl.om-pl.r},190,'i');zTonf(.18);});
  await att(330);vol(b,'1');botto(b);zTin(3,.06);await att(320);
  // ridono tutti
  vol(c,'r');c.rid=1;tw(c,{sal:1},200);zNota(520,700,.12,.08,'triangle');await att(90);vol(a,'r');a.rid=1;tw(a,{sal:1},200);zNota(600,800,.12,.08,'triangle');await att(180);vol(b,'r');b.rid=1;tw(b,{sal:1},200);zNota(460,640,.12,.08,'triangle');await att(360);
  C.evN=(C.evN||0)+1;await zsE(C,'Che giornata',[zsK(C,'fans',10),zsNrg(C,-25)],{k:'Scuola calcio'});}};
