# ===== PIU' LEGGERO: il campo si dipinge piu' in fretta e a pezzetti, cosi' il telefono non resta mai bloccato =====
# rumore letto riga per riga: stesso identico risultato, un quarto del lavoro
r("let GF=null;\nfunction makeFields","""function rigaN(N,gw,gh,U){const G=N.G,n=U.length,ix=new Int32Array(n),sx=new Float64Array(n),ro=new Float64Array(gw+1);for(let i=0;i<n;i++){const u=Math.max(0,Math.min(gw-.001,U[i])),x=Math.floor(u),f=u-x;ix[i]=x;sx[i]=f*f*(3-2*f);}
  return {v(v){v=Math.max(0,Math.min(gh-.001,v));const y=Math.floor(v),f=v-y,s=f*f*(3-2*f),a=y*(gw+1),b=a+gw+1;for(let i=0;i<=gw;i++)ro[i]=G[a+i]+(G[b+i]-G[a+i])*s;},x(i){const k=ix[i],a=ro[k];return a+(ro[k+1]-a)*sx[i];}};}
let GF=null;
function makeFields""")
fz('valueNoise',("return (u,v)=>{","const N_=(u,v)=>{",1),("(a-b-c+d)*sx*sy;};}","(a-b-c+d)*sx*sy;};N_.G=G;return N_;}",1))
fz('buildPitchTex',("function buildPitchTex(){","function buildPitchTex(){for(const _ of buildPitchTexG());}\nfunction*buildPitchTexG(){",1))
_i=b.index('function*buildPitchTexG(){');_j=b.index('\nfunction buildWeatherMap(){',_i);_q=b[_i:_j]
def _s(a,c):
    global _q
    if _q.count(a)!=1:raise SystemExit('NON TORNA campo (%d): %s'%(_q.count(a),a[:90]))
    _q=_q.replace(a,c)
_s("  for(let y=0;y<h;y++){const wy_=y/R+Y0;\n","""  yield;const Ux=new Float64Array(w).map((_,x)=>(x/R+X0+M)/(PW+2*M)),r1=rigaN(N1,10,14,Ux.map(u=>u*10)),r2=rigaN(N2,34,46,Ux.map(u=>u*34)),r3=rigaN(N3,120,160,Ux.map(u=>u*120)),r5=rigaN(NS,30,300,Ux.map(u=>u*30));
  const ex=k=>new Float64Array(w).map((_,x)=>Math.exp(-((x/R+X0-GX)**2)/k)),E7=ex(70),E11=ex(110),E22=ex(220).map(v=>v*.35);
  for(let y=0;y<h;y++){const wy_=y/R+Y0,vy=(wy_+M)/(PL+2*M);if(y%24===23)yield;r1.v(vy*14);r2.v(vy*46);r3.v(vy*160);r5.v(vy*300);const ea=Math.exp(-((wy_-5)**2)/40),eb=Math.exp(-((wy_-PL+5)**2)/40),ec=Math.exp(-((wy_-HALF)**2)/70),em=Math.max(ea,eb);
""")
_s("const n1=N1(u*10,v*14),n2=N2(u*34,v*46),n3=0.5*N3(u*120,v*160)+","const n1=r1.x(x),n2=r2.x(x),n3=0.5*r3.x(x)+")
_s("ns=NS(u*30,v*300)","ns=r5.x(x)")
_s("const busy=busyAt(wx_,wy_)*wearK","const bz=Math.max(E7[x]*em,E11[x]*ec,E22[x]),busy=bz*wearK")
_s("const bz=busyAt(wx_,wy_),clr=","const clr=")
b=b[:_i]+_q+b[_j:]
# la copia grande: ogni passaggio in un momento suo, i colori letti a strisce
fz('buildPitchCache',("function buildPitchCache(){","function buildPitchCache(){for(const _ of buildPitchCacheG());}\nfunction*buildPitchCacheG(){",1))
_i=b.index('function*buildPitchCacheG(){');_j=b.index('\n// copia del campo',_i);_q=b[_i:_j]
_s("  if(!GRAINPAT)buildGrain();\n","  yield;if(!GRAINPAT)buildGrain();\n")
_s("  // righe del campo, disegnate una volta\n","  yield;\n")
_s("  zBoDipingi(g,T,k);\n","  yield;zBoDipingi(g,T,k);yield;\n")
_s("const data=g.getImageData(0,0,c.width,c.height).data;","yield;const data=new Uint8ClampedArray(c.width*c.height*4);for(let y=0,q=Math.ceil(c.height/8);y<c.height;y+=q){const n=Math.min(q,c.height-y);data.set(g.getImageData(0,y,c.width,n).data,y*c.width*4);yield;}")
b=b[:_i]+_q+b[_j:]
# la mappa del meteo serve solo se il campo non si e' potuto dipingere
fz('buildWeatherMap',("WXMAP=null;if(WEATHER==='sereno')return;\n","WXMAP=null;}\nfunction zMeteoRiserva(){if(WEATHER==='sereno'||WXMAP)return;\n",1))
r("  if(WXMAP&&!tex){const D=WXMAP;","  if(!tex)try{zMeteoRiserva();}catch(e){}if(WXMAP&&!tex){const D=WXMAP;")
# lavora 12 millesimi, respira, riparte
r("let PITCHTEX=null,GRAINPAT=null,PITCHCACHE=null;","""let PITCHTEX=null,GRAINPAT=null,PITCHCACHE=null;
const zRespira=()=>new Promise(k=>setTimeout(k,0));
async function zPezzi(G){let t=performance.now();while(!G.next().done)if(performance.now()-t>12){await zRespira();t=performance.now();}}
async function zCampoPiano(){try{await zPezzi(buildPitchTexG());await zRespira();await zPezzi(buildPitchCacheG());}catch(e){}await zRespira();}""")
# i sipari aspettano che il campo sia pronto
_a="try{fn();}catch(e){showErr('partita',e);}zHubSync();"
if b.count(_a)!=3:raise SystemExit('sipari: %d'%b.count(_a))
_c2="let r_=null;try{r_=fn();}catch(e){showErr('partita',e);}if(r_&&r_.then)try{await r_;}catch(e){showErr('partita',e);}zHubSync();"
b=b.replace("requestAnimationFrame(()=>requestAnimationFrame(()=>{"+_a,"requestAnimationFrame(()=>requestAnimationFrame(async()=>{"+_c2)
if b.count(_c2)!=3:raise SystemExit('sipari non cambiati')
fz('cpEntra',("()=>{applyGear();carApplySkills();hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}try{buildStrikeBG();}catch(e){}","async()=>{applyGear();carApplySkills();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}await zCampoPiano();hideUI();try{buildStrikeBG();}catch(e){}await zRespira();",1))
# dall'apertura al menu: gli strati del paesaggio si dipingono prima, uno alla volta e gia' nella posa di partenza (invisibili), cosi' quando la telecamera si alza sono pronti
r("if(CM){ZLY=zStrati(ZSCENE);ZLY.style.visibility='hidden';zst.insertBefore(ZLY,zLg);","""if(CM){ZLY=zStrati(ZSCENE);ZLY.style.transform='scale(1.5)';[...ZLY.children].forEach((d,i)=>{d.style.transform='translateY(-'+[3,14,25,36,47,69][i]+'%)';d.style.opacity='0';setTimeout(()=>{if(d.style.opacity==='0')d.style.opacity='.004';},bt(9.3)+i*75);});zst.insertBefore(ZLY,zLg);""")
r("const Y=ZLY,V=[3,14,25,36,47,69];Y.style.visibility='';let fin=null;","const Y=ZLY,V=[3,14,25,36,47,69];for(const d of Y.children)d.style.opacity='';let fin=null;")
# le coppe spente della bacheca: una alla volta, col respiro in mezzo se nessuno le sta aspettando
_i=b.index("async function zTrSpenti(){");_j=b.index("\n",_i)
b=b[:_i]+"""async function zTrSpenti(){if(ZTRB)return ZTRB;const R={};for(const k of ['coppa','coppa1','coppa2','coppa3','premio','platino']){if(!ZBA.aperta)await new Promise(ok=>(window.requestIdleCallback||setTimeout)(ok,{timeout:400}));await new Promise(ok=>{const im=new Image();im.src=ZIC[k];(im.decode?im.decode():new Promise(y=>{im.onload=im.onerror=y;})).catch(()=>{}).then(()=>{try{const c=document.createElement('canvas');c.width=c.height=230;const g=c.getContext('2d');g.drawImage(im,0,0,230,230);g.globalCompositeOperation='saturation';g.fillStyle='#000';g.fillRect(0,0,230,230);g.globalCompositeOperation='multiply';g.fillStyle='#7c8f84';g.fillRect(0,0,230,230);g.globalCompositeOperation='destination-in';g.drawImage(im,0,0,230,230);c.toBlob(B=>{R[k]=B?URL.createObjectURL(B):ZIC[k];ok();},'image/webp',.9);}catch(e){R[k]=ZIC[k];ok();}});});}return ZTRB=ZTRB||R;}"""+b[_j:]
