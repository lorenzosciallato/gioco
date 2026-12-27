// ================= ANNI 80 · solo per la stagione 1982-83: luce da pellicola sul campo e classifica sulla carta rosa =================
const z82=()=>!!CAR&&CAR.sfl==='mln1983';
// quattro luci da film: tramonto, tramonto spento, sera di pioggia coi fari, pomeriggio di neve
const zLuce82=w=>w==='neve'?3:w==='pioggia'||w==='fango'?2:w==='nuvoloso'?1:0;
const zLin=(g,a,S)=>{const l=g.createLinearGradient(...a);S.forEach(([p,c])=>l.addColorStop(p,c));return l;},zRag=(g,x,y,r,S)=>{const l=g.createRadialGradient(x,y,0,x,y,r);S.forEach(([p,c])=>l.addColorStop(p,c));return l;};
// si dipinge una volta sul prato, poi non costa niente
function zSole82(g,w,h){const q=zLuce82(WEATHER),F=(op,a,f)=>{g.globalCompositeOperation=op;g.globalAlpha=a;g.fillStyle=f;g.fillRect(0,0,w,h);};g.save();g.setLineDash([]);
  if(q<2){F('multiply',.85,q?'#ecc9ae':'#f4cf95');F('soft-light',q?.45:.75,zLin(g,[w,0,0,h*.55],[[0,'rgba(255,150,50,1)'],[.5,'rgba(255,190,110,.7)'],[1,'rgba(60,40,110,.8)']]));
    if(!q){g.globalCompositeOperation='multiply';g.globalAlpha=.62;g.filter='blur('+Math.round(w*.006)+'px)';g.fillStyle='#6d6f9c';   // l'ombra lunga della tribuna, coi piloni
      for(const y0 of [-.02,.5]){g.beginPath();g.moveTo(-w*.05,h*y0);g.lineTo(w*.36,h*y0);g.lineTo(w*.58,h*(y0+.5));g.lineTo(-w*.05,h*(y0+.5));g.fill();for(const k of [.07,.2,.33]){g.beginPath();g.moveTo(w*(.38+k*.4),h*(y0+k));g.lineTo(w*(.5+k*.4),h*(y0+k+.035));g.lineTo(w*(.5+k*.4),h*(y0+k+.05));g.lineTo(w*(.38+k*.4),h*(y0+k+.045));g.fill();}}g.filter='none';}
    else F('multiply',.35,'#b9a6c4');}
  else if(q===2){F('multiply',.9,'#8794c4');F('soft-light',.6,zLin(g,[0,0,w,h*.5],[[0,'rgba(40,190,210,.9)'],[.5,'rgba(70,60,160,.7)'],[1,'rgba(230,70,150,.8)']]));
    g.save();g.scale(1,2.1);for(const [x,y,c] of [[.2,.1,'255,226,170'],[.82,.17,'150,220,255'],[.3,.36,'255,150,190'],[.78,.44,'255,226,170'],[.24,.44,'150,220,255']]){g.globalCompositeOperation='screen';g.globalAlpha=1;g.fillStyle=zRag(g,w*x,h*y/1,w*.3,[[0,'rgba('+c+',.36)'],[.4,'rgba('+c+',.14)'],[1,'rgba('+c+',0)']]);g.fillRect(0,0,w,h);}g.restore();}
  else{F('multiply',.85,zLin(g,[w,0,0,h*.6],[[0,'#f3d3d0'],[.45,'#c9c8ec'],[1,'#a9b4e2']]));for(const [x,y] of [[.9,.08],[.9,.62],[.1,.35]])F('soft-light',.8,zRag(g,w*x,h*y,w*.6,[[0,'rgba(255,190,110,.95)'],[.5,'rgba(255,170,110,.35)'],[1,'rgba(255,170,110,0)']]));}
  g.restore();}
// e una volta sul cielo dietro al pallone
function zCielo82(){if(!z82()||!strikeBG||strikeBG.z82)return;strikeBG.z82=1;const g=strikeBG.getContext('2d'),w=strikeBG.width,h=strikeBG.height,y=Math.round(h*(STRIKE_GY||H*.763)/H),q=zLuce82(WEATHER);g.save();g.setTransform(1,0,0,1,0,0);g.beginPath();g.rect(0,0,w,y);g.clip();
  g.globalCompositeOperation='multiply';g.fillStyle=zLin(g,[0,0,0,y],[[[0,'#c58aa6'],[.55,'#ffb070'],[1,'#f0b27c']],[[0,'#b79ab8'],[.55,'#edbfae'],[1,'#d9b09c']],[[0,'#4a5490'],[.5,'#7a6aa8'],[.78,'#c98aa8'],[1,'#7f7296']],[[0,'#8d97cf'],[.55,'#d3bfe0'],[1,'#e6c4c2']]][q]);g.fillRect(0,0,w,y);
  g.globalCompositeOperation='screen';if(!q){g.fillStyle=zRag(g,w*.8,y*.6,w*.95,[[0,'rgba(255,226,160,.95)'],[.07,'rgba(255,206,120,.8)'],[.3,'rgba(255,140,60,.38)'],[1,'rgba(255,90,60,0)']]);g.fillRect(0,0,w,y);}
  else if(q>1)for(const [x,k] of [[.12,.5],[.88,.46]]){const c=q===2?'214,232,255':'255,222,170';g.fillStyle=zRag(g,w*x,y*k,w*.6,[[0,'rgba('+c+',1)'],[.035,'rgba('+c+',.9)'],[.1,'rgba('+c+',.42)'],[.4,'rgba('+c+',.13)'],[1,'rgba('+c+',0)']]);g.fillRect(0,0,w,y);}
  g.restore();}
let ZGR82='';
function zGrana82(){if(!ZGR82){const c=document.createElement('canvas');c.width=c.height=180;const g=c.getContext('2d'),I=g.createImageData(180,180),p=I.data;for(let i=0;i<p.length;i+=4){const v=Math.random(),k=v>.5?255:0;p[i]=k;p[i+1]=k*.94;p[i+2]=k*.82;p[i+3]=Math.pow(Math.abs(v-.5)*2,2.2)*34;}g.putImageData(I,0,0);ZGR82=c.toDataURL();}return ZGR82;}
function zPellicola(on){let t=document.getElementById('zTv');if(!on){if(t&&t.className)t.remove();return;}if(!t){t=document.createElement('div');t.id='zTv';t.className='a82';t.innerHTML='<i style="background-image:url('+zGrana82()+')"></i><u></u>';}
  t.className='a82 l'+zLuce82(on===2?(ZSTA&&ZSTA[3]):WEATHER);if(on===2){if(zst.nextSibling!==t)zst.after(t);}else if(t.nextSibling!==zst)stage.insertBefore(t,zst);}
// ---- la classifica come sulla carta rosa di quegli anni
const zGzD=t=>{const d=new Date(t);return d.getDate()+' '+MESI[d.getMonth()]+' '+d.getFullYear();};
function zGzPag(C,t){const me=C.club,mio=f=>f.games.find(g=>g.h===me||g.a===me),ul=C.round?C.fx[C.round-1]:null,pr=C.fx[C.round],due=L=>{const n=Math.ceil(L.length/2);return '<div class="g2"><div>'+L.slice(0,n).join('')+'</div><div>'+L.slice(n).join('')+'</div></div>';};
  const u=ul||pr,m=mio(u),ner='<div class="gn"><b>'+m.h+'-'+m.a+'</b>'+(m.hg==null?'':'<strong>'+m.hg+'-'+m.ag+'</strong>')+'</div>';
  let h='';if(t===0){const T=carTableRows(),r=(x,i)=>'<div class="rg '+(x.name===me?'me':'')+'"><i>'+(i+1)+'</i><b>'+x.name+'</b><strong>'+x.pt+'</strong><s>'+x.v+'</s><s>'+x.n+'</s><s>'+x.p+'</s></div>',te='<div class="rg gh"><i></i><b></b><strong>P</strong><s>V</s><s>N</s><s>P</s></div>',n=Math.ceil(T.length/2);h='<div class="g2"><div>'+te+T.slice(0,n).map(r).join('')+'</div><div>'+te+T.slice(n).map((x,i)=>r(x,i+n)).join('')+'</div></div>';}
  else if(t===1){const R=(f,k)=>'<div><h4>'+k+'</h4><h5>'+zGzD(f.date)+'</h5>'+f.games.map(g=>'<div class="rg '+(g.h===me||g.a===me?'me':'')+'"><b>'+g.h+'-'+g.a+'</b><strong>'+(g.hg==null?'':g.hg+'-'+g.ag)+'</strong></div>').join('')+'</div>';h='<div class="g2">'+(ul?R(ul,'Risultati'):'')+(pr?R(pr,ul?'Prossimo turno':'Prima giornata'):'')+'</div>';}
  else h='<div class="gc">'+due(C.fx.map((f,i)=>{const g=mio(f),q=g.h===me,d=new Date(f.date);return '<div class="rg '+(i===C.round?'me':'')+'"><i>'+d.getDate()+'/'+(d.getMonth()+1)+'</i><b>'+(q?g.a:'a '+g.h)+'</b><strong>'+(g.hg==null?'':(q?g.hg+'-'+g.ag:g.ag+'-'+g.hg))+'</strong></div>';}))+'</div>';
  return '<div class="zgz"><div class="gt">'+ner+'<span>'+zGzD(u.date)+'</span></div><h3>'+['Classifica','Giornata '+(ul?C.round:1),'Calendario'][t]+'</h3>'+h+'</div>';}
function zGzFit(){const e=UI.querySelector('.zgz');if(!e)return;e.style.zoom='';const b=e.closest('.zbd')||e.parentElement,H=b.clientHeight;if(H>80&&e.offsetHeight>H)e.style.zoom=Math.max(.6,(H-1)/e.offsetHeight).toFixed(3);}
// lo stadio dietro ai menu e alla telecronaca: stessa luce, dipinta una volta sola
function zStadio82(g,W,H,w){const q=zLuce82(w),F=(op,a,f)=>{g.globalCompositeOperation=op;g.globalAlpha=a;g.fillStyle=f;g.fillRect(0,0,W,H);};g.save();
  F('multiply',.88,zLin(g,[W,0,0,H],[[[0,'#ffc27c'],[.45,'#f0b98e'],[1,'#8a78a8']],[[0,'#efc3b0'],[1,'#a592b4']],[[0,'#8d86c8'],[.5,'#6f7cba'],[1,'#4c5a96']],[[0,'#efd0d2'],[.5,'#c4c6ea'],[1,'#98a5da']]][q]));
  if(!q){g.globalCompositeOperation='multiply';g.globalAlpha=.5;g.filter='blur('+Math.round(W*.02)+'px)';g.fillStyle='#5c5a92';g.beginPath();g.moveTo(-W*.1,-H*.05);g.lineTo(W*.2,-H*.05);g.lineTo(W*.92,H*1.05);g.lineTo(-W*.1,H*1.05);g.fill();g.filter='none';}
  if(q<2)F('screen',q?.5:1,zRag(g,W*.98,H*.06,W*1.05,[[0,'rgba(255,196,110,.62)'],[.35,'rgba(255,128,60,.26)'],[1,'rgba(255,90,60,0)']]));
  else for(const x of [.02,.98])F('screen',1,zRag(g,W*x,H*.05,W*.95,q===2?[[0,'rgba(210,230,255,.6)'],[.3,'rgba(120,150,255,.22)'],[1,'rgba(200,80,180,0)']]:[[0,'rgba(255,220,160,.6)'],[.4,'rgba(255,190,140,.2)'],[1,'rgba(255,190,140,0)']]));
  if(q===2)for(const [x,y,c] of [[.3,.45,'255,214,150'],[.72,.62,'255,120,180'],[.6,.3,'140,215,255']]){g.save();g.translate(W*x,H*y);g.scale(.45,1.6);g.globalCompositeOperation='screen';g.globalAlpha=.8;g.fillStyle=zRag(g,0,0,W*.34,[[0,'rgba('+c+',.3)'],[1,'rgba('+c+',0)']]);g.fillRect(-W,-W,2*W,2*W);g.restore();}
  g.restore();}
// i numeri a lampadine dei tabelloni di allora
const ZLAM={0:'0e11131519110e',1:'040c040404040e',2:'0e11010204081f',3:'1f02040201110e',4:'02060a121f0202',5:'1f101e0101110e',6:'0608101e11110e',7:'1f010204080808',8:'0e11110e11110e',9:'0e11110f01020c','-':'00000007000000',G:'0e11101711110f',O:'0e11111111110e',L:'1010101010101f','!':'01010101010001'},ZLAW={'-':3,'!':1};
function zLampade(t,w,y,col,k){const C=[...t].filter(c=>c!==' '),n=C.reduce((a,c)=>a+(ZLAW[c]||5)+1,-1),s=Math.min(w/n,w/15),x0=-n*s/2+s/2,Y=y-3*s;let x=x0;ctx.save();
  const sp=new Path2D(),ac=new Path2D(),al=new Path2D(),m=Math.max(n,15),X0=-m*s/2+s/2,P=(p,a,b,r)=>{p.moveTo(a+r,b);p.arc(a,b,r,0,7);};for(let i=0;i<m;i++)for(let j=-1;j<8;j++)P(sp,X0+i*s,Y+j*s,s*.27);
  for(const c of C){const W_=ZLAW[c]||5,h=ZLAM[c];for(let j=0;j<7;j++){const v=parseInt(h.substr(j*2,2),16);for(let i=0;i<W_;i++)if(v>>(W_-1-i)&1&&hash2(i*7+j*3+Math.round(x),j*13+5)<=k){P(ac,x+i*s,Y+j*s,s*.42);P(al,x+i*s,Y+j*s,s*.95);}}x+=(W_+1)*s;}
  ctx.fillStyle='rgba(255,236,205,.1)';ctx.fill(sp);ctx.fillStyle=col;ctx.globalAlpha=.2;ctx.fill(al);ctx.globalAlpha=1;ctx.fill(ac);ctx.restore();}
