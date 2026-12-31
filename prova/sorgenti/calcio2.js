// ---------- VI HA BECCATO: o torni in Italia, e il biglietto lo paga lui con una pedata, o resti ----------
async function zsCalcio(C,d){const Z=ZSCN,S=Z.S,{figura:F,tw,att,segno}=Z;await zsPronto();const f=zsFoglio({k:'El míster',t:'Il mister è tornato a casa',b:['Torna in Italia','Rimani']});zMxPizza(f.B[0]);const s=await zsScegli(f.B);
  if(s)return zsE(C,'Te quedas',[zsNrg(C,-40),zsK(C,'boss',-d),zsK(C,'team',d)]);
  zVolPronto();const io=zChiappe(C.club),EX=Promise.all([Z.carica('cal_0'),Z.carica('cal_g')]).catch(()=>null);await zsLetta(700);await zsTesto(150,1);await Z.buio(1,170);UI.replaceChildren();S.pan.v=0;S.L.length=0;S.P.length=0;S.passo=S.sopra=null;S.sx=S.sy=0;S.fuoco=0;S.hmin=0;
  const ex=await EX;if(ex){S.I.cal_0=ex[0];S.I.cal_g=ex[1];}
  // mister e chiappe insieme dal primo fotogramma, telecamera ferma: lui e' gia' furioso e gia' sbilanciato in avanti, l'altro non sa niente
  S.cam0={vw:572,x:590,fy:1205};Z.fondoI('b_casamx');const H_=405,X0=520,Y0=1045,A=ZCAL,G=F('cal_d',{x:X0,y:Y0,h:H_,z:3,ax:A.d.piede[0],ay:A.d.piede[1]}),w=H_*A.w/A.h,PU=[X0+(A.b.punta[0]-A.b.piede[0])*w,Y0-(A.b.piede[1]-A.b.punta[1])*H_];
  // il mister recita con la testa (gira sul collo) e con la pancia (balla quando se la ride): un perno per ciascuna, messi dove stanno in ogni disegno
  const HD={d:[.49,.24,.47,.34,.5,.52],'0':[.63,.22,.59,.31,.56,.45],a:[.63,.22,.59,.31,.56,.45],b:[.37,.2,.35,.3,.5,.45],c:[.33,.17,.33,.28,.45,.45]},te={a:0},pa={k:1},PT={u:.49,v:.24,r:.17,a:0,pu:.47,pv:.34},PB={u:.5,v:.52,r:.22,k:1},pi={u:.93,v:.42,r:.24,dx:0};G.pin=[PB,PT,pi];
  const posa=n=>{const k=n==='0'?'a':n,h=HD[n];G.n='cal_'+n;G.im=S.I[G.n];G.ax=A[k].piede[0];G.ay=A[k].piede[1];PT.u=h[0];PT.v=h[1];PT.pu=h[2];PT.pv=h[3];PB.u=h[4];PB.v=h[5];};G.prima=()=>{PT.a=te.a;PB.k=pa.k;};
  // la gamba che calcia sta a parte, appesa all'anca: cosi' la rincorsa e' un arco vero e non un cambio di figurina
  const gam={a:-.55},LG=ex?F('cal_g',{x:0,y:0,h:H_*A.g.h/A.h,z:3.05,ax:A.g.pu,ay:A.g.pv,al:0}):null;
  if(LG)LG.prima=()=>{const dx=(A.a.anca[0]-A.a.piede[0])*w*G.kx,dy=(A.a.anca[1]-A.a.piede[1])*H_*G.ky,k=Math.cos(G.a),n=Math.sin(G.a);LG.x=G.x+dx*k-dy*n;LG.y=G.y+dx*n+dy*k;LG.a=G.a+gam.a;LG.kx=G.kx;LG.ky=G.ky;};
  // di chi viene buttato fuori si vedono solo gambe e chiappe: dalla vita in su e' gia' fuori dallo schermo. Recitano loro: tremano, battono le ginocchia, si stringono, si schiacciano
  const lui={tr:0,x:0,sc:0,st:0,gi:0,y:0},PD={u:.05,v:.21,r:.2,kx:1,dx:0},PC={u:.33,v:.2,r:.36,kx:1,ky:1,dx:0},PG={u:.45,v:.62,r:.3,dx:0},CX=PU[0]-21,CO={x:CX,y:Y0+4,h:314,ax:.012,ay:.985,z:2.6},Q=[F('chiappe',CO),F('chiamaglia',Object.assign({},CO,{z:2.61}))];Q[1].col=Z.hex(zChiCol(C.club));Q[0].pin=Q[1].pin=[PC,PG,PD];
  for(const q of Q)q.prima=t=>{const b=Math.sin(t*4.4)*.012;q.x=CX+lui.x+Math.sin(t*52)*2.1*lui.tr;q.y=Y0+4-lui.y;PD.kx=1-lui.sc*1.75;PD.dx=lui.sc*.085;q.kx=1+b*.6;q.ky=1+lui.sc*.12-b;q.a=Math.sin(t*47)*.006*lui.tr;PC.kx=1-lui.st-lui.sc*.12;PC.ky=1+lui.st*.5+lui.sc*.4;PC.dx=0;PG.dx=Math.sin(t*38)*.017*lui.gi*lui.tr;};
  // d'impulso: un quarto di secondo per capire la scena, la gamba che si carica in un lampo, e via. Nessuna preparazione
  posa('d');G.a=0;G.x=X0-4;te.a=.05;
  Z.buio(0,110);tw(G,{ky:.965,kx:1.02},200,'io');await att(200);
  if(LG){posa('0');LG.al=1;gam.a=-.3;}else posa('a');G.a=-.03;G.x=X0-14;G.ky=.97;G.kx=1.03;
  tw(gam,{a:.72},130,'o');tw(G,{a:-.11,x:X0-16,ky:1.04,kx:.98},130,'o');tw(te,{a:-.1},120,'o');await att(135);
  // la pedata: tre fotogrammi di gamba che scende, poi taglio netto sul disegno del colpo, che arriva allungato e col piede ancora un filo indietro e si assesta. Nessuna figura in trasparenza
  tw(gam,{a:-.6},56,'i');tw(G,{x:X0-9,a:-.03,ky:1,kx:1},56,'i');tw(te,{a:.08},56);await att(56);
  // il colpo, tenuto fermo: il piede affonda, il sedere gli si deforma attorno
  lui.tr=0;lui.gi=0;lui.st=0;lui.sc=.3;lui.y=0;for(const q of Q)q.z+=.6;if(LG)LG.al=0;posa('b');G.x=X0;G.y=Y0;G.a=-.04;G.ky=.95;G.kx=1.13;pi.dx=-.06;tw(pi,{dx:0},50,'o');tw(G,{kx:1.07,a:0},60,'o');te.a=0;zVib([110,30,60]);const la={k:1};S.sopra=()=>{if(la.k>.01)segno('px',S.W/2,S.H/2,S.W*1.2,S.H*1.2,0,[1,.96,.84],.42*la.k);};tw(la,{k:0},130,'o');
  await io.pronto;await att(70);Z.scossa(11,.25);
  // parte: da qui le gambe sono quelle che scalciano, sempre attaccate al bordo destro
  for(const q of Q)q.al=0;const a=Z.mP(CX+42,Y0-232);io.parti(a[0],a[1],S.W/S.cam.vw*145);posa('c');G.ky=1.08;G.kx=.95;tw(G,{ky:1,kx:1},300,'b');tw(te,{a:-.1},220,'o');await att(150);zChiIO=io;C.mxR=1;}
// ---------- LUI: solo chiappe e gambe. In volo sta sempre a destra; in Italia cade un ammasso e nel campo resta il buco ----------
let zChiIO=null;
// il colore della maglia: se e' chiara si confonde con le mutande, allora si prende il secondo colore della squadra
const zChiCol=n=>{const q=(ZMXK[n]||[]).slice(2,5).filter(c=>/^#/.test(c));return q.find(c=>lum(c)<.72)||q[0]||'#d22a1d';};
function zChiappe(club){const W=stage.clientWidth,H=stage.clientHeight,d=Math.min(3,window.devicePixelRatio||1),I={},P_=[],col=zChiCol(club);
  for(const n of ['volo'])for(const k of ['d2','d1','a2','a1','c','m']){const m=new Image();m.src='i_'+n[0]+'l_'+k+'.webp';I[n+k]=m;P_.push(m.decode().catch(()=>0));}
  const tinta=m=>{const c=document.createElement('canvas');c.width=m.naturalWidth||1;c.height=m.naturalHeight||1;const g=c.getContext('2d');g.drawImage(m,0,0);g.globalCompositeOperation='multiply';g.fillStyle=col;g.fillRect(0,0,c.width,c.height);g.globalCompositeOperation='destination-in';g.drawImage(m,0,0);return c;};
  const pronto=Promise.race([Promise.all(P_).then(()=>{for(const n of ['volo'])I[n+'m']=tinta(I[n+'m']);}),zPcPausa(3000)]);
  const cv=document.createElement('canvas');cv.id='zPic';cv.width=Math.round(W*d);cv.height=Math.round(H*d);const g=cv.getContext('2d');
  // un arto: coscia che gira sull'anca, stinco che gira sul ginocchio
  const gamba=(n,k,a,b)=>{const D=ZCHI[n],q=D[k];g.save();g.translate(q.anca[0],q.anca[1]);g.rotate(a);g.translate(-q.anca[0],-q.anca[1]);g.save();g.translate(q.gin[0],q.gin[1]);g.rotate(b);g.translate(-q.gin[0],-q.gin[1]);g.drawImage(I[n+k+'2'],0,0,D.w,D.h);g.restore();g.drawImage(I[n+k+'1'],0,0,D.w,D.h);g.restore();};
  // le mutande viste da vicinissimo. (x,y) = centro del sedere, c da 0 a 1: a 0 sono un tondo grande come il sedere del disegno e ci combaciano (cosi' si entra e si esce con un taglio netto),
  // poi si aprono in due chiappe con la piega in mezzo e l'elastico arricciato, fino a riempire lo schermo. Niente trasparenze
  const lp=(a,b,k)=>a+(b-a)*k,mut=(x,y,s,c,fa)=>{if(c<=0)return;x=lp(x,W*.5,c*c);y=lp(y,H*.5,c*c);const cc=ss(c*3.2),r0=146*s,R_=r0+(Math.hypot(W,H)*.8-r0)*c*c,se=R_*(.05+.37*cc),rx=R_*(1-.26*cc),ry=R_*(1-.03*cc),sp=R_*(.49-.13*cc),rp=R_*(.083-.021*cc),n=4;g.save();
    g.beginPath();g.ellipse(x-se,y,rx,ry,0,0,7);g.ellipse(x+se,y,rx,ry,0,0,7);if(cc>.02)g.rect(x-R_*.6*cc,y-R_*.9,R_*1.2*cc,R_*1.5);g.clip();g.fillStyle='#fbf2df';g.fillRect(x-R_*1.5,y-R_*1.1,R_*3,R_*2.2);
    g.fillStyle='#ee7f52';g.beginPath();for(let j=-n;j<=n;j++){const py=y+(j+.3)*sp*.86;if(py<-rp||py>H+rp)continue;for(let i=-n;i<=n;i++){const px=x+(i+(j&1)*.5+.25)*sp;if(px<-rp||px>W+rp)continue;g.moveTo(px+rp,py);g.ellipse(px,py,rp*(1-.1*Math.abs(i)/n),rp,0,0,7);}}g.fill();
    // i due volumi: ogni chiappa e' chiara dove sporge e si scurisce girando verso il bordo e verso la piega
    for(const q of [-1,1]){const gx=x+q*se-R_*.10,gy=y-R_*.14,gr=g.createRadialGradient(gx,gy,R_*.12,x+q*se,y,Math.max(rx,ry)*1.02);gr.addColorStop(0,'rgba(190,150,104,0)');gr.addColorStop(.62,'rgba(190,150,104,'+(.10*cc).toFixed(3)+')');gr.addColorStop(1,'rgba(176,134,92,'+(.30*cc).toFixed(3)+')');g.fillStyle=gr;g.save();g.beginPath();g.rect(q<0?x-R_*2:x,y-R_*1.2,R_*2,R_*2.4);g.clip();g.beginPath();g.ellipse(x+q*se,y,rx,ry,0,0,7);g.fill();g.restore();}
    // la piega: una curva affusolata che nasce sotto l'elastico e muore in basso, con l'ombra morbida ai lati
    if(cc>.02){const fuso=(w,col)=>{g.fillStyle=col;g.beginPath();g.moveTo(x+R_*.02,y-R_*.5);g.bezierCurveTo(x+R_*(.03+w),y-R_*.2,x+R_*(-.04+w),y+R_*.22,x-R_*.01,y+R_*.56);g.bezierCurveTo(x+R_*(-.04-w),y+R_*.22,x+R_*(.03-w),y-R_*.2,x+R_*.02,y-R_*.5);g.fill();};fuso(.17*cc,'rgba(196,160,116,.10)');fuso(.10*cc,'rgba(196,160,116,.10)');
      // l'elastico arricciato in vita
      const eh=R_*.12*cc;g.fillStyle='#fffaf0';g.fillRect(x-R_*1.5,y-R_*.9,R_*3,eh);g.fillStyle='rgba(196,160,116,.42)';g.fillRect(x-R_*1.5,y-R_*.9+eh,R_*3,eh*.18);g.strokeStyle='rgba(196,160,116,.5)';g.lineWidth=R_*.012;g.beginPath();for(let i=-18;i<=18;i++){g.moveTo(x+i*R_*.07,y-R_*.89);g.lineTo(x+i*R_*.07+R_*.012,y-R_*.9+eh*.86);}g.stroke();}
    g.restore();};
  // strati della figura: gambe, corpo (che arriva un attimo dopo le gambe: B=[ritardo in su e giu', quanto si schiaccia]), maglia che sventola (ph)
  const fig=(n,x,y,s,px,py,a,kx,ky,A,B,ph)=>{const D=ZCHI[n];g.save();g.translate(x,y);g.rotate(a);g.scale(s*kx,s*ky);g.translate(-px,-py);gamba(n,'d',A[0],A[1]);gamba(n,'a',A[2],A[3]);
    g.save();if(B){g.translate(590,150+B[0]);g.scale(1+B[1],1-B[1]*1.3);g.translate(-590,-150);}g.drawImage(I[n+'c'],0,0,D.w,D.h);
    const M=I[n+'m'];if(ph==null||!M.width)g.drawImage(M,0,0,D.w,D.h);else{const k=M.width/D.w,x0=600;g.drawImage(M,0,0,x0*k,M.height,0,0,x0,D.h);for(let q=x0;q<D.w;q+=29){const w=Math.min(29,D.w-q),dy=Math.sin(ph-q*.028)*7*Math.max(0,1-(q-x0)/250);g.drawImage(M,q*k,0,w*k,M.height,q,dy,w+.6,D.h);}}
    g.restore();g.restore();};
  let m=0,t=0,vivo=0,x0=0,y0=0,s0=1,te=0,ti=0,fine=0,tf=0,bx=W/2,by=H*.484,su=0,sv=0,svk=11,tr=1e9,rb=0,cam=null,bot=0,tap=0,fer=0,AT=null,tsc=-1,cok=null,cop=null;const ss=q=>{q=Math.max(0,Math.min(1,q));return q*q*(3-2*q);};
  // ---- l'atterraggio: il disegno sta tutto in zAtterra, qui ci sono solo il tempo, lo scossone del campo e l'arrivo di Gioca ----
  const solco=dt=>{const u=t-ti;su+=(sv-su)*Math.min(1,dt*svk);if(Math.abs(sv-su)<.4)su=sv;zst.style.translate=su?'0 '+-su+'px':'';
    if(!bot&&u>=AT.TB){bot=1;zVib([130,40,50]);}
    // finito il colpo tenuto, il campo intero da' il suo scossone
    if(bot===1&&u>=AT.TB+AT.HS){bot=2;const K=[{transform:'none'},{transform:'scale(1.045)',offset:.12},{transform:'scale(1.008)',offset:.30},{transform:'scale(1.022)',offset:.48},{transform:'scale(1.003)',offset:.70},{transform:'none'}],o={duration:420,easing:'linear'};zst.style.transformOrigin=cv.style.transformOrigin=bx+'px '+by+'px';za(zst,K,o);za(cv,K,o);}
    const vg=t>=tr?t-tr:-1;AT.dis(g,u,bx,by-su,su,vg,rb);
    // mentre il campo e' salito, sotto continua il suo ultimo filo di colore: niente striscia vuota in fondo
    if(su>.5&&cam)try{g.drawImage(cam,0,cam.height-2,cam.width,1,0,H-su-1,W,su+2);}catch(e){}
    // Gioca e' arrivato: colpo secco, le zollette sobbalzano, e quello che resta attorno se ne va
    if(vg>=AT.GF){if(!tap){tap=1;zVib([40,20,20]);const K=[{transform:'none'},{transform:'scale(1.016)',offset:.25},{transform:'scale(1.004)',offset:.6},{transform:'none'}];zst.style.transformOrigin=cv.style.transformOrigin=bx+'px '+by+'px';za(zst,K,{duration:220});za(cv,K,{duration:220});za(cv,[{opacity:1},{opacity:1,offset:.3},{opacity:0}],{duration:420,fill:'forwards'});}if(vg>AT.GF+.42){via();return true;}}
    fer=u>AT.FINE&&su===sv&&vg<0;return false;};
  const giro=(tt,dt)=>{if(!vivo)return true;t+=dt;if(m===2&&fer&&su===sv&&tr>1e8)return false;   // tutto fermo: il disegno resta com'e'
    g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,W,H);
    if(m===1){const s1=W*.80/ZCHI.volo.w;
      if(tsc<0){// il colpo lo manda addosso alla telecamera: le mutande riempiono lo schermo, e sotto cambia il mondo
        const q=Math.min(1,t/.17),k=1+2.2*q*q,X=x0+W*.10*q,Y=y0-H*.07*q,s=s0*k,a=-.95+.5*q;if(q<.98)fig('volo',X,Y,s,560,125,a,1+.12*Math.sin(q*3.14),1,[.12,.28,-.1,-.2],null,0);mut(X+(15*Math.cos(a)-5*Math.sin(a))*s,Y+(15*Math.sin(a)+5*Math.cos(a))*s,s,Math.max(0,(q-.12)/.88),a);if(q>=1&&cok){cok();cok=null;}}
      else{// in volo, sempre a destra: prima scalcia nel panico, poi sull'oceano si arrende e le gambe ciondolano, poi vede la terra e frena all'impazzata
        const v=t-tsc,q=ss(v/.21),k=1+2.2*(1-q)*(1-q),s=s1*k,pan=1-ss((v-.42)/.3),fre=ss((v-1.66)/.22),flo=(1-pan)*(1-fre),e=te?Math.pow(Math.max(0,(t-te)/.2),2):0,
          a1=Math.sin(v*27)*.15*pan+Math.sin(v*5.2)*.05*flo+Math.sin(v*36)*.16*fre,b1=Math.sin(v*27-.9)*.30*pan+(.20+.07*Math.sin(v*5.2-.8))*flo+Math.sin(v*36-.9)*.28*fre,
          a2=-Math.sin(v*27)*.15*pan+Math.sin(v*5.2-1.1)*.05*flo-Math.sin(v*36)*.16*fre,b2=-Math.sin(v*27-.9)*.30*pan+(.16+.07*Math.sin(v*5.2-1.9))*flo-Math.sin(v*36-.9)*.28*fre,
          bob=u=>Math.sin(u*5.2)*H*.012+Math.sin(u*2.9)*H*.016*flo,X=W*(.755+.03*pan-.02*fre),Y=H*.47+bob(v),st=.10*pan*Math.sin(Math.min(1,v/.25)*3.14)+.05*pan-.05*fre,a=Math.sin(v*4.1)*.04+.06*flo-.07*fre,
          B=[(bob(v-.10)-bob(v))/s*1.7,.03*Math.sin(v*27-1.3)*pan+.022*Math.sin(v*5.2-1.6)*flo+.03*Math.sin(v*36-1.3)*fre];
        fig('volo',X+e*W*.95,Y-e*H*.10,s,560,125,a,1+st,1-st*.6,[a1,b1,a2,b2],B,v*(15+9*pan+7*fre));if(q<1)mut(X+(15*Math.cos(a)-5*Math.sin(a))*s*(1+st),Y+(15*Math.sin(a)+5*Math.cos(a))*s,s,1-q,a);if(e>1.2)m=0;}}
    if(m===2)return solco(dt);
    return false;};
  const via=()=>{vivo=0;cv.remove();zst.style.translate='';zst.style.transformOrigin='';};
  return {pronto,cv,via,parti(x,y,larg){x0=x;y0=y;s0=larg/290;m=1;t=0;tsc=-1;cop=new Promise(k=>{cok=k;});if(!vivo){vivo=1;stage.appendChild(cv);zCiak(giro,0);}},
    coperto(){return cop||Promise.resolve();},scopri(){if(tsc<0)tsc=t;},
    esci(){te=t;},
    pianta(){m=2;ti=t;if(zsBtY>H*.3&&zsBtY<H*.7)by=zsBtY;let lv=9;try{lv=zMu()||zEp()?9:ZLV(CAR.cat);}catch(e){}cam=zPt.querySelector('canvas');AT=zAtterra(W,H,d,col,cam,lv,bx,by);const z=getComputedStyle(zst).zIndex;cv.style.zIndex=z==='auto'?'0':z;zst.after(cv);},
    // quando sale il foglio delle squadre il campo scorre in su, cosi' la sagoma resta nel mezzo di quello che si vede
    su(){const f=H-3*Math.max(92,Math.min(124,H*.145))-88;sv=Math.max(0,by-Math.max(H*.15,f*.62));},
    giu(){sv=0;svk=15;},
    // Gioca cade dall'alto, pieno e opaco, con la sua ombra che gli si stringe sotto, e tappa il buco come un tombino
    risucchia(b){if(m!==2)return via();const GD=.30;tr=t+GD;fer=0;const q=b&&b.closest('.hxr');if(!q)return;for(const a of q.getAnimations())a.cancel();rb=q.getBoundingClientRect().width/2;
      const F=AT.GF*1000,D=F+250,K=[];for(let i=0;i<=8;i++){const p=i/8;K.push({transform:'scale('+(1+1.15*(1-p*p)).toFixed(4)+')',offset:p*F/D});}
      K.push({transform:'scale(1.09,.91)',offset:(F+45)/D},{transform:'scale(.965,1.04)',offset:(F+115)/D},{transform:'scale(1.012,.99)',offset:(F+185)/D},{transform:'none'});za(q,[{opacity:0},{opacity:0}],{duration:GD*1000});za(q,K,{duration:D,delay:GD*1000,easing:'linear'});
      const h=q.querySelector('.hal');if(h)za(h,[{opacity:0},{opacity:0}],{duration:D+GD*1000});}};}
// l'Italia dove si atterra: un punto solo, uguale per tutti, in mezzo alla penisola. Nessun posto riconoscibile
const ZITA=[12.3,Math.log(Math.tan(Math.PI/4+43.2*Math.PI/360))*180/Math.PI];
// il campo italiano per il modellino: lo stesso disegno della plancia (stessa categoria, stessa squadra), senza scritte, senza meteo e senza la fascia scura in basso
function zMxItalia(vo){try{const C=CAR,W=stage.clientWidth,H=stage.clientHeight,q=document.createElement('canvas');q.width=W*2;q.height=H*2;const g=q.getContext('2d');g.scale(2,2);zStadDraw(g,W,H,zMu()?3:ZLV(C.cat),carTeam(C.club)||{shirt:'#4aa3df',shorts:'#f2f2f2'},{T:64,B:H-38},'');
  const d=g.getImageData(4,H,1,1).data,GC='#'+[d[0],d[1],d[2]].map(v=>('0'+v.toString(16)).slice(-2)).join('');return vo.italia(q,GC);}catch(e){return Promise.resolve();}}
// la discesa, come quella che porta al campetto in Messico ma piu' svelta: dalla mappa ci si tuffa bassi verso il paese, che cresce sotto con le colline attorno; poi la telecamera si alza a piombo sul campo, finche' combacia con quello vero.
// u da 0 a 1; K0=[x,y,distanza,inclinazione] da dove si parte
function zMxScesa(vo,K0,u){const T=zVo.trk,k=zMxScesa.k&&zMxScesa.k.K0===K0?zMxScesa.k:(zMxScesa.k={K0,x:T([[0,K0[0]],[.36,ZITA[0]],[1,ZITA[0]]]),y:T([[0,K0[1]],[.36,ZITA[1]-.14],[.6,ZITA[1]-.31],[.76,ZITA[1]-.2],[1,ZITA[1]]]),d:T([[0,Math.log(K0[2])],[.36,Math.log(3.3)],[.6,Math.log(1.65)],[.76,Math.log(1.45)],[1,Math.log(vo.Dz)]]),e:T([[0,K0[3]],[.36,40],[.6,18],[.76,21],[1,90]])}),s=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);};
  return {cam:[k.x(u),k.y(u),Math.exp(k.d(u)),k.e(u)],it:ZITA,ita:s((u-.07)/.2),basso:.5*s((u-.3)/.22)*(1-s((u-.72)/.2))};}
// il viaggio. Raccordi da cartone: dalla casa alla mappa si passa dentro le mutande che vengono addosso alla telecamera; dalla mappa al campo ci si tuffa sull'Italia
async function zMxPedata(io){const vo=await zVolPronto(),e=ZSCN.S&&ZSCN.S.el,O={mondo:1,giu:1,razzo:1,velo:0,vt:0,ap:0};
  if(vo){vo.cv.style.transform='none';vo.cv.style.visibility='hidden';stage.appendChild(vo.cv);vo.disegna(5.75,O);}
  await Promise.race([io.coperto(),zPcPausa(600)]);
  if(e){e.style.visibility='hidden';try{ZSCN.chiudi(1);}catch(_){}}
  if(vo){vo.cv.style.visibility='';zMxItalia(vo);}io.scopri();
  if(!vo){await zPcPausa(700);io.esci();await zPcPausa(200);return;}
  // il passo del volo: svelto alla partenza, quasi sospeso in mezzo all'oceano, a capofitto sull'Italia. In mezzo all'oceano c'e' l'aereo dell'andata, che va per i fatti suoi: lo si sorpassa
  const FD=2.35,QF=1.0,TD=.85,vel=u=>u+.52*Math.sin(6.2832*u)/6.2832;let K0=null;
  await zCiak(t=>{if(vo.via)return true;const u=Math.min(1,t/FD),q=5.75-(5.75-QF)*vel(u),a=(u-.26)/.44;O.vt=t;O.aer=a>0&&a<1?1:0;O.ax=.50-1.05*a;O.ay=-.115+.02*Math.sin(t*3);const r=vo.disegna(q,O);K0=[r.P[0],r.P[1],r.D,r.el*180/Math.PI];return t>FD;},0);
  // la discesa sul paese: lui esce di lato, la telecamera si tuffa, e alla fine sotto c'e' il campo vero identico; la tela se ne va in un soffio e tornano la scritta, il meteo e l'ombra in basso
  io.esci();O.aer=0;if(K0&&vo.pronta)await zCiak(t=>{const u=Math.min(1,t/TD),e=u*u*(3-2*u);vo.disegna(QF,Object.assign(O,zMxScesa(vo,K0,.5*u+.5*e)));return u>=1;},0);
  za(vo.cv,[{opacity:1},{opacity:0}],{duration:150,easing:'ease-out',fill:'both'});await zPcPausa(150);vo.motore.va(0);vo.fine();for(const a of vo.cv.getAnimations())a.cancel();}
// ---------- L'ATTERRAGGIO, visto da lontano: una macchia in velocita' che precipita, il colpo che imbarca il prato, e nel campo resta lo scavo con la sua forma ----------
// Tutto e' disegnato con gli stessi pezzi del campo (tinte piatte, luce da sinistra in alto, ombra in basso a destra) ed e' funzione del solo tempo: nessun fotogramma a caso.
function zAtterra(W,H,d,col,campo,lv,bx,by,va){
  const S=Math.min(W,H*.62)/390,TB=.42,HS=.06,CO=.70,CD=.26,GF=.28,OM='rgba(8,28,24,',R=zRnd(4127),rr=(a,b)=>a+R()*(b-a),PI=Math.PI,ROT=-.2,FS=1.04,DY=3*S;
  const tela=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w*d));c.height=Math.max(1,Math.round(h*d));const g=c.getContext('2d');g.scale(d,d);return [c,g];};
  const scuro=(c,k)=>{const m=/^#?([0-9a-f]{6})$/i.exec(c);if(!m)return c;const n=parseInt(m[1],16);return 'rgb('+[n>>16,n>>8&255,n&255].map(v=>Math.round(v*k)).join()+')';};
  const mx=Math.max(W*.125,(W-430)/2),T0=64,B0=H-38,X0=mx,X1=W-mx,cy0=T0+(B0-T0)*.5;
  // ---- la sagoma: un uomo spiaccicato a braccia e gambe larghe, fatto di tratti tondi ----
  const TR=[[[0,-10],[.5,5],13.5],[[-5,-10],[-12.5,-13],[-18.5,-19],6.4],[[5,-10.5],[13,-11.5],[18.5,-17],6.4],[[-3,5],[-8.5,13],[-9.5,21.5],7.4],[[-9.5,21.5],[-14,24],6.2],[[3.5,5],[10.5,11],[17,16.5],7.4],[[17,16.5],[20,20.5],6.2]],
    TO=[[-.5,-17.5,5.8],[-19.2,-19.9,4.3],[19.2,-17.9,4.3]];
  const sag=(g,e,c)=>{g.strokeStyle=g.fillStyle=c;g.lineCap=g.lineJoin='round';for(const t of TR){g.lineWidth=t[t.length-1]+2*e;g.beginPath();g.moveTo(t[0][0],t[0][1]);for(let i=1;i<t.length-1;i++)g.lineTo(t[i][0],t[i][1]);g.stroke();}
    for(const o of TO){g.beginPath();g.arc(o[0],o[1],o[2]+e,0,7);g.fill();}};
  // quanto un punto sta fuori dalla sagoma (negativo = dentro)
  const fuori=(x,y)=>{let m=1e9;for(const t of TR)for(let i=0;i<t.length-2;i++){const a=t[i],b=t[i+1],vx=b[0]-a[0],vy=b[1]-a[1],q=Math.max(0,Math.min(1,((x-a[0])*vx+(y-a[1])*vy)/(vx*vx+vy*vy)));m=Math.min(m,Math.hypot(x-a[0]-vx*q,y-a[1]-vy*q)-t[t.length-1]/2);}for(const o of TO)m=Math.min(m,Math.hypot(x-o[0],y-o[1])-o[2]);return m;};
  // le zolle sollevate sul bordo: pezzi irregolari, erba sopra o terra rivoltata; dove passa la riga di centrocampo si portano via il gesso
  const riga=(cy0-by-DY)/S/FS,cr=Math.cos(ROT),sr=Math.sin(ROT),ZL=[];let gesso=0;
  for(let i=0;i<340;i++){const a=R()*6.283,q=R()*30,x=Math.cos(a)*q,y=Math.sin(a)*q*1.05,f=fuori(x,y);if(f<1.5||f>3.6)continue;if(ZL.some(z=>Math.hypot(z.x-x,z.y-y)<2.8))continue;
    const wy=x*sr+y*cr,ge=Math.abs(wy-riga)<3.3,n=5+(R()*3|0),ra=rr(1.5,2.9),P=[];for(let k=0;k<n;k++){const b=k/n*6.283+rr(-.3,.3),l=ra*rr(.7,1.15);P.push([Math.cos(b)*l,Math.sin(b)*l*rr(.6,.9)]);}
    const u=R();if(ge)gesso=1;ZL.push({x,y,P,ro:R()*3,c:ge?'#e6e8d8':u<.36?'#7d9f54':u<.58?'#6a8f4a':u<.72?'#8aa860':u<.88?'#7a5733':'#8a6238'});}
  const zolle=(g,c)=>{for(const z of ZL){g.save();g.translate(z.x,z.y);g.rotate(z.ro);g.fillStyle=c||z.c;g.beginPath();for(const p of z.P)g.lineTo(p[0],p[1]);g.closePath();g.fill();g.restore();}};
  const VA=[['#2f261b','#0f1812',3.3,4.2,3.0,3.8],['#4b3a27','#1b2a1f',2.8,3.6,3.0,3.8],['#5b4730','#213222',3.2,4.1,3.5,4.4]][va==null?0:va];
  const BW=100,[buco,bg]=tela(BW*S,BW*S);
  {const g=bg;g.scale(S,S);g.translate(BW/2,BW/2);g.scale(FS,FS);
    const strato=(f,al,dx,dy)=>{const [c,q]=tela(BW*S,BW*S);q.scale(S,S);q.translate(BW/2,BW/2);q.scale(FS,FS);q.translate(dx||0,dy||0);q.rotate(ROT);f(q);g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=al;g.drawImage(c,0,0);g.restore();};
    // la terra smossa attorno, come le chiazze consumate del campo
    for(let i=0;i<18;i++){g.fillStyle='rgba(190,160,104,.085)';g.beginPath();g.ellipse(rr(-9,9),rr(-11,11),rr(9,19),rr(8,17),R()*3,0,7);g.fill();}
    // le crepe corte che partono dalle punte
    g.save();g.rotate(ROT);g.strokeStyle='rgba(24,52,28,.55)';g.lineWidth=.9;g.lineCap='round';g.lineJoin='round';for(const [x,y,a,l] of [[-24,-24,-2.4,6],[23.5,-21.5,-.75,7],[-17.5,27.5,2.3,5.5],[23.5,24,.9,6.5],[-1,-25.5,-1.45,4.5],[-10,2,3.0,4.5],[11,-1,-.1,4]]){g.beginPath();g.moveTo(x,y);const ax=x+Math.cos(a)*l*.5+Math.cos(a+1.57)*1.2,ay=y+Math.sin(a)*l*.5+Math.sin(a+1.57)*1.2;g.lineTo(ax,ay);g.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);g.moveTo(ax,ay);g.lineTo(ax+Math.cos(a+.9)*l*.3,ay+Math.sin(a+.9)*l*.3);g.stroke();}g.restore();
    // l'ombra del bordo rialzato sull'erba, il giro di terra viva, le zolle
    strato(q=>{sag(q,1.3,'#081c18');zolle(q,'#081c18');},.32,1.5,1.9);strato(q=>{sag(q,1.25,'#5d4126');zolle(q);},1);
    // lo scavo, tre toni: la parete in luce (terriccio scuro in cima, argilla chiara sotto) dalla parte opposta al sole, il fondo, e l'ombra fredda che il bordo butta dentro
    strato(q=>{sag(q,0,'#6b4a2b');q.globalCompositeOperation='source-atop';q.translate(-.75,-.95);sag(q,.05,'#b8925b');q.translate(-1.25,-1.55);sag(q,.05,'#a37c4b');q.translate(2-VA[4],2.5-VA[5]);sag(q,.1,VA[0]);
      q.translate(VA[4],VA[5]);const [m,mg]=tela(BW*S,BW*S);mg.fillStyle=VA[1];mg.fillRect(0,0,BW*S,BW*S);mg.globalCompositeOperation='destination-out';mg.scale(S,S);mg.translate(BW/2,BW/2);mg.scale(FS,FS);mg.translate(VA[2],VA[3]);mg.rotate(ROT);sag(mg,-.2,'#000');mg.globalCompositeOperation='source-over';mg.fillStyle=VA[1];mg.beginPath();mg.arc(TO[0][0]+1.2-VA[2],TO[0][1]-4.6-VA[3],3.1,0,7);mg.fill();
      q.save();q.setTransform(1,0,0,1,0,0);q.globalAlpha=.86;q.drawImage(m,0,0);q.restore();},1);}
  // ---- le zollette: briciole in scala, ognuna col suo volo gia' scritto ----
  const ZO=[];for(let i=0;i<15;i++){const a=i/15*6.283+rr(-.25,.25);ZO.push({a,p0:rr(12,19),p1:rr(27,70),T:rr(.26,.46),h:rr(9,30),r:rr(1.25,2.5),q:rr(.6,1),ro:R()*3,c:i%3===0?'#7d9f54':i%3===1?'#6f4d2c':'#8a6238'});}
  if(gesso){ZO[3].c=ZO[4].c='#e6e8d8';ZO[3].a=1.25;ZO[4].a=2.0;ZO[3].p1=34;ZO[4].p1=41;}
  // ---- quello che sta attorno al campo e sobbalza quando arriva la botta: [x,y,larghezza,altezza,giro,forma(0 tondo,1 squadrato),quanto salta] ----
  const OG=[],car=(x,y,a,v)=>OG.push([x,y,v?23:13,v?13:23,a,1,.55]),tree=(x,y,r)=>OG.push([x,y,r*2.3,r*2.3,0,0,.28]),man=(x,y)=>OG.push([x,y,6.6,5.4,0,0,1.1]),
    panca=y=>OG.push([X1+10,y+15,10,30,0,1,.5]),gradi=(xc,y0,y1,w)=>{const n=Math.max(1,Math.round((y1-y0)/26)),h=(y1-y0)/n;for(let i=0;i<n;i++)OG.push([xc,y0+h*(i+.5),w,h,0,1,.42]);};
  if(lv===0){car(17,cy0+88,.08);car(15,cy0-86,-.06);for(const [x,y] of [[W-14,T0+34],[W-10,T0+58],[W-24,T0+50]])OG.push([x,y,17.6,17.6,0,0,.6]);
    panca(cy0+4);gradi(X0-19.6,cy0-26,cy0+26,13.2);man(X0-17,cy0-40);man(X0-18,cy0+38);man(X0-16,cy0+47);man(X1+17,cy0+46);
    for(const [x,y] of [[X0-17,H*.7],[X0-15,H*.718],[X0-21,H*.73]])OG.push([x+.6,y+.3,7.6,5.6,.5,0,1.9]);
    tree(W-13,H*.71,15);tree(W-30,H*.78,10);tree(W-8,H*.8,12);tree(6,H*.83,14);tree(W*.62,8,12);tree(W*.72,14,9);}
  else if(lv===1){car(W-10,T0+124,.05);car(W-11,T0+150,-.03);car(8,cy0+76,.05);car(9,T0+66,0);gradi(X0-28,cy0-38,cy0+38,14);panca(cy0-34);panca(cy0+6);
    tree(W-9,H*.66,13);tree(W-12,H*.73,11);tree(W-8,H*.8,14);tree(7,H*.78,12);tree(W*.56,10,12);tree(W*.66,17,10);tree(W*.75,9,13);}
  else if(lv===2){for(let i=0;i<3;i++)car(W-10,T0+116+i*19,0,1);gradi(X0-30.6,cy0-62,cy0+62,19.2);panca(cy0-36);panca(cy0+6);OG.push([W-11.5,cy0+72,15,20,0,1,.5]);
    tree(8,T0+34,13);tree(9,T0+58,11);tree(9,H*.72,13);tree(W-9,H*.73,12);tree(W*.58,11,13);tree(W*.68,17,10);tree(W*.76,10,11);}
  else{for(let y=T0+8;y<H*.82;y+=46)for(const s of [0,1]){const w=Math.max(8,X0-13);OG.push([s?W-w/2:w/2,y+23,w,44,0,1,.32]);}}
  const KC=campo?campo.width/W:1;
  for(const o of OG){const w=o[2]+2,h=o[3]+2,[c,g]=tela(w,h),[c2,g2]=tela(w,h),forma=q=>{q.beginPath();if(o[5])q.roundRect(-o[2]/2,-o[3]/2,o[2],o[3],Math.min(4,o[2]*.3));else q.ellipse(0,0,o[2]/2,o[3]/2,0,0,7);q.fill();};
    if(campo)try{g.drawImage(campo,(o[0]-w/2)*KC,(o[1]-h/2)*KC,w*KC,h*KC,0,0,w,h);}catch(e){}g.globalCompositeOperation='destination-in';g.translate(w/2,h/2);g.rotate(o[4]);forma(g);
    g2.translate(w/2,h/2);g2.rotate(o[4]);g2.fillStyle='#081c18';forma(g2);o.c=c;o.o=c2;o.w=w;o.h=h;o.t=.035+Math.hypot(o[0]-bx,o[1]-by)/(W*2.7);}
  // ---- il pezzo di prato attorno al punto d'impatto, da imbarcare ad anelli ----
  const RD=104*S,NA=18,AM=.42,[prato,pg]=tela(2*RD,2*RD);let pok=0;if(campo)try{pg.drawImage(campo,(bx-RD)*KC,(by+DY-RD)*KC,2*RD*KC,2*RD*KC,0,0,2*RD,2*RD);pok=1;}catch(e){}
  const imbarca=(g,cx,cy,A)=>{if(!pok||Math.abs(A)<.004)return;for(let k=0;k<NA;k++){const ro=RD*(1-k/NA),rm=RD*(1-(k+.5)/NA),s=1-A*Math.pow(1-rm/RD,1.7);g.save();g.beginPath();g.arc(cx,cy,ro,0,7);g.clip();g.drawImage(prato,cx-RD*s,cy-RD*s,2*RD*s,2*RD*s);g.restore();}
    if(A>0){const q=g.createRadialGradient(cx,cy,0,cx,cy,RD*.7);q.addColorStop(0,OM+(.62*A).toFixed(3)+')');q.addColorStop(1,OM+'0)');g.fillStyle=q;g.beginPath();g.arc(cx,cy,RD*.7,0,7);g.fill();}};
  // ---- il grumo: una macchia sola, allungata lungo la corsa, coi colori fusi in strisce e la coda sfrangiata ----
  const PEL='#eec3a2',CRE='#fbf5de',BLU='#0c2442',CS=scuro(col,.72),sx0=W*1.03,sy0=-H*.055,FB=[-1,-.66,-.22,.40,.72,1],FC=[BLU,col,CRE,PEL,CS],FL=[2.3,3.3,2.7,3.6,2.1];
  const scia=(g,x,y,r,dir,t,lk,wk,nl)=>{g.save();g.translate(x,y);g.rotate(dir);g.scale(lk,wk);const Y=FB.map((f,j)=>(j&&j<5?f+.055*Math.sin(t*37+j*1.9):f)*r);
    // le linguette che scappano dai fianchi
    for(let i=0;i<(nl?0:4);i++){const s=i%2?1:-1,x0=-r*(.5+i*.62+.25*Math.sin(t*23+i)),l=r*(1.0+.5*Math.sin(t*31+i*2)),o=s*r*(.93+.05*i);g.fillStyle=[CRE,col,PEL,CRE][i];g.beginPath();g.moveTo(x0+r*.5,o*.86);g.quadraticCurveTo(x0,o*1.16,x0-l,o*(1.22+.08*Math.sin(t*19+i)));g.quadraticCurveTo(x0-l*.3,o*.92,x0-r*.2,o*.7);g.closePath();g.fill();}
    g.save();g.beginPath();g.ellipse(0,0,r*1.12,r,0,-PI/2,PI/2);g.lineTo(-r*6,r);g.lineTo(-r*6,-r);g.closePath();g.clip();
    for(let i=0;i<5;i++){const a=Y[i],b=Y[i+1],L=r*(FL[i]+.45*Math.sin(t*29+i*2.3)),m=(a+b)/2+(b-a)*.35*Math.sin(i*5+t*17),ea=i===0?a*.55:a,eb=i===4?b*.55:b;g.fillStyle=FC[i];g.beginPath();g.moveTo(r*1.3,a-.4);g.lineTo(r*1.3,b+.4);g.lineTo(-L*.35,b+.4);g.quadraticCurveTo(-L*.8,eb,-L,m);g.quadraticCurveTo(-L*.8,ea,-L*.35,a-.4);g.closePath();g.fill();}
    // i pois, tirati in righette dentro la striscia panna
    g.fillStyle='#d8432f';for(let k=0;k<5;k++){const p=((t*7.3+k*.71)%1),xk=r*(.75-p*2.6),yk=(Y[2]+Y[3])/2+(k%2?.17:-.15)*r+(k%3-1)*.06*r;g.globalAlpha=1-p*.75;g.beginPath();g.ellipse(xk,yk,r*(.16+.16*p),r*.06,0,0,7);g.fill();}g.globalAlpha=1;
    g.restore();g.restore();};
  const DIR=Math.atan2(by-sy0,bx-sx0),cade=u=>{const f=Math.max(0,Math.min(1,(u-.12)/(TB-.12))),r0=W*.24,r1=9.5*S;return {f,e:Math.pow(f,1.12),r:1/(1/r0+(1/r1-1/r0)*Math.pow(f,1.45))};};
  const ON=[];for(let i=0;i<54;i++){const a=i/54*6.283+rr(-.05,.05),lu=Math.cos(a+2.25)>rr(-.35,.35);ON.push([a,rr(.93,1.07),rr(4.5,9),rr(1.1,2.2),lu?1:0]);}
  // la coda: l'ultima zolla, quella finita piu' in alto, torna giu' dopo il silenzio e cade dritta nel buco
  const ZC=[];for(let k=0;k<6;k++){const b=k/6*6.283+rr(-.3,.3),l=rr(.75,1.1);ZC.push([Math.cos(b)*l,Math.sin(b)*l*.8]);}
  const zcoda=(g,x,y,r,a)=>{g.save();g.translate(x,y);g.rotate(a);for(const [c,o] of [['#6f4d2c',.22],['#7d9f54',0]]){g.fillStyle=c;g.beginPath();for(const p of ZC)g.lineTo((p[0]+o)*r,(p[1]+o*1.2)*r);g.closePath();g.fill();}g.restore();};
  // ---- un fotogramma: u = tempo da quando il campo e' fermo, (cx,cy) = centro di Gioca sul campo, su = quanto e' salito il campo,
  //      vg = tempo da quando Gioca comincia a cadere (o -1), RB = raggio di Gioca ----
  return {TB,HS,GF,FINE:TB+HS+CO+CD+.3,dis(g,u,cx,cy,su,vg,RB){cy+=DY;const b0=u-TB,b=b0-HS;
    if(b0<0){ // sta arrivando: l'ombra gli corre incontro da destra in basso e si stringe, lui passa davanti alla telecamera e precipita
      const {f,e,r}=cade(u),al=Math.min(1,u/.12)*(.10+.20*f),h=(1-e);g.fillStyle=OM+al.toFixed(3)+')';g.beginPath();g.ellipse(cx+W*.16*h+1.5*S,cy+W*.20*h+2*S,13*S*(1+1.6*h),9*S*(1+1.6*h),DIR,0,7);g.fill();
      if(u>.12)scia(g,sx0+(cx-sx0)*e,sy0+(cy-sy0)*e,r,DIR,u,1,1);
      return;}
    if(b<0){ // il colpo, tenuto fermo: il prato si imbarca verso il punto, la macchia e' schiacciata li' in mezzo
      const q=Math.min(1,b0/.024),A=AM*(.72+.28*q);imbarca(g,cx,cy,A);scia(g,cx+Math.cos(DIR)*5*S,cy+Math.sin(DIR)*5*S,9.5*S,DIR,TB,.50-.12*q,1.5+.3*q,1);return;}
    // il prato torna su e rimbalza
    const A=b<.5?AM*Math.exp(-b*12)*Math.cos(b*34):0;imbarca(g,cx,cy,A);
    // gli oggetti attorno sobbalzano uno dopo l'altro, come l'onda li raggiunge
    if(b<.75)for(const o of OG){const q=b-o.t;if(q<=0||q>.36)continue;const hh=(q<.22?Math.sin(q/.22*PI):.28*Math.sin((q-.22)/.14*PI))*o[6],k=1+.13*hh,x=o[0],y=o[1]-su;g.globalAlpha=.30;g.drawImage(o.o,x-o.w/2*k+(1.5+4.5*hh)*S,y-o.h/2*k+(1.8+5.5*hh)*S,o.w*k,o.h*k);g.globalAlpha=1;g.drawImage(o.c,x-o.w/2*k-.8*hh,y-o.h/2*k-1.4*hh,o.w*k,o.h*k);}
    // l'erba si piega in un anello che corre via: chiaro verso il sole, scuro dall'altra parte
    if(b<.40){const q=b/.40,e=1-Math.pow(1-q,2.6),ra=(20+W*.40*e/S)*S,al=(1-q)*(1-q);for(const o of ON){const x=cx+Math.cos(o[0])*ra*o[1],y=cy+Math.sin(o[0])*ra*o[1]*.96;g.fillStyle=o[4]?'rgba(232,238,170,'+(.42*al).toFixed(3)+')':OM+(.30*al).toFixed(3)+')';g.beginPath();g.ellipse(x,y,o[2]*S*(1-.45*q),o[3]*S,o[0],0,7);g.fill();}}
    // la coda
    const c=b-CO,w=c-CD;
    // lo scavo: esce schiacciato insieme al prato e torna su con lui; un ultimo sussulto quando ci cade dentro la zolla
    {const k=(1-A*.9)*(w>0&&w<.3?1+.07*Math.exp(-w*17)*Math.cos(w*42):1),s=BW*S*k;g.drawImage(buco,cx-s/2,cy-s/2,s,s);}
    // le zollette
    const sal=vg>=GF&&vg<GF+.22?Math.sin((vg-GF)/.22*PI):0;
    for(const o of ZO){let q=Math.min(1,b/o.T),z=o.h*4*q*(1-q),p=o.p0+(o.p1-o.p0)*q;if(b>o.T){const v=b-o.T;if(v<.13){z=o.h*.13*Math.sin(v/.13*PI);p+=2.2*v/.13;}else p+=2.2;}if(sal)z+=7*sal*o.q;if(w>0&&w<.16&&o.p1<46)z+=3.2*Math.sin(w/.16*PI)*o.q;
      const x=cx+Math.cos(o.a)*p*S,y=cy+Math.sin(o.a)*p*S,k=(1+z/70)*S;g.fillStyle=OM+(.30/(1+z*.03)).toFixed(3)+')';g.beginPath();g.ellipse(x+(.7+z*.33)*S,y+(.8+z*.42)*S,o.r*k,o.r*k*o.q,o.ro,0,7);g.fill();g.fillStyle=o.c;g.beginPath();g.ellipse(x-z*.05*S,y-z*.09*S,o.r*k,o.r*k*o.q,o.ro+b*(b<o.T?9:0),0,7);g.fill();}
    if(c>0&&w<0){const q=c/CD,e=q*q,h=1-e,r=1/(1/(12*S)+(1/(2.6*S)-1/(12*S))*Math.pow(q,1.3)),tx=cx+1.5*S,ty=cy-2*S;g.fillStyle=OM+(.12+.2*e).toFixed(3)+')';g.beginPath();g.ellipse(tx+18*S*h,ty+23*S*h,2.6*S*(1+h),2.1*S*(1+h),0,0,7);g.fill();zcoda(g,tx+34*S*h,ty-50*S*h,r,c*13);}
    // Gioca che cade: la sua ombra sul campo, larga e spostata quando e' alto, stretta sotto di lui quando arriva
    if(vg>=0&&vg<GF&&RB){const q=vg/GF,h=1.15*(1-q*q);g.fillStyle=OM+(.34-.12*h).toFixed(3)+')';g.beginPath();g.arc(cx+RB*h*.50,cy-DY+su+RB*h*.64,RB*(1+.10*h),0,7);g.fill();}}};}
