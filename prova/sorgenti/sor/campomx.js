// ================= IL CAMPETTO MESSICANO VISTO DALL'ALTO =================
// una lista sola di cose (case, tende, alberi, gomme colorate, gente): la usano sia la plancia sia il volo in 3D, così combaciano
const ZMXC={ros:'#d9447b',gia:'#f0b12f',tur:'#1f9e97',aran:'#e2703a',vio:'#7d5bb0',cel:'#4aa8d8',lim:'#8bb544',cor:'#ef7f6b',bia:'#f7f0df',mat:'#b4553a'};
function zMxVille(W,H){const R=zRnd(1910),rr=(a,b)=>a+R()*(b-a),mx=Math.max(W*.125,(W-430)/2),T=64,B=H-38,X0=mx,X1=W-mx,cy=T+(B-T)*.5,C=Object.values(ZMXC).slice(0,8),V={W,H,X0,X1,T,B,cy,case:[],alb:[],aga:[],tende:[],tin:[],gom:[],gente:[],fili:[],auto:[],scal:[]};
  const casa=(x,y,w,h,z,c)=>{V.case.push({x,y,w,h,z,c});if(w>18&&h>18&&R()<.75)V.tin.push({x:x+w*rr(.25,.75),y:y+h*rr(.25,.75),r:3.4,z});};
  // il barrio attorno: isolati e strade; il campo sta in un vuoto al centro
  const lotti=(x0,y0,x1,y1)=>{for(let y=y0;y<y1;){const h=Math.min(rr(26,46),y1-y);for(let x=x0;x<x1;){const w=Math.min(rr(26,48),x1-x);if(w>12&&h>12&&R()<.93)casa(x+1,y+1,w-2,h-2,rr(11,26),C[R()*C.length|0]);x+=w;}y+=h;}};
  const S=22,L=118;for(let i=-9;i<=9;i++)for(let j=-8;j<=12;j++){const x=X1+20+i*(L+S),y=-150+j*(L*.92+S);const x1=x+L,y1=y+L*.92;if(x1>-22&&x<W+22&&y1>-30&&y<H+30)continue;if(R()<.1){for(let k=0;k<7;k++)V.alb.push({x:rr(x+10,x1-10),y:rr(y+10,y1-10),r:rr(8,14),c:k%3?0:1});continue;}lotti(x,y,x1,y1);}
  // dentro lo schermo, ai due lati
  const s=X0-14;                                           // spazio a sinistra del campo
  const col=[['ros',T+22,58],['gia',T+84,44],['tur',cy-128,52],['aran',cy+92,50],['vio',cy+146,46],['cel',cy+196,58]];for(const [c,y,h] of col)casa(-26,y,Math.max(10,s-15)+26,h,18,ZMXC[c]);
  V.scal.push({x:X0-32,y:cy-62,w:15,h:126});
  const cd=[['cel',T-4,50],['bia',T+50,62],['ros',cy+64,58],['gia',cy+126,44],['tur',cy+174,60]];for(const [c,y,h] of cd)casa(X1+26,y,60,h,18,ZMXC[c]);
  V.tende.push({x:X1+13,y:cy-116,w:24,h:26,a:ZMXC.ros,b:ZMXC.bia},{x:X1+15,y:cy-86,w:24,h:26,a:ZMXC.gia,b:ZMXC.bia},{x:X1+13,y:cy-56,w:24,h:26,a:ZMXC.tur,b:ZMXC.bia});
  V.alb.push({x:W*.5,y:12,r:15,c:1},{x:W*.61,y:20,r:11,c:0},{x:W*.4,y:20,r:10,c:0},{x:X1+22,y:cy+38,r:13,c:1},{x:X0-22,y:cy-92+20,r:9,c:0},{x:X1+18,y:H*.86,r:14,c:2},{x:X0-22,y:H*.84,r:14,c:1},{x:X1+24,y:T+128,r:12,c:0});
  for(const [x,y] of [[X0-17,T+8],[X1+17,T+150],[X1+15,cy+8],[X0-18,cy+84],[X1+16,H*.8]])V.aga.push({x,y,r:7.5});
  // gomme mezze interrate e dipinte lungo il campo
  let k=0;for(let y=T+4;y<H;y+=15.5){V.gom.push({x:X0-9,y,c:C[k%8]});V.gom.push({x:X1+9,y:y+7,c:C[(k+3)%8]});k++;}for(let x=X0+2;x<X1;x+=15.5){if(Math.abs(x-W/2)<26)continue;V.gom.push({x,y:T-9.5,c:C[k++%8]});}
  for(let i=0;i<3;i++)for(let y=cy-58;y<cy+62;y+=5.2)if(R()<.72)V.gente.push({x:X0-29.5+i*5,y:y+rr(-.7,.7),c:C[R()*8|0]});
  for(const [x,y] of [[X1+22,cy-28],[X1+27,cy-24],[X1+20,cy-20],[X0-16,cy+72],[X0-20,cy-70],[X1+18,cy+52],[X1+21,cy+58]])V.gente.push({x,y,c:C[R()*8|0]});
  V.auto.push({x:12,y:cy+76,c:'#f3efe2',v:1},{x:12,y:T+140,c:ZMXC.lim,v:1});
  V.fili.push([-6,cy-150,X0-6,cy-176],[X1+6,cy+44,W+6,cy+74],[-6,H*.7,X0-4,H*.735],[X1+4,T+36,W+6,T+16],[W*.33,2,W*.86,50]);return V;}
// il terreno: terra battuta rossiccia, chiazze d'erba secca, righe di calce tremolanti. Senza niente in piedi
function zMxTerra(g,V){const {W,H,X0,X1,T,B,cy}=V,R=zRnd(4021),rr=(a,b)=>a+R()*(b-a),PWx=X1-X0,PH=B-T,mxx=(X0+X1)/2;
  g.fillStyle='#c3a27c';g.fillRect(-5,-5,W+10,H+10);for(let i=0;i<170;i++){g.fillStyle=i%2?'rgba(120,84,52,.12)':'rgba(255,240,208,.16)';g.beginPath();g.ellipse(R()*W,R()*H,rr(3,13),rr(2,7),R()*3,0,7);g.fill();}
  g.save();g.beginPath();g.roundRect(X0-13,T-13,PWx+26,PH+90,4);g.clip();g.fillStyle='#a26d3b';g.fillRect(0,0,W,H);
  for(let i=0;i<46;i++){g.fillStyle=i%3?'rgba(196,140,86,.13)':'rgba(84,54,28,.10)';g.beginPath();g.ellipse(rr(X0,X1),rr(T,B),rr(18,64),rr(12,38),R()*3,0,7);g.fill();}
  const erba=(x,y,rx,ry,n)=>{for(let i=0;i<n;i++){const a=R()*6.28,q=Math.sqrt(R()),px=x+Math.cos(a)*q*rx,py=y+Math.sin(a)*q*ry;g.fillStyle=['rgba(112,128,58,.30)','rgba(134,142,70,.26)','rgba(92,112,54,.26)'][i%3];g.beginPath();g.ellipse(px,py,rr(5,17)*(1.2-q*.6),rr(3,9)*(1.2-q*.6),R()*3,0,7);g.fill();}};
  erba(X0+16,cy-150,46,110,110);erba(X1-16,cy+140,50,130,120);erba(X1-20,T+70,42,64,60);erba(X0+22,B-90,56,80,80);erba(mxx-46,cy+168,46,30,34);erba(mxx+60,cy-176,40,26,28);
  for(let i=0;i<150;i++){g.fillStyle=i%2?'rgba(70,38,22,.16)':'rgba(238,200,150,.20)';g.beginPath();g.ellipse(rr(X0-8,X1+8),rr(T-8,B),rr(.8,2.4),rr(.7,1.6),R()*3,0,7);g.fill();}
  // polvere chiara dove si gioca di più, solchi
  const blot=(x,y,rx,ry)=>{for(let i=0;i<24;i++){g.fillStyle='rgba(222,176,122,.075)';g.beginPath();g.ellipse(x+rr(-1,1)*rx*.6,y+rr(-1,1)*ry*.6,rr(.2,.6)*rx,rr(.2,.6)*ry,R()*3,0,7);g.fill();}};blot(mxx,T+18,PWx*.24,30);blot(mxx,B-20,PWx*.24,34);blot(mxx,cy,PWx*.3,PWx*.26);
  g.strokeStyle='rgba(255,250,236,.46)';g.lineWidth=2.4;g.lineCap='round';
  const ln=(x1,y1,x2,y2)=>{const n=Math.ceil(Math.hypot(x2-x1,y2-y1)/24);let px=x1,py=y1;for(let i=1;i<=n;i++){const e=i<n?.9:0,x=x1+(x2-x1)*i/n+(x1===x2?rr(-e,e):0),y=y1+(y2-y1)*i/n+(y1===y2?rr(-e,e):0);g.globalAlpha=R()<.09?.25:rr(.75,1);g.beginPath();g.moveTo(px,py);g.lineTo(x,y);g.stroke();px=x;py=y;}g.globalAlpha=1;},rec=(a,b,c,d)=>{ln(a,b,c,b);ln(a,d,c,d);ln(a,b,a,d);ln(c,b,c,d);};
  const aw=PWx*.36,ah=Math.max(104,PH*.16);rec(X0,T,X1,B);ln(X0,cy,X1,cy);rec(mxx-aw,T,mxx+aw,T+ah);rec(mxx-aw,B-ah,mxx+aw,B);for(const s of [1,-1]){g.beginPath();g.arc(mxx,s>0?T+ah-PWx*.075:B-ah+PWx*.075,PWx*.13,s>0?.615:-Math.PI+.615,s>0?Math.PI-.615:-.615);g.stroke();}
  g.restore();}
const zMxS=(h,k)=>zShade(h,k);
// quello che sta in piedi, visto da sopra
function zMxSopra(g,V){const O='rgba(58,24,20,.30)',R=zRnd(77),rr=(a,b)=>a+R()*(b-a),{W,X0,X1,T}=V,rt=(x,y,w,h,c,r)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r||0);g.fill();};
  const po=(X1-X0)*.085,mxx=(X0+X1)/2;
  for(const q of V.scal){rt(q.x+3,q.y+4,q.w,q.h,O,1);for(let i=0;i<3;i++)rt(q.x+i*q.w/3,q.y,q.w/3+.3,q.h,[ZMXC.gia,ZMXC.tur,ZMXC.ros][i],0);g.fillStyle='rgba(40,16,20,.18)';for(let i=1;i<3;i++)g.fillRect(q.x+i*q.w/3,q.y,.9,q.h);}
  for(const q of V.gom){g.fillStyle=O;g.beginPath();g.arc(q.x+1.4,q.y+1.8,4.5,0,7);g.fill();g.strokeStyle=q.c;g.lineWidth=3;g.beginPath();g.arc(q.x,q.y,3.2,0,7);g.stroke();g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=.8;g.beginPath();g.arc(q.x,q.y,4,3.4,5);g.stroke();}
  for(const q of V.case){if(q.x>W+30||q.x+q.w<-30||q.y>V.H+30||q.y+q.h<-30)continue;rt(q.x+5,q.y+6,q.w,q.h,O,1);rt(q.x,q.y,q.w,q.h,zMxS(q.c,.12),1.5);rt(q.x+3,q.y+3,q.w-6,q.h-6,zMxS(q.c,-.16),1);g.fillStyle='rgba(40,16,20,.16)';g.fillRect(q.x+3,q.y+3,q.w-6,2.4);g.fillRect(q.x+3,q.y+3,2.4,q.h-6);}
  for(const q of V.tin){g.fillStyle=O;g.beginPath();g.arc(q.x+2,q.y+2.5,q.r,0,7);g.fill();g.fillStyle='#2b2f36';g.beginPath();g.arc(q.x,q.y,q.r,0,7);g.fill();g.fillStyle='#565c66';g.beginPath();g.arc(q.x-.7,q.y-.8,q.r*.5,0,7);g.fill();}
  for(const q of V.auto){rt(q.x-6+2,q.y-11+3,12,22,O,4);rt(q.x-6,q.y-11,12,22,q.c,4);rt(q.x-4.6,q.y-5,9.2,4.4,'#22384f',1.5);rt(q.x-4.4,q.y+5,8.8,3,'#22384f',1.2);}
  for(const q of V.tende){rt(q.x+4,q.y+5,q.w,q.h,O,1);g.save();g.beginPath();g.roundRect(q.x,q.y,q.w,q.h,2);g.clip();for(let i=0;i<6;i++){g.fillStyle=i%2?q.b:q.a;g.fillRect(q.x,q.y+i*q.h/6,q.w,q.h/6+.4);}g.fillStyle='rgba(40,16,20,.16)';g.fillRect(q.x+q.w/2,q.y,q.w/2,q.h);g.restore();}
  for(const q of V.aga){for(let k=0;k<2;k++)for(let i=0;i<9;i++){const a=i*.698+k*.35,r=q.r*(k?.72:1);g.fillStyle=k?'#6fa58c':'#4d8570';g.beginPath();g.moveTo(q.x+Math.cos(a)*r,q.y+Math.sin(a)*r);g.lineTo(q.x+Math.cos(a+1.57)*1.6,q.y+Math.sin(a+1.57)*1.6);g.lineTo(q.x-Math.cos(a+1.57)*1.6,q.y-Math.sin(a+1.57)*1.6);g.fill();}}
  const AL=[['#4c7a3e','#5d8c48','#74a257'],['#74539f','#8c6bb8','#a88bd0'],['#b83268','#d0487e','#e4709b']];
  for(const q of V.alb){if(q.x>W+30||q.x<-30||q.y>V.H+30||q.y<-30)continue;g.fillStyle=O;g.beginPath();g.arc(q.x+q.r*.3,q.y+q.r*.34,q.r,0,7);g.fill();for(let k=0;k<3;k++){g.fillStyle=AL[q.c][k];const r=q.r*(1-k*.27);g.beginPath();for(let i=0;i<9;i++){const a=i*.698+k;g.moveTo(q.x,q.y);g.arc(q.x-k*q.r*.12+Math.cos(a)*r*.68,q.y-k*q.r*.14+Math.sin(a)*r*.68,r*.36,0,7);}g.arc(q.x-k*q.r*.12,q.y-k*q.r*.14,r*.75,0,7);g.fill();}}
  const HA=['#2b2320','#3a2a20','#1c1a22'];for(const q of V.gente){g.fillStyle='rgba(58,24,20,.25)';g.beginPath();g.arc(q.x+1.2,q.y+1.4,2.6,0,7);g.fill();g.fillStyle=q.c;g.beginPath();g.ellipse(q.x,q.y,2.1,2.8,0,0,7);g.fill();g.fillStyle=R()<.22?'#ecd9a4':HA[R()*3|0];g.beginPath();g.arc(q.x,q.y,g.fillStyle==='#ecd9a4'?2.3:1.5,0,7);g.fill();}
  // festoni di carta ritagliata da una casa all'altra
  const FC=[ZMXC.ros,ZMXC.gia,ZMXC.tur,ZMXC.aran,ZMXC.vio,ZMXC.lim];for(const [x0,y0,x1,y1] of V.fili){const n=Math.max(4,Math.round(Math.hypot(x1-x0,y1-y0)/8.5)),a=Math.atan2(y1-y0,x1-x0);for(let s=0;s<2;s++){g.strokeStyle=s?'rgba(255,250,236,.8)':O;g.lineWidth=.8;const o=s?0:6;g.beginPath();g.moveTo(x0+o,y0+o);g.lineTo(x1+o,y1+o);g.stroke();for(let i=0;i<n;i++){const u=(i+.5)/n,x=x0+(x1-x0)*u+o,y=y0+(y1-y0)*u+o;g.save();g.translate(x,y);g.rotate(a);g.fillStyle=s?FC[i%6]:O;g.beginPath();g.moveTo(-3.3,0);g.lineTo(3.3,0);g.lineTo(3.3,4.6);g.lineTo(1.7,3.6);g.lineTo(0,5);g.lineTo(-1.7,3.6);g.lineTo(-3.3,4.6);g.fill();if(s){g.fillStyle='rgba(255,255,255,.55)';g.fillRect(-.8,1.3,1.6,1.4);}g.restore();}}}
  // porta
  g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=.8;g.beginPath();for(let x=-po;x<=po+.1;x+=po/5){g.moveTo(mxx+x,T);g.lineTo(mxx+x,T-8);}for(let y=2;y<9;y+=3){g.moveTo(mxx-po,T-y);g.lineTo(mxx+po,T-y);}g.stroke();g.strokeStyle='#fff';g.lineWidth=2.2;g.beginPath();g.moveTo(mxx-po,T);g.lineTo(mxx+po,T);g.stroke();}
function zMxDraw(g,W,H,wx_){const V=zMxVille(W,H);zMxTerra(g,V);zMxSopra(g,V);if(typeof zMeteo==='function')zMeteo(g,W,H,wx_,0);
  const l=g.createLinearGradient(0,0,0,96);l.addColorStop(0,'rgba(66,24,34,.42)');l.addColorStop(1,'rgba(66,24,34,0)');g.fillStyle=l;g.fillRect(0,0,W,96);
  const q=g.createLinearGradient(0,H-160,0,H-96);q.addColorStop(0,'rgba(74,26,44,0)');q.addColorStop(1,'rgba(74,26,44,.95)');g.fillStyle=q;g.fillRect(0,H-160,W,160);}
