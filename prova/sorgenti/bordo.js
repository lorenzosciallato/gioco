// ================= BORDO CAMPO: tutto quello che sta intorno al rettangolo di gioco =================
// Si dipinge UNA volta dentro l'immagine pronta del campo (zBoDipingi, chiamata da buildPitchCache prima delle luci d'epoca),
// quindi durante l'azione non costa niente. Solo poche cose piccole si muovono a ogni fotogramma (zBoVivo): bandierine,
// gatto, galline, panni, cartelloni luminosi e girevoli, lampi dei fotografi, fumo, irrigatore, cerchi nelle pozze.
// Ogni campo ha il suo seme (nome della squadra di casa): stesso campo, stesso bordo, sempre.
const ZBO={vivi:[],ok:0,ms:0,chi:'',zaireLati:1};
const zBoH=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619);}return h>>>0;};
const zBoRgb=c=>{if(c[0]!=='#'){const m=c.match(/[\d.]+/g)||[0,0,0];return [+m[0],+m[1],+m[2]];}if(c.length<6)c='#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3];const n=parseInt(c.slice(1,7),16);return [n>>16&255,n>>8&255,n&255];};
const zBoMix=(a,b,t)=>{const p=zBoRgb(a),q=zBoRgb(b);return 'rgb('+p.map((v,i)=>Math.round(v+(q[i]-v)*t)).join(',')+')';};
const zBoGr=c=>{const p=zBoRgb(c),l=Math.round(.3*p[0]+.59*p[1]+.11*p[2]);return 'rgb('+l+','+l+','+l+')';};
const ZBOF={B:"700 %px 'Barlow Condensed',sans-serif",A:"400 %px Anton,'Barlow Condensed',sans-serif",L:"800 %px 'League Spartan','Barlow Condensed',sans-serif",O:"700 %px 'Old Standard TT',Georgia,serif",F:"400 %px Federo,Georgia,serif"};
// ---- i nomi sui cartelloni: [scritta, fondo, colore, carattere]. Tutti inventati, dentro all'universo di Serie Z.
const ZBON={
 // botteghe di paese, dipinte a mano (Terza, Seconda, Prima)
 paese:[['BAR TRE TAZZE','#7a2e22','#f3e6c4','B'],['FORNO MOLLICA','#e9dcb8','#6b3a1e','B'],['FERRAMENTA BULLONI','#2f4a5c','#f0e7cf','B'],['PIZZERIA BORDO ALTO','#a3412a','#f7ecd0','B'],['AUTOLAVAGGIO SCHIUMA','#dfe9e6','#2a5f7a','B'],['GOMMISTA BATTISTRADA','#2b2b2b','#e9c64a','B'],['AGRARIA SPIGA','#3f6238','#f1e3a6','B'],['CASEIFICIO BUCHI','#efd67a','#5a3d14','B'],
  ['TRATTORIA DA NANDO','#f1e6c8','#8a2f22','O'],['GELATERIA PISTACCHI','#cfe0b4','#3f5a2a','B'],['BARBIERE BASETTA','#f4efe2','#27384a','O'],['ELETTRAUTO SCINTILLA','#27384a','#f2cf4f','B'],['MACELLERIA COTENNA','#8c2b2b','#f4e8d2','B'],['MOBILI TARLO','#6e4a2a','#f0deb2','O'],['MERCERIA BOTTONE','#e8d3cf','#7a3550','B'],['EDILIZIA CAZZUOLA','#c9c2b0','#5a3a22','B'],
  ['AUTOSCUOLA FRIZIONE','#f2efe4','#2f5a8a','B'],['OTTICA TALPA','#3a3a44','#e9e4d2','B'],['PESCHERIA LISCA','#cfe2e6','#1f5a6b','B'],['CANTINA TAPPO','#5a2238','#efdcb0','O'],['ONORANZE TRIPLICE FISCHIO','#22262b','#d9d2bf','O'],['IDRAULICA GOCCIA','#e6eef0','#2a6a8c','B']],
 // ditte della zona (Promozione, Eccellenza, Serie D)
 zona:[['PALESTRA SGAMBETTI','#22313f','#f0c531','A'],['FERRI ATTREZZI','#d15f3a','#f7f3e3','A'],['STUDIO LUPI','#f4efe2','#2b3440','O'],['TULLIO SPORT','#1f6a45','#f7f3e3','A'],['MATERASSI PISOLO','#dfe6f2','#2f4a8a','B'],['INFISSI SPIFFERO','#f2f0e8','#3a6a5a','B'],['TRASPORTI LUMACA','#e9c64a','#2b2b2b','A'],['CALZATURE TOMAIA','#6b2f24','#f3e6c4','L'],
  ['CUCINE FORNELLO','#f7f3e3','#b8442a','L'],['RADIO FUORIGIOCO','#2f66b8','#f7f3e3','A'],['ACQUA FONTE SECCA','#cfe6ee','#1f5f86','B'],['CERAMICHE COCCIO','#b8623a','#f7ecd0','B'],['VIVAI RADICE','#2f5a34','#e9e2b8','B'],['SALUMI NORCINO','#7a2a2a','#f1e3c2','O'],['BAR TRE TAZZE','#7a2e22','#f3e6c4','B'],['FORNO MOLLICA','#e9dcb8','#6b3a1e','L']],
 // marche nazionali (Serie C, Serie B)
 nazione:[['BANCA SALVADANAIO','#f7f3e3','#1f4a7a','L'],['BIRRA TRAVERSA','#1f5a3a','#f0c531','A'],['CAFFÈ SVEGLIA','#3a2418','#f3d9a4','A'],['AMARO DEL MISTER','#5a1f24','#e9c98a','O'],['BISCOTTI INZUPPO','#f0d27a','#6b3a1e','L'],['CORRIERE LAMPO','#f0c531','#22252c','A'],['ASSICURAZIONI PARACADUTE','#2f66b8','#f7f3e3','B'],['PASTA AL DENTE','#f7f3e3','#b8442a','L'],
  ['BENZINA PIENO','#d15f3a','#f7f3e3','A'],['TELEFONI PRONTO','#22252c','#7fe08a','L'],['AEROLENTO','#dfe9f2','#2a4a7a','L'],['MATERASSI PISOLO','#2f4a8a','#f7f3e3','L'],['ACQUA FONTE SECCA','#f7f3e3','#1f5f86','L'],['BULLONI ACCIAI','#3a4250','#f7f3e3','A'],['MOLLICA PANE & CO.','#f3e6c4','#6b3a1e','L'],['RADIO FUORIGIOCO','#22252c','#f0c531','A']],
 // colossi assurdi (Serie A, cartelloni luminosi): le botteghe del paese sono cresciute insieme a te
 mondo:[['BULLONI GROUP','#0d1a2b','#f7f3e3','L'],['MOLLICA WORLDWIDE','#f7f3e3','#6b3a1e','L'],['TRE TAZZE COFFEE CO.','#3a1a12','#f3d9a4','A'],['SCHIUMA AEROSPACE','#0f3d5a','#bfe9f7','L'],['BATTISTRADA GLOBAL','#16181d','#f0c531','A'],['BUCHI HOLDING · PAGHI ANCHE QUELLI','#f0c531','#3a2a0a','L'],['LUNA RESORT','#1a1638','#f2e8c2','L'],['BANCA INTERGALATTICA','#0f3d25','#f7f3e3','L'],
  ['NUVOLA AIRWAYS','#e9f2f7','#2a5a8a','L'],['ROBOT & FIGLI','#d15f3a','#f7f3e3','A'],['MEGAGLOBAL','#f7f3e3','#16181d','A'],['GAZZOSA Z','#1f7d42','#f7f3e3','A'],['SPIGA BIOTECH','#2f5a34','#f1e3a6','L'],['IL BORDO SI MANGIA PER PRIMO','#a3412a','#f7ecd0','A']],
 // le epoche e i posti lontani
 vercelli:[['RISERIA CHICCO','#e9e2cf','#2b2b2b','O'],['CICLI RAGGIO','#2b2b2b','#e9e2cf','O'],['CAPPELLERIA TESA','#d9d2bf','#3a3a3a','O']],
 napoli:[['CAFFÈ TAZZULELLA','#e6e6e6','#1a1a1a','O'],['BRILLANTINA LUCIDO','#1f1f1f','#ededed','F'],['APERITIVO SOLE','#f2f2f2','#2b2b2b','F'],['RADIO ONDA','#3a3a3a','#f2f2f2','A'],['PASTA GOLFO','#dcdcdc','#222222','O'],['GAZZOSA SCUGNIZZO','#262626','#e9e9e9','A']],
 cagliari:[['MIRTO NURAGHE','#4a2440','#f1e3c2','F'],['SUGHERI TAPPO','#b8884a','#3a2412','A'],['PECORINO PASTORE','#f1e6c8','#5a3a1a','O'],['BIBITA MAESTRALE','#2f66b8','#f7f3e3','F'],['TORRONE TONARA BUONO','#f7f3e3','#7a2e22','F'],['LINEE DEL MARE','#dfe9f2','#1f4a7a','A']],
 ottanta:[['TV COLOR ANTENNA','#f7f3e3','#c23a2a','A'],['AMARO NEBBIA','#3a2a4a','#f0c531','F'],['PIUMINI PAFFUTO','#2f66b8','#f7f3e3','A'],['VIDEOCASSETTE NASTRO','#16181d','#f25a8a','A'],['CALCOLATORI BIT','#dfe6ee','#22313f','A'],['PANETTONE CUPOLA','#f0c531','#7a2e22','F'],['MOTORINI SCATTO','#d15f3a','#f7f3e3','A'],['BIRRA TRAVERSA','#1f5a3a','#f0c531','A'],['CAFFÈ SVEGLIA','#3a2418','#f3d9a4','A'],['STEREO BOOM','#22252c','#7fd6e0','A']],
 roma:[['CHINOTTO SETTE COLLI','#3a2418','#f0c531','A'],['SUPPLÌ AL TELEFONO','#f7f3e3','#b8442a','F'],['MOTORINI SCATTO','#d15f3a','#f7f3e3','A'],['AMARO DEL MISTER','#5a1f24','#e9c98a','O'],['TV COLOR ANTENNA','#f7f3e3','#c23a2a','A'],['GELATI CUPOLONE','#dfe9f2','#2a4a7a','F'],['BANCA SALVADANAIO','#f7f3e3','#1f4a7a','A'],['STEREO BOOM','#22252c','#7fd6e0','A'],['BENZINA PIENO','#f0c531','#22252c','A']],
 verona:[['PANDORO FIOCCO','#f7f3e3','#2f66b8','F'],['VINO BARDO','#5a2238','#efdcb0','O'],['GRAPPA SCALDA','#f0c531','#3a2412','A'],['PIUMINI PAFFUTO','#2f66b8','#f7f3e3','A'],['TV COLOR ANTENNA','#f7f3e3','#c23a2a','A'],['CAFFÈ SVEGLIA','#3a2418','#f3d9a4','A'],['STEREO BOOM','#22252c','#7fd6e0','A'],['RISO CHICCO','#e9e2cf','#2f5a34','F']],
 wembley:[['FOGGY LAGER','#1f3a2a','#f0c531','A'],['BRELLA UMBRELLAS','#f7f3e3','#22313f','L'],['TEA TIME BISCUITS','#7a2e22','#f3e6c4','L'],['CRISPY CHIPS','#f0c531','#22252c','A'],['PRONTO PHONES','#2f66b8','#f7f3e3','L'],['DOUBLE DECKER TOURS','#c23a2a','#f7f3e3','A'],['BENZINA PIENO','#f7f3e3','#d15f3a','A'],['AEROLENTO','#dfe9f2','#2a4a7a','L']],
 vicenza:[['TELEFONINI SQUILLO','#22252c','#7fe08a','L'],['MODEM FISCHIO 56K','#2f66b8','#f7f3e3','A'],['JEANS STRAPPO','#27384a','#f7f3e3','A'],['GRAPPA SCALDA','#f0c531','#3a2412','A'],['OREFICERIA CARATO','#f7f3e3','#8a6a1a','O'],['BACCALÀ MANTECATO BONO','#f3e6c4','#7a2e22','L'],['CD ROM GIRO','#3a2a4a','#f0c531','A'],['BIRRA TRAVERSA','#1f5a3a','#f0c531','A']],
 calais:[['BOULANGERIE CROÛTE','#f1e6c8','#6b3a1e','L'],['GARAGE DU PORT','#27384a','#f0c531','A'],['MOULES-FRITES CHEZ LULU','#2f66b8','#f7f3e3','L'],['FERRY LA MANCHE','#f7f3e3','#1f4a7a','A'],['DENTELLES FIL FIN','#e8d3cf','#7a3550','O'],['CAFÉ DES AMATEURS','#7a2e22','#f3e6c4','L']],
 inglese:[['FOGGY LAGER','#1f3a2a','#f0c531','A'],['BRELLA UMBRELLAS','#f7f3e3','#22313f','L'],['TEA TIME BISCUITS','#7a2e22','#f3e6c4','L'],['CRISPY CHIPS','#f0c531','#22252c','A'],['PRONTO PHONES','#2f66b8','#f7f3e3','L'],['PIE & MASH PALACE','#27384a','#f3e6c4','L'],['MEGAGLOBAL','#f7f3e3','#16181d','A'],['NUVOLA AIRWAYS','#e9f2f7','#2a5a8a','L'],['ROBOT & SONS','#d15f3a','#f7f3e3','A']],
 coffs:[['SURF SHOP WIPEOUT','#1f7a8a','#f7f3e3','A'],['MEAT PIE CORNER','#7a2e22','#f3e6c4','L'],['KOALA MOTORS','#3a3f47','#f0c531','A'],['BANANA SPLIT CAFE','#f0d24a','#3a2a0a','L'],['SUNSCREEN FIFTY','#f7f3e3','#d15f3a','A'],['COAST RADIO','#2f66b8','#f7f3e3','A']],
 martin:[['YERBA TERERÉ FRESCO','#1f5a3a','#f7f3e3','A'],['FERRETERÍA TORNILLO','#f0c531','#22252c','A'],['CHIPA CALIENTE','#f3e6c4','#a3412a','L'],['ASADO DON POLLO','#7a2e22','#f0c531','A'],['GASEOSA BURBUJA','#c23a2a','#f7f3e3','A'],['RADIO GOLAZO','#2f66b8','#f7f3e3','A'],['BANCO ALCANCÍA','#f7f3e3','#1f4a7a','L'],['HELADOS POLO SUR','#dfe9f2','#2a4a7a','L']]};
const ZBOU=['VECCHIA GUARDIA','BRIGATA BRISCOLA','FOSSA DEI GATTI','CLUB DEL BAR','SEMPRE CON TE','CURVA DEL FORNO'];   // striscioni dei tifosi
// quale sfida si sta giocando (stesso giro di zMondo, ma con tutte le sfide) e quale bordo le tocca
function zBoId(){try{if(TRIAL)return '';}catch(e){}const t=(f)=>{try{return f();}catch(e){return '';}};
  return t(()=>ZDR?(ZDR.Y.id||ZDR.id):'')||t(()=>ZSD?'zai1974':'')||t(()=>(!CAR||!CAR.cur)&&HOME===ZPK.c?'col1999':'')||t(()=>(!CAR||!CAR.cur)&&HOME===ZMK.p?'ctn2009':'')||t(()=>(!CAR||!CAR.cur)&&HOME===ZJK.a?'sma2001':'')||t(()=>!CAR&&HOME.name==='UDN'?'udn2013':'')||t(()=>(!CAR||!CAR.cur)&&ZRX&&HOME===ZRX.i?ZRX.id:'')||t(()=>CAR&&CAR.sfl||'')||'';}
const ZBOW={mln2005:'istanbul',ita2000:'amsterdam',ita1990:'napoli90',int2025:'monaco',lei2016:'leicester',jvn2007:'torino',udn2013:'udine',ctn2009:'palermo',int2002:'lazio',sma2001:'coffs',cds1997:'castel',crn2017:'crotone',cnf2018:'conifa',smr2030:'sanmarino',col1999:'martin',zai1974:'zaire'};
function zBoFont(f,px){return (ZBOF[f]||ZBOF.B).replace('%',px.toFixed(1));}
// scritta dentro a un ingombro w×h (in punti), centrata sull'origine: si stringe se non entra
function zBoScr(g,t,w,h,col,f,a){let px=h,m;g.font=zBoFont(f,px);m=g.measureText(t).width;let sx=w/m;if(sx<.6){px*=sx/.6;g.font=zBoFont(f,px);m=g.measureText(t).width;sx=w/m;}sx=Math.min(1,sx);g.save();g.scale(sx,1);g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle=col;if(a!=null)g.globalAlpha*=a;g.fillText(t,0,px*.36);g.restore();}

function zBoDipingi(g,T,k){try{zBoDipingi0(g,T,k);}catch(e){ZBO.ok=0;ZBO.vivi=[];for(let i=0;i<12;i++)g.restore();if(typeof showErr==='function')showErr('bordo',e);}
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.setLineDash([]);g.filter='none';}
function zBoDipingi0(g,T,k){
  const t0=performance.now();ZBO.vivi=[];ZBO.ok=0;
  let mondo='';const sfida=zBoId();try{mondo=(typeof ZSD!=='undefined'&&ZSD)?'zaire':String((typeof zFk==='function'?zFk():typeof zMondo==='function'?zMondo():'')||'').replace('_sole','');}catch(e){}
  if(!mondo&&ZBOW[sfida]&&(sfida!=='cds1997'&&sfida!=='crn2017'&&sfida!=='jvn2007'&&sfida!=='lei2016'||!(CAR&&CAR.cur&&CAR.cur.home===false)))mondo=ZBOW[sfida];   // nelle stagioni intere il posto vero è quello di casa
  let prova=0;try{prova=!!TRIAL;}catch(e){}
  const host=(!prova&&typeof LHOST!=='undefined'&&LHOST)||HOME||{},seme=zBoH((host.name||'serie z')+'|'+mondo)||7,R=zRnd(seme),vr=(seme>>>3)%3;
  const ri=(a,b)=>a+R()*(b-a),pk=a=>a[(R()*a.length)|0],lv=(typeof LV!=='undefined'&&LV[CATEGORIA]!=null)?LV[CATEGORIA]:4;
  const NV=WEATHER==='neve',WET=WEATHER==='pioggia'||WEATHER==='fango',BN=(()=>{try{return zBn();}catch(e){return 0;}})();
  const hex=c=>typeof c==='string'&&/^#[0-9a-f]{3,8}$/i.test(c)?c:'#8a8f96',c1=hex(host.shirt),c2=hex(host.shorts);
  const tn=c=>NV?zBoMix(c,'#eef0f3',.74):WET?zBoMix(c,'#263038',.2):c;          // i terreni cambiano col tempo
  const X0=T.X0,Y0=T.Y0,M=T.M,OMB='rgba(12,26,18,.24)';
  ZBO.chi=(mondo||CATEGORIA)+' · '+(host.name||'')+' · variante '+vr;
  g.save();g.setLineDash([]);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.lineCap='butt';g.lineJoin='miter';
  const base=()=>g.setTransform(k,0,0,k,-X0*k,-Y0*k);base();
  // ---------- anelli intorno al campo ----------
  const giro=(d,rc)=>{const r=Math.max(0,rc+d>0&&rc>0?rc+d:0),x=-d,y=-d,w=PW+2*d,h=PL+2*d;if(r<=0){g.rect(x,y,w,h);return;}g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();};
  const anello=(d1,d2,col,rc)=>{rc=rc||0;g.beginPath();giro(d2,rc);giro(d1,rc);g.fillStyle=col;g.fill('evenodd');};
  const riga=(d,rc,w,col)=>{g.beginPath();giro(d,rc||0);g.lineWidth=w;g.strokeStyle=col;g.stroke();};
  const macchie=(d1,d2,n,r0,r1,col)=>{for(let i=0;i<n;i++){const s=(R()*4)|0,u=R()*(s<2?PW:PL),v=ri(d1,d2),p=aMondo(s,u,v),r=ri(r0,r1);g.fillStyle=zRag(g,p[0],p[1],r,[[0,col],[1,col.replace(/[\d.]+\)$/,'0)')]]);g.fillRect(p[0]-r,p[1]-r,2*r,2*r);}};
  const pista=(d1,d2,col,rc,riga_,n)=>{anello(d1,d2,tn(col),rc);macchie(d1,d2,26,1.5,4,'rgba(255,240,220,.07)');macchie(d1,d2,26,1.5,4,'rgba(30,20,10,.08)');if(NV||!riga_)return;const nn=n||Math.floor((Math.min(d2,M)-d1)/1.22);for(let i=0;i<=nn;i++)riga(d1+.12+i*1.22,rc,.06,riga_);};
  // ---------- lati: 0 dietro la porta in alto, 1 in basso, 2 sinistra, 3 destra. u lungo la linea, v metri verso fuori ----------
  const aMondo=(s,u,v)=>s===0?[u,-v]:s===1?[PW-u,PL+v]:s===2?[-v,PL-u]:[PW+v,u];
  const ROT=[0,Math.PI,-Math.PI/2,Math.PI/2],SHV=[[.24,.17],[-.24,-.17],[-.17,.24],[.17,-.24]];
  let LS=0,SH=SHV[0],LL=PW;
  const lato=(s,fn)=>{g.save();if(s===1)g.translate(PW,PL);else if(s===2)g.translate(0,PL);else if(s===3)g.translate(PW,0);g.rotate(ROT[s]);LS=s;SH=SHV[s];LL=s<2?PW:PL;fn(LL);g.restore();};
  // disegno in metri del lato: y della tela = -v
  const rc=(u,v,w,h,c)=>{g.fillStyle=c;g.fillRect(u,-v-h,w,h);};
  const ln=(u1,v1,u2,v2,w,c)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(u1,-v1);g.lineTo(u2,-v2);g.stroke();};
  const ci=(u,v,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(u,-v,r,0,7);g.fill();};
  const el=(u,v,rx,ry,a,c)=>{g.fillStyle=c;g.beginPath();g.ellipse(u,-v,rx,ry,a||0,0,7);g.fill();};
  const rr=(u,v,w,h,r,c)=>{g.fillStyle=c;rrPathG(u,-v-h,w,h,r);g.fill();};
  const rrPathG=(x,y,w,h,r)=>{r=Math.min(r,w/2,h/2);g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();};
  const om=(alt,fn)=>{g.save();g.translate(SH[0]*alt,SH[1]*alt);fn(OMB);g.restore();};      // ombra corta, luce da in alto a sinistra
  const gira=(u,v,a,fn)=>{g.save();g.translate(u,-v);g.rotate(a);const s0=SH;const c=Math.cos(-a),s=Math.sin(-a);SH=[s0[0]*c-s0[1]*s,s0[0]*s+s0[1]*c];fn();SH=s0;g.restore();};   // dentro: origine nel punto, v cresce verso l'alto locale
  const vivo=(t,u,v,o)=>{const p=aMondo(LS,u,v);ZBO.vivi.push(Object.assign({t,x:p[0],y:p[1],a:ROT[LS]},o||{}));};
  const neve=(fn)=>{if(NV){g.save();fn('rgba(244,246,250,.86)');g.restore();}};
  // ---------- oggetti visti dall'alto ----------
  const P={
    albero:(u,v,r,col)=>{col=col||'#4f7a3c';g.save();g.translate(SH[0]*r*1.6,SH[1]*r*1.6);el(u,v,r*1.02,r*.96,0,'rgba(10,26,16,.28)');g.restore();
      const n=7;for(let i=0;i<n;i++){const a=i/n*6.28+R(),q=r*.42;ci(u+Math.cos(a)*q,v+Math.sin(a)*q,r*ri(.52,.66),zBoMix(col,'#1d3320',.28));}
      for(let i=0;i<6;i++){const a=R()*6.28,q=r*ri(0,.45);ci(u+Math.cos(a)*q-r*.08,v+Math.sin(a)*q+r*.08,r*ri(.3,.44),zBoMix(col,'#c9d67a',ri(0,.2)));}
      ci(u-r*.28,v+r*.28,r*.3,zBoMix(col,'#e6e39a',.3));if(NV){ci(u-r*.15,v+r*.15,r*.62,'rgba(244,246,250,.8)');ci(u+r*.3,v-r*.25,r*.3,'rgba(244,246,250,.6)');}},
    cespo:(u,v,r,col)=>{g.save();g.translate(SH[0]*r,SH[1]*r);ci(u,v,r,'rgba(10,26,16,.22)');g.restore();ci(u,v,r,zBoMix(col||'#476e38','#1d3320',.25));ci(u-r*.2,v+r*.2,r*.62,col||'#57803f');if(NV)ci(u-r*.1,v+r*.1,r*.6,'rgba(244,246,250,.8)');},
    auto:(u,v,a,col)=>gira(u,v,a,()=>{om(.9,c=>rr(-1.85,-.8,3.7,1.6,.42,c));rr(-1.85,-.8,3.7,1.6,.42,col);rr(-1.85,-.8,3.7,1.6,.42,'rgba(255,255,255,.08)');rr(-.95,-.66,2.05,1.32,.3,zBoMix(col,'#10161c',.25));
      rr(-.72,-.6,1.55,1.2,.24,zBoMix(col,'#ffffff',.16));g.fillStyle='rgba(30,44,58,.85)';g.fillRect(.86,-.58,.26,1.16);g.fillRect(-1.02,-.56,.2,1.12);g.fillStyle='rgba(255,246,200,.8)';g.fillRect(1.74,-.66,.1,.3);g.fillRect(1.74,.36,.1,.3);
      if(NV)rr(-1.6,-.68,3.2,1.36,.36,'rgba(244,246,250,.82)');}),
    ape:(u,v,a,col)=>gira(u,v,a,()=>{om(.9,c=>rr(-1.3,-.65,2.6,1.3,.2,c));rr(-1.3,-.65,1.75,1.3,.1,zBoMix(col,'#2a2a2a',.35));for(let i=0;i<3;i++)rr(-1.2+i*.56,-.52,.48,1.04,.05,pk(['#b98a4a','#c9a25a','#8a6a3a']));rr(.48,-.55,.82,1.1,.3,col);g.fillStyle='rgba(30,44,58,.8)';g.fillRect(.95,-.42,.2,.84);}),
    bici:(u,v,a)=>gira(u,v,a,()=>{om(.5,c=>{g.strokeStyle=c;g.lineWidth=.1;g.beginPath();g.moveTo(-.85,0);g.lineTo(.85,0);g.stroke();});g.strokeStyle='#22262b';g.lineWidth=.09;g.beginPath();g.moveTo(-.88,0);g.lineTo(-.3,0);g.moveTo(.3,0);g.lineTo(.88,0);g.stroke();
      g.strokeStyle='#8a2f22';g.lineWidth=.06;g.beginPath();g.moveTo(-.5,0);g.lineTo(.5,0);g.stroke();g.strokeStyle='#30343a';g.lineWidth=.06;g.beginPath();g.moveTo(.45,-.26);g.lineTo(.45,.26);g.stroke();ci(-.2,0,.09,'#3a2a1c');}),
    sedia:(u,v,a,col)=>gira(u,v,a,()=>{om(.45,c=>rr(-.24,-.24,.48,.48,.08,c));rr(-.24,-.24,.48,.48,.08,col||'#f1efe6');g.fillStyle='rgba(0,0,0,.18)';g.fillRect(-.24,.14,.48,.1);g.fillStyle='rgba(0,0,0,.08)';g.fillRect(-.16,-.16,.32,.26);}),
    carriola:(u,v,a)=>gira(u,v,a,()=>{om(.5,c=>rr(-.45,-.36,.95,.72,.14,c));g.strokeStyle='#6a4a2c';g.lineWidth=.07;g.beginPath();g.moveTo(-.3,-.28);g.lineTo(-1.05,-.36);g.moveTo(-.3,.28);g.lineTo(-1.05,.36);g.stroke();
      g.fillStyle='#4f6a5a';g.beginPath();g.moveTo(-.45,-.36);g.lineTo(.5,-.27);g.lineTo(.5,.27);g.lineTo(-.45,.36);g.closePath();g.fill();el(0,0,.36,.24,0,'#f4f1e6');el(.06,.03,.2,.12,0,'#ffffff');g.fillStyle='#22262b';g.fillRect(.5,-.07,.28,.14);
      for(let i=0;i<9;i++)ci(ri(-.9,1.2),ri(-.9,.9),ri(.03,.08),'rgba(246,244,234,.8)');}),
    persona:(u,v,a,col,cap)=>gira(u,v,a,()=>{om(1.1,c=>el(0,0,.27,.17,0,c));el(0,0,.27,.16,0,col);ci(0,.02,.12,cap||pk(['#3a2a1c','#1e1a16','#6a5a4a','#c9c2b0','#8a6a4a']));}),
    seduto:(u,v,a,col,pett)=>gira(u,v,a,()=>{om(.6,c=>el(0,-.05,.3,.3,0,c));el(0,-.12,.24,.22,0,'#2a2e36');el(0,.02,.26,.17,0,col);if(pett){g.fillStyle=pett;g.fillRect(-.15,-.08,.3,.2);}ci(0,.06,.11,pk(['#3a2a1c','#1e1a16','#6a5a4a']));}),
    fotografo:(u,v,a)=>{P.seduto(u,v,a,'#3f4650',pk(['#8fa3b8','#c9b86a','#a8b0a0']));gira(u,v,a,()=>{g.strokeStyle='#16181d';g.lineWidth=.11;g.beginPath();g.moveTo(.06,.1);g.lineTo(.12,.52);g.stroke();g.fillStyle='#16181d';g.fillRect(.0,.44,.24,.12);});},
    telecamera:(u,v,a)=>gira(u,v,a,()=>{om(1.2,c=>rr(-.3,-.1,.6,.9,.1,c));g.strokeStyle='#2a2e36';g.lineWidth=.06;g.beginPath();for(const q of [[-.5,-.35],[.5,-.35],[0,.6]]){g.moveTo(0,.1);g.lineTo(q[0],-q[1]);}g.stroke();el(0,.55,.26,.17,0,'#30363f');ci(0,.52,.11,'#1e1a16');rr(-.2,-.75,.4,.8,.08,'#22252c');g.fillStyle='#5a6470';g.fillRect(-.13,.72,.26,.2);g.fillStyle='rgba(160,210,240,.7)';g.fillRect(-.09,.9,.18,.06);}),
    panca:(u,v,w,st,col)=>{   // panchina vista dall'alto, lunga w, appoggiata a distanza v
      if(st==='sedie'){for(let i=0;i<Math.floor(w/.7);i++)P.sedia(u+.35+i*.7+ri(-.06,.06),v+ri(-.08,.08),ri(-.2,.2),R()<.25?'#c9d6e6':'#f1efe6');rr(u+w+.3,v-.25,.55,.4,.05,'#5a7a9a');for(let i=0;i<6;i++)ci(u+w+.4+(i%3)*.17,v-.12+((i/3)|0)*.16,.05,'#dfeef7');return;}
      const d=st==='moderna'?1.7:1.35;om(1.5,c=>rr(u,v,w,d,.25,c));rr(u+.12,v+.15,w-.24,.5,.1,'#3a3f47');for(let i=0;i<Math.floor((w-.4)/.62);i++){const x=u+.3+i*.62;if(st==='moderna')rr(x,v+.2,.46,.42,.1,col);if(R()<.75){el(x+.23,v+.5,.22,.14,0,pk([col,'#2a2e36','#e9e4d2']));ci(x+.23,v+.52,.1,pk(['#3a2a1c','#1e1a16','#6a5a4a']));}}
      rr(u,v+(st==='moderna'?.5:.55),w,d-.55,.25,st==='moderna'?'rgba(190,220,235,.55)':'rgba(200,222,230,.6)');g.strokeStyle=st==='moderna'?'#e9edf0':'#d9d9d2';g.lineWidth=.08;rrPathG(u,-v-d,w,d,.25);g.stroke();for(let x=u+w/4;x<u+w-.2;x+=w/4)ln(x,v+.55,x,v+d,.05,'rgba(255,255,255,.5)');
      neve(c=>rr(u+.1,v+.7,w-.2,d-.8,.2,c));},
    cumulo:(u,v,r)=>{g.save();g.translate(SH[0]*r*1.2,SH[1]*r*1.2);el(u,v,r*1.25,r*.8,0,'rgba(50,70,100,.24)');g.restore();for(let i=0;i<6;i++)el(u+ri(-.5,.5)*r,v+ri(-.3,.3)*r,r*ri(.5,.8),r*ri(.35,.55),R()*3,pk(['#d3d9e0','#dfe4ea','#c9d0d8']));el(u-r*.2,v+r*.12,r*.5,r*.3,.2,'#eef1f4');for(let i=0;i<5;i++)ci(u+ri(-1,1)*r,v+ri(-.55,.55)*r,ri(.04,.09),'rgba(90,80,60,.4)');},
    pala:(u,v,a)=>gira(u,v,a,()=>{om(.6,c=>{g.strokeStyle=c;g.lineWidth=.08;g.beginPath();g.moveTo(0,0);g.lineTo(0,-1.1);g.stroke();});g.strokeStyle='#8a6a3a';g.lineWidth=.07;g.beginPath();g.moveTo(0,0);g.lineTo(0,-1.1);g.stroke();rr(-.17,-.36,.34,.36,.05,'#7d848c');}),
    pozza:(u,v,rx,ry,a)=>{el(u,v,rx*1.15,ry*1.2,a,'rgba(40,36,28,.22)');el(u,v,rx,ry,a,BN?'rgba(150,150,150,.75)':'rgba(128,146,158,.78)');el(u-rx*.2,v+ry*.2,rx*.5,ry*.35,a,'rgba(225,235,240,.35)');},
    cono:(u,v)=>{om(.3,c=>ci(u,v,.16,c));ci(u,v,.16,'#e0672a');ci(u,v,.09,'#f7f3e3');ci(u,v,.045,'#e0672a');},
    palloni:(u,v)=>{om(.4,c=>el(u,v,.55,.4,0,c));el(u,v,.55,.4,0,'rgba(40,60,50,.55)');for(const q of [[-.22,.05],[.1,.12],[.2,-.1],[-.08,-.14]]){ci(u+q[0],v+q[1],.15,'#f4f1e6');ci(u+q[0]+.03,v+q[1],.05,'#30343a');}},
    cassa:(u,v,col)=>{om(.3,c=>rr(u,v,.6,.42,.05,c));rr(u,v,.6,.42,.05,col||'#5a7a9a');for(let i=0;i<6;i++)ci(u+.12+(i%3)*.18,v+.12+((i/3)|0)*.18,.055,'#dfeef7');},
    orto:(u0,u1,v0,v1)=>{rc(u0,v0,u1-u0,v1-v0,tn('#6e5a3e'));let k_=0;for(let v=v0+.45;v<v1-.2;v+=.85,k_++){ln(u0+.2,v-.3,u1-.2,v-.3,.14,'rgba(40,28,16,.25)');const t=(k_+vr)%4;for(let u=u0+.4;u<u1-.3;u+=t===2?.9:.55){if(R()<.1)continue;
        if(t===0)ci(u,v,.2,pk(['#7fae56','#8fbb62','#6f9e4a']));else if(t===1){ci(u,v,.17,'#4f7a3c');if(R()<.6)ci(u+.07,v+.05,.07,'#c23a2a');ln(u,v-.02,u,v+.02,.03,'#b89a6a');}else if(t===2){ci(u,v,.33,'#8fb08a');ci(u,v,.2,'#b3cba8');}else{ln(u-.14,v-.1,u+.14,v+.1,.07,'#5f9248');ln(u-.14,v+.1,u+.14,v-.1,.07,'#6fa252');}}}
      neve(c=>rc(u0,v0,u1-u0,v1-v0,c.replace('.86','.5')));},
    filari:(u0,u1,v0,v1,passo,col)=>{for(let u=u0;u<u1;u+=passo){g.save();g.translate(SH[0]*1.4,SH[1]*1.4);rr(u-.32,v0,.64,v1-v0,.3,'rgba(10,26,16,.2)');g.restore();rr(u-.32,v0,.64,v1-v0,.3,zBoMix(col,'#1d3320',.25));for(let v=v0+.3;v<v1-.2;v+=.5)ci(u+ri(-.1,.1),v,ri(.24,.36),zBoMix(col,'#c9d67a',ri(0,.28)));for(let v=v0+.1;v<v1;v+=2.4)ci(u,v,.07,'#b8a88a');neve(c=>rr(u-.2,v0+.1,.4,v1-v0-.2,.2,c));}},
    solchi:(u0,u1,v0,v1,col)=>{rc(u0,v0,u1-u0,v1-v0,tn(col));for(let v=v0+.2;v<v1;v+=.42)ln(u0,v,u1,v+ri(-.05,.05),.12,'rgba(40,26,14,.18)');},
    strada:(u0,u1,v0,v1,col)=>{rc(u0,v0,u1-u0,v1-v0,tn(col));const m=(v0+v1)/2;for(const d of [-.75,.75]){ln(u0,m+d,u1,m+d,.42,'rgba(255,240,210,.13)');ln(u0,m+d,u1,m+d,.1,'rgba(40,30,20,.12)');}ln(u0,m,u1,m,.5,'rgba(90,110,60,.18)');for(let i=0;i<(u1-u0)*1.2;i++)ci(ri(u0,u1),ri(v0,v1),ri(.03,.07),R()<.5?'rgba(40,30,20,.25)':'rgba(255,245,220,.3)');
      if(WET)for(let i=0;i<(u1-u0)/9;i++)P.pozza(ri(u0+1,u1-1),m+pk([-.75,.75]),ri(.5,1.1),ri(.2,.36),0);},
    ghiaia:(u0,u1,v0,v1,col)=>{rc(u0,v0,u1-u0,v1-v0,tn(col||'#b9b2a0'));for(let i=0;i<(u1-u0)*(v1-v0)*2.2;i++){g.fillStyle=R()<.5?'rgba(60,54,44,.22)':'rgba(255,250,235,.3)';g.fillRect(ri(u0,u1),-ri(v0,v1),.07,.07);}},
    asfalto:(u0,u1,v0,v1)=>{rc(u0,v0,u1-u0,v1-v0,tn('#5b5f63'));for(let i=0;i<(u1-u0)*.4;i++){const u=ri(u0,u1),v=ri(v0,v1);ln(u,v,u+ri(-1.5,1.5),v+ri(-.6,.6),.04,'rgba(20,22,24,.3)');}},
    posti:(u0,u1,v0,v1,pieno)=>{for(let u=u0;u<=u1+.01;u+=2.5)ln(u,v0,u,v1,.09,'rgba(240,238,225,.55)');for(let u=u0;u<u1-.1;u+=2.5)if(R()<pieno)P.auto(u+1.25+ri(-.12,.12),(v0+v1)/2+ri(-.2,.2),(R()<.5?1:-1)*Math.PI/2+ri(-.05,.05),pk(ZBOA));},
    gradoni:(u0,u1,v0,v1,den,cs,sedili,q)=>{q=q==null?.46:q;rc(u0,v0,u1-u0,v1-v0,tn('#9a9a94'));let i=0;for(let v=v0+.3;v<v1;v+=.82,i++){rc(u0,v,u1-u0,.12,'rgba(40,44,48,.28)');if(sedili)rc(u0,v+.14,u1-u0,.4,i%2?sedili:zBoMix(sedili,'#000000',.12));
        for(let u=u0+.3;u<u1-.3;u+=.56){if(R()<den){const c=R()<q?pk(cs):pk(ZBOG);g.fillStyle=c;g.fillRect(u-.2,-(v+.18)-.34,.44,.34);g.fillStyle=pk(ZBOT);g.fillRect(u-.09,-(v+.3)-.2,.2,.2);}}}
      for(let u=u0+ri(5,9);u<u1-3;u+=ri(10,14)){rc(u,v0,1.1,v1-v0,'#b3b3ac');for(let v=v0+.3;v<v1;v+=.41)rc(u,v,1.1,.06,'rgba(40,44,48,.25)');}rc(u0,v0,u1-u0,.1,'#e9e9e2');neve(c=>rc(u0,v0,u1-u0,v1-v0,c.replace('.86','.28')));},
    bucato:(u0,u1,v)=>{for(const u of [u0,u1]){om(1.6,c=>ci(u,v,.09,c));ci(u,v,.09,'#8a8a84');}ln(u0,v,u1,v,.03,'rgba(240,240,235,.8)');const cs=['#f4f1e6','#c9d6e6','#d98a6a','#f4f1e6','#e9c64a','#9ab8a0','#f4f1e6'];let u=u0+.4,i=0;while(u<u1-.9){const w=ri(.5,1.1),c=cs[(i+vr)%cs.length];if(ZCALM){om(1,q=>rc(u,v-.12,w,.24,q));rc(u,v-.12,w,.24,c);}else vivo('panno',u,v,{w,c,f:R()*6});u+=w+ri(.15,.4);i++;}},
    macerie:(u,v,r)=>{g.save();g.translate(SH[0]*r*.5,SH[1]*r*.5);el(u,v,r*1.1,r*.75,0,'rgba(10,20,14,.25)');g.restore();el(u,v,r*1.1,r*.75,0,'#8f8a80');for(let i=0;i<r*26;i++){const a=R()*6.28,q=Math.sqrt(R())*r,x=u+Math.cos(a)*q*1.05,y=v+Math.sin(a)*q*.7,s=ri(.14,.42);gira(x,y,R()*3,()=>{g.fillStyle=pk(['#a39c8e','#b9b2a2','#7a746a','#9a6a52','#c9c2b0','#6a655c']);g.fillRect(-s/2,-s/3,s,s*.66);});}
      for(let i=0;i<3;i++){const a=R()*3;gira(u+ri(-r,r)*.6,v+ri(-r,r)*.4,a,()=>{g.fillStyle='#5a4a3a';g.fillRect(-r*.6,-.06,r*1.2,.12);});}},
    cratere:(u,v,r)=>{el(u,v,r*1.25,r,0,'rgba(120,120,120,.35)');el(u,v,r,r*.78,0,'rgba(60,60,60,.5)');el(u+r*.12,v-r*.1,r*.7,r*.5,0,'rgba(30,30,30,.45)');for(let i=0;i<9;i++){const a=R()*6.28;ci(u+Math.cos(a)*r*1.5,v+Math.sin(a)*r*1.2,ri(.06,.16),'rgba(70,70,70,.5)');}},
    sassi:(u0,u1,v,w)=>{g.save();g.translate(SH[0]*.7,SH[1]*.7);rc(u0,v,u1-u0,w,'rgba(10,20,14,.24)');g.restore();rc(u0,v,u1-u0,w,'#6f6c66');for(let u=u0;u<u1;){const s=ri(.3,.62);for(let j=0;j<2;j++)rr(u+ri(-.03,.03),v+j*w/2+.03,s-.06,w/2-.06,.1,pk(['#a8a49a','#bdb8ac','#8f8b82','#9a9a8e','#b0a898']));u+=s;}},
    tifo:(u,v,w,nome,ca,cb)=>{om(.3,c=>rc(u,v,w,.9,c));rc(u,v,w,.9,ca);rc(u,v+.62,w,.12,cb);rc(u,v+.16,w,.12,cb);g.save();g.translate(u+w/2,-v-.45);g.scale(1/k,1/k);zBoScr(g,nome,(w-.5)*k,.6*k,cb,'A',.95);g.restore();}
  };
  const ZBOA=['#c9c2b0','#a83a2e','#e9e6dc','#4a6a8a','#3a3f47','#d8c36a','#7a8f6a','#8a8f96','#b85c2a'],ZBOG=['#2a2e36','#3a3f47','#59606a','#7a5a4a','#e9e4d2','#8a8f96','#4a5a6a','#6a3a3a'],ZBOT=['#d9b08c','#c99a78','#e6c4a0','#8a5a3c','#3a2a1c'];
  // ---------- recinzioni: dietro le porte si vedono in piedi (come la porta), sui lati dall'alto ----------
  const rec=(tipo,v,h,u0,u1,o)=>{o=o||{};const pia=LS>1,dz=LS===1?-1:1;if(!tipo)return;
    if(tipo==='pietra'){P.sassi(u0,u1,v,.8);return;}
    if(pia){   // dall'alto: una riga con la sua ombra
      const w={muro:.3,legno:.12,rete:.06,staccionata:.1,transenna:.07}[tipo]||.1,c={muro:'#dcd5c2',legno:'#7a5a3a',rete:'#9aa09a',staccionata:'#8a6a44',transenna:'#eef0ee'}[tipo];
      om(h,q=>rc(u0,v,u1-u0,w+.1,q));rc(u0,v,u1-u0,w,o.col||c);if(tipo==='muro')rc(u0,v+w*.55,u1-u0,w*.45,'rgba(255,255,255,.3)');if(tipo!=='muro')for(let u=u0;u<=u1;u+=tipo==='legno'?1.8:3)ci(u,v+w/2,tipo==='rete'?.09:.08,tipo==='rete'?(o.rug?'#7a5a44':'#6f756f'):'#5a4028');return;}
    const y0=dz>0?v:v-h;   // in piedi: da v a v+h (in alto) oppure verso il campo (in basso, vista da dietro)
    dz>0?rc(u0+.15,v-.28,u1-u0,.28,'rgba(12,26,18,.16)'):rc(u0,v,u1-u0,.28,'rgba(12,26,18,.16)');
    if(tipo==='rete'){rc(u0,y0,u1-u0,h,'rgba(215,222,215,.07)');g.save();g.beginPath();g.rect(u0,-y0-h,u1-u0,h);g.clip();g.strokeStyle=o.verde?'rgba(50,104,72,.7)':'rgba(228,232,226,.46)';g.lineWidth=.045;g.beginPath();const buchi=o.buchi||[];
        for(let u=u0-h;u<u1+h;u+=.3){if(buchi.some(b=>u>b-1.3&&u<b+1))continue;g.moveTo(u,-y0);g.lineTo(u+h,-y0-h);g.moveTo(u+h,-y0);g.lineTo(u,-y0-h);}g.stroke();g.restore();
        for(const b of buchi){g.strokeStyle='rgba(225,230,225,.4)';g.lineWidth=.04;g.beginPath();g.moveTo(b-1.3,-y0-h);g.quadraticCurveTo(b-.6,-y0-h*.3,b-.9,-y0);g.moveTo(b+1,-y0-h);g.quadraticCurveTo(b+.5,-y0-h*.5,b+1.1,-y0-.2);g.stroke();}
        for(let u=u0;u<=u1+.01;u+=3){const st=o.rug&&R()<.3?ri(-.12,.12):0;g.strokeStyle=o.rug?pk(['#8a6a52','#7a5a44','#8d8f88']):o.verde?'#3f6a50':'#8d8f88';g.lineWidth=.14;g.beginPath();g.moveTo(u,-y0);g.lineTo(u+st,-y0-h);g.stroke();}
        ln(u0,y0+h,u1,y0+h,.05,o.verde?'#3f6a50':'rgba(170,174,168,.8)');neve(c=>ln(u0,y0+h,u1,y0+h,.08,c));}
    else if(tipo==='muro'){const c=o.col||'#d9d2bf';rc(u0,y0,u1-u0,h,tn(c));for(let i=0;i<(u1-u0)/3;i++){const u=ri(u0,u1-1.5);g.fillStyle='rgba(90,80,60,'+ri(.05,.14)+')';g.fillRect(u,-y0-h*ri(.2,.7),ri(.5,1.6),h*ri(.2,.7));}for(let u=u0;u<u1;u+=ri(5,8))ln(u,y0,u,y0+h,.03,'rgba(60,54,44,.3)');rc(u0,dz>0?y0+h-.14:y0,u1-u0,.14,zBoMix(c,'#ffffff',.45));neve(q=>rc(u0,dz>0?y0+h-.1:y0,u1-u0,.16,q));}
    else if(tipo==='legno'){for(let u=u0;u<u1;){const w=ri(.18,.28),hh=h*ri(.9,1.04);if(R()>.04){const t=ri(0,1);g.fillStyle=zBoMix(o.col||'#7a5a3a',t<.5?'#3a2a1a':'#b8a88a',Math.abs(t-.5)*.55);dz>0?g.fillRect(u,-y0-hh,w-.03,hh):g.fillRect(u,-(v-hh)-hh,w-.03,hh);}u+=w;}ln(u0,y0+h*.3,u1,y0+h*.3,.07,'rgba(40,28,16,.4)');ln(u0,y0+h*.78,u1,y0+h*.78,.07,'rgba(40,28,16,.4)');neve(c=>ln(u0,dz>0?y0+h:y0,u1,dz>0?y0+h:y0,.1,c));}
    else if(tipo==='staccionata'){for(const q of [.42,.82])ln(u0,y0+h*q,u1,y0+h*q+ri(-.03,.03),.11,o.col||'#8a6a44');for(let u=u0;u<=u1+.01;u+=2.4)ln(u,y0,u,y0+h,.16,zBoMix(o.col||'#8a6a44','#3a2a1a',.25));neve(c=>ln(u0,y0+h*.86,u1,y0+h*.86,.06,c));}
    else if(tipo==='transenna'){const c=o.col||'#eef0ee';for(const q of [.5,1])ln(u0,y0+h*q,u1,y0+h*q,.07,c);for(let u=u0;u<=u1+.01;u+=2)ln(u,y0,u,y0+h,.07,c);}};
  // ---------- cartelloni ----------
  // dietro la porta in alto: faccia in piedi con la scritta; in basso: il retro; sui lati: stesi, la scritta si legge quando il campo è girato
  const cart=(u,v,w,h,nm,st,o)=>{o=o||{};const pia=LS>1,die=LS===1;let bg=nm[1],fg=nm[2];if(NV&&!pia&&!die){}
    if(pia){const d=.85;om(.8,c=>rc(u,v,w,d+.08,c));rc(u,v,w,d,st==='legno'?zBoMix(bg,'#8a7a5a',.25):bg);rc(u,v+d-.09,w,.09,'rgba(255,255,255,.28)');rc(u,v,w,.07,'rgba(0,0,0,.25)');
      g.save();g.translate(u+w/2,-v-d/2);g.rotate(Math.PI);g.scale(1/k,1/k);zBoScr(g,nm[0],(w-.5)*k,.66*k,fg,nm[3],st==='legno'||st==='lamiera'?.8:.96);g.restore();if(st==='led'||st==='rot'){rc(u,v,w,d,'rgba(8,10,14,.5)');}neve(c=>rc(u,v+d-.16,w,.16,c));return;}
    if(die){rc(u,v,w,.3,'rgba(12,26,18,.2)');rc(u,v-h,w,h,st==='legno'?'#6a5238':st==='led'?'#16181d':'#4a4f58');rc(u,v-h,w,.08,'rgba(255,255,255,.22)');for(let x=u+.5;x<u+w;x+=1.6){ln(x,v-h,x,v,.06,'rgba(0,0,0,.3)');ln(x,v-h+.1,x+.5,v,.05,'rgba(0,0,0,.22)');}return;}
    const rot=st==='legno'?ri(-.022,.022):st==='lamiera'?ri(-.008,.008):0;g.save();g.translate(u+w/2,-v);g.rotate(rot);
    g.fillStyle='rgba(12,26,18,.26)';g.fillRect(-w/2+.14,-.02,w,.32);                                       // ombra sull'erba, verso il campo
    if(st==='led'||st==='rot'){g.fillStyle='#14161b';g.fillRect(-w/2,-h,w,h);g.fillStyle='rgba(255,255,255,.14)';g.fillRect(-w/2,-h,w,.06);g.restore();return;}
    g.fillStyle=bg;g.fillRect(-w/2,-h,w,h);
    if(st==='legno'){g.fillStyle='rgba(60,40,20,.16)';for(const q of [.34,.67])g.fillRect(-w/2,-h*q,w,.03);for(let i=0;i<w*1.5;i++){g.fillStyle=R()<.5?'rgba(255,250,235,.16)':'rgba(40,30,20,.12)';g.fillRect(ri(-w/2,w/2-.5),-ri(.05,h-.1),ri(.2,.9),.035);}}
    else if(st==='lamiera'){g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=.05;g.strokeRect(-w/2+.06,-h+.06,w-.12,h-.12);for(let i=0;i<w*.7;i++){const x=ri(-w/2+.1,w/2-.1);g.fillStyle='rgba(122,70,36,'+ri(.12,.36)+')';g.fillRect(x,-h,ri(.04,.1),h*ri(.25,.95));}for(const x of [-w/2+.14,w/2-.14])for(const y of [-.14,-h+.14]){g.fillStyle='rgba(30,30,30,.5)';g.beginPath();g.arc(x,y,.045,0,7);g.fill();}}
    else if(st==='ottanta'){g.fillStyle=fg;g.globalAlpha=.85;g.fillRect(-w/2,-.2,w,.07);g.fillRect(-w/2,-h+.13,w,.07);g.globalAlpha=1;}
    else if(st==='epoca'){g.strokeStyle='rgba(20,20,20,.7)';g.lineWidth=.08;g.strokeRect(-w/2,-h,w,h);g.strokeStyle=fg;g.lineWidth=.045;g.strokeRect(-w/2+.11,-h+.11,w-.22,h-.22);}
    else{g.fillStyle='rgba(255,255,255,.2)';g.fillRect(-w/2,-h,w,.06);g.fillStyle='rgba(0,0,0,.16)';g.fillRect(-w/2,-.07,w,.07);g.fillStyle='rgba(0,0,0,.2)';g.fillRect(w/2-.04,-h,.04,h);}
    let t=nm[0];if(st==='legno'&&R()<.3||st==='lamiera'&&R()<.16){const i=1+((R()*(t.length-2))|0);if(t[i]!==' ')t=t.slice(0,i)+' '+t.slice(i+1);}             // una lettera se n'è andata
    g.save();g.translate(0,-h/2);g.scale(1/k,1/k);zBoScr(g,t,(w-(st==='ottanta'||st==='epoca'?.7:.5))*k,h*(st==='ottanta'?.6:st==='epoca'?.62:.78)*k,fg,nm[3],st==='legno'?ri(.6,.88):st==='lamiera'?ri(.74,.92):1);g.restore();
    if(st==='legno'||st==='lamiera'){for(let i=0;i<w*2.2;i++){g.fillStyle=bg;g.globalAlpha=ri(.3,.7);g.fillRect(ri(-w/2+.2,w/2-.3),-ri(.15,h-.15),ri(.05,.22),ri(.03,.09));}g.globalAlpha=1;}                     // vernice scrostata
    if(NV){g.fillStyle='rgba(244,246,250,.9)';g.fillRect(-w/2,-h-.05,w,.13);}
    g.restore();};
  const larg=(nm,h)=>{g.save();g.setTransform(1,0,0,1,0,0);g.font=zBoFont(nm[3],h*.78*k);const m=g.measureText(nm[0]).width/k;g.restore();return Math.max(3.4,Math.min(8.2,m*.92+.8));};
  // fila di cartelloni lungo il lato: den = quanta parte è coperta, salta = [u0,u1] da lasciare libero
  const fila=(v,h,nomi,st,o)=>{o=o||{};const den=o.den==null?1:o.den,u0=o.u0==null?-1.5:o.u0,u1=o.u1==null?LL+1.5:o.u1;let u=u0+(den<1?ri(0,3):0),i=(seme+LS*5+(o.sf||0))%nomi.length;const fatti=[];
    while(u<u1-3){let nm=nomi[i%nomi.length];i++;let w=o.w||larg(nm,h);if(u+w>u1)w=u1-u;if(w<3.2)break;
      if(LS===0&&o.scuri&&Math.abs(u+w/2-GX)<POST+w/2&&lum(nm[1])>.62)nm=[nm[0],nm[2],nm[1],nm[3]];           // dietro alla rete niente fondi chiari: la porta deve staccare
      if(den>=1||R()<den){cart(u,v,w,h,nm,st,o);fatti.push([u,w,nm]);}u+=w+(den<1?ri(.3,2.6):(o.gap==null?.12:o.gap));}return fatti;};
  // ---------- pezzi ricorrenti ----------
  const gente=(v,n,o)=>{o=o||{};for(let i=0;i<n;i++){const u=ri(o.u0||1,o.u1||LL-1);if(LS===0&&Math.abs(u-GX)<2)continue;P.persona(u,v+ri(-.15,.25),ri(-.4,.4)+Math.PI,pk(o.cs||ZBOG),o.cap);}};
  const tribuna=(v0,den,sedili,o)=>{o=o||{};const u0=o.u0==null?-M:o.u0,u1=o.u1==null?LL+M:o.u1;P.gradoni(u0,u1,v0,o.v1||M+.2,den,[c1,lum(c2)>.8?c1:c2,c1],sedili);};
  const striscioni=(v,n)=>{const ca=lum(c1)>.75?c2:c1,cb=lum(ca)>.5?'#16181d':'#f7f3e3';for(let i=0;i<n;i++){const nm=ZBOU[(seme+i*3+LS)%ZBOU.length],w=ri(5,7),u=(i+.5)*LL/n+ri(-4,4)-w/2;if(LS===0||LS>1)P.tifo(u,v,w,LS>1?'':nm,ca,cb);}};
  const bandierina=(x,y)=>{g.fillStyle='rgba(12,26,18,.28)';g.beginPath();g.ellipse(x+.3,y+.2,.34,.07,.6,0,7);g.fill();g.fillStyle='#f4f1e6';g.beginPath();g.arc(x,y,.085,0,7);g.fill();ZBO.vivi.push({t:'band',x,y,c:BN?'#e0e0e0':lv<3&&!mondo?'#e9c64a':'#d9452f'});};
  const usura=(s,u0,u1,v0,v1,a)=>lato(s,()=>{for(let i=0;i<(u1-u0)/2;i++){const u=ri(u0,u1),v=ri(v0,v1),r=ri(.8,2.2);g.fillStyle=zRag(g,u,-v,r,[[0,'rgba(120,104,70,'+a+')'],[1,'rgba(120,104,70,0)']]);g.fillRect(u-r,-v-r,2*r,2*r);}});
  const chiudi=(d,col)=>{const c=tn(col);g.beginPath();g.rect(X0-2,Y0-2,PW+2*M+4,PL+2*M+4);giro(d,0);g.fillStyle=c;g.fill('evenodd');return c;};
  const sfuma=(d1,d2,col)=>{for(let i=0;i<6;i++){g.globalAlpha=.16;anello(d1+(d2-d1)*i/6,M+2,col,0);}g.globalAlpha=1;};
  const panchine=(st,v,col)=>{const s=2+(seme&1);lato(s,()=>{const m=LL/2;for(const q of [-1,1]){const w=st==='sedie'?3.6:st==='moderna'?9:5.4,u=m+q*(st==='moderna'?7.5:5.6)-w/2;P.panca(u,v,w,st,col||c1);}
      if(st!=='sedie'){g.strokeStyle='rgba(246,248,242,.7)';g.lineWidth=.1;g.setLineDash([.9,.6]);g.strokeRect(m-(st==='moderna'?13.5:9.5),-v+.25,st==='moderna'?27:19,v-1.25);g.setLineDash([]);}
      if(lv>=6||mondo)P.persona(m,v-.9,0,'#1f2a2e','#3a2a1c');});return s;};
  const led=(s,L,nomi)=>{const u=s===0?-2.5:-1,w=s===0?L+5:L+2;cart(u,4.8,w,1.2,nomi[0],'led');if(s!==1&&!ZCALM)ZBO.vivi.push({t:'led',s,u,w,v:4.8,h:s<2?1.2:.85});else if(s!==1)fila(4.8,1.2,nomi,'pvc',{u0:u,u1:u+w,gap:0});};
  const carta=(s,L,cols,d)=>{for(let i=0;i<L*d;i++){const u=ri(-3,L+3),v=ri(.25,6.2);if(s===0&&Math.abs(u-GX)<4.8&&v<3.6&&R()<.6)continue;gira(u,v,R()*3,()=>{g.fillStyle=pk(cols);g.globalAlpha=ri(.55,.95);g.fillRect(-.09,-.04,ri(.1,.24),.07);g.globalAlpha=1;});}
    for(let i=0;i<L*d/10;i++){const u=ri(-2,L+2),v=ri(.4,4);if(s===0&&Math.abs(u-GX)<5&&v<3.8)continue;g.strokeStyle='rgba(244,241,230,.8)';g.lineWidth=.05;g.beginPath();g.moveTo(u,-v);g.bezierCurveTo(u+ri(-1,1),-v-ri(.3,1),u+ri(-1.5,1.5),-v+ri(-.4,.4),u+ri(-2,2),-v-ri(.2,1.2));g.stroke();}};
  const fotografi=(ds,v,lampo)=>{for(const d of ds){const u=GX+d+ri(-.3,.3),w=v+ri(-.1,.15);P.fotografo(u,w,ri(-.35,.35));if(lampo&&!ZCALM)vivo('flash',u,w+.5,{});}};
  const palma=(u,v,r)=>{g.save();g.translate(SH[0]*r*1.4,SH[1]*r*1.4);for(let i=0;i<8;i++){const a=i*.785+.2;g.strokeStyle='rgba(10,26,16,.22)';g.lineWidth=r*.2;g.beginPath();g.moveTo(u,-v);g.lineTo(u+Math.cos(a)*r,-v+Math.sin(a)*r);g.stroke();}g.restore();
    for(let i=0;i<9;i++){const a=i*.7+ri(-.15,.15),l=r*ri(.8,1.05);g.strokeStyle=pk(['#3f7a3a','#4f8a44','#356a34']);g.lineWidth=r*.2;g.lineCap='round';g.beginPath();g.moveTo(u,-v);g.quadraticCurveTo(u+Math.cos(a)*l*.6,-v+Math.sin(a)*l*.6,u+Math.cos(a+.25)*l,-v+Math.sin(a+.25)*l);g.stroke();}g.lineCap='butt';ci(u,v,r*.14,'#6a5236');};
  // stadio grande di una sfida: tribune (strette o dietro alla pista), cartelloni, tifo coi suoi colori, fumo, carta
  const arena=o=>{fine=chiudi(11.5,o.fine||'#4a4d55');const v0=o.v0||7.2;if(o.run)anello(2.6,4.75,tn(o.run),0);if(o.pista)pista(5.9,v0-.25,o.pista,5,'rgba(247,238,220,.62)');else anello(4.75,v0,tn(o.cem||'#6d7076'),0);nomiLed=o.nomi;
    for(const s of [0,1,2,3])lato(s,L=>{const cs=o.csL?o.csL[s]||o.cs:o.cs;P.gradoni(-M,L+M,v0,M+.2,o.den||.96,cs,o.sed?zBoMix(o.sed,'#5a5f66',.3):null,o.q==null?.7:o.q);rec('transenna',v0-.1,1.05,-M,L+M,{col:'#cfd4da'});
      if(o.tifo&&s!==1){const ca=cs[0],cb=lum(ca)>.5?'#16181d':'#f7f3e3';for(let i=0;i<(s?5:3);i++){const w=ri(5,7.5);P.tifo((i+.5)*L/(s?5:3)+ri(-3,3)-w/2,v0+.05,w,s?'':ZBOU[(seme+i)%ZBOU.length],ca,cb);}}
      if(o.st==='led')led(s,L,o.nomi);else fila(4.8,1.15,o.nomi,o.st||'pvc',{scuri:1,u0:s===0?-2:0,u1:s===0?L+2:L,sf:s*3});
      if(s===0){fotografi(o.fot||[-12.4,-10.4,10.6,12.6],3.85,o.lampi);for(const u of [GX-21,GX+22])P.seduto(u,3.9,0,'#2a2e36','#d9d24a');
        if(!ZCALM){for(const f of o.fumo||[])for(let i=0;i<f[1];i++)vivo('fumo',ri(f[2]==null?2:f[2],f[3]==null?L-2:f[3]),v0+ri(.5,3),{c:f[0],n:4,g:ri(1.5,2.3),f:R()*9});for(let i=0;i<(o.beng||0);i++)vivo('bengala',ri(3,L-3),v0+ri(.6,2.6),{f:R()*9});}}
      if(s>1)P.telecamera(L/2+ri(-1,1),3.7,0);if(o.cori)carta(s,L,o.cori,o.coriD||1.6);if(o.extra)o.extra(s,L,v0);});
    panchine(o.pan||'moderna',3.4,c1);};
  let nomiLed=null;
  // ---------- ricette ----------
  let fine='#33492f';const cat=mondo?'':lv;
  const pioggiaPozze=(n,d1,d2)=>{if(!WET)return;for(let i=0;i<n;i++){const s=(R()*4)|0;lato(s,()=>{const u=ri(2,LL-2),v=ri(d1,d2),rx=ri(.5,1.3);P.pozza(u,v,rx,rx*ri(.35,.6),ri(-.3,.3));if(i<3)vivo('onda',u,v,{r:rx*.7,f:R()*3});});}};
  if(mondo==='zaire'){   // la pista rossa e i cartelloni dietro le porte restano quelli di prima (zPista); qui solo i fianchi, con la stessa pista
    if(ZBO.zaireLati){for(const s of [2,3])lato(s,L=>{rc(-M,5.2,L+2*M,M,'#a8553c');for(let i=0;i<6;i++)ln(-M,5.5+i*1.22,L+M,5.5+i*1.22,.07,'rgba(247,236,214,.7)');});}
    g.restore();ZBO.ok=0;ZBO.ms=performance.now()-t0;return;}
  if(cat===0){   // ===== TERZA CATEGORIA: rete bucata, orto, vigna, strada bianca =====
    fine=chiudi(11.2,'#3d5233');macchie(.3,5,30,1,2.6,'rgba(126,108,72,.26)');
    const tipo=['orto','vigna','strada'][vr];
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;
      if(tipo==='strada'&&(s===0||s===3)){P.strada(-M,L+M,6.3,10.2,'#b3a27c');for(let i=0;i<(top?5:7);i++){const u=ri(3,L-3);if(top&&Math.abs(u-GX)<3)continue;P.auto(u,8.3+ri(-.5,.6),top?Math.PI/2+ri(-.2,.2):ri(-.1,.1),pk(ZBOA));}if(top){P.ape(ri(50,60),8,ri(-.2,.2),'#6a8f7a');}for(let u=-8;u<L+8;u+=ri(2.2,3.4))P.cespo(u,11+ri(-.2,.3),ri(.7,1.1));}
      else if(tipo==='vigna'&&s!==1){P.filari(-10,L+10,6.6,12.4,2.3,'#5f8a3f');if(top){const u=ri(38,50);rc(u-1,6.2,9,2.2,tn('#7f9a58'));P.bucato(u,u+7,7.2);}}
      else if(tipo==='orto'&&top){P.solchi(-M,L+M,6,12.4,'#7a6444');P.orto(3,31,6.5,11.6);P.orto(37,52,6.5,10);rr(55,6.8,3.4,2.6,.1,'rgba(10,26,16,.25)');rr(54.7,7,3.4,2.6,.1,'#8a7a6a');for(let i=0;i<8;i++)ln(54.7+i*.45,7,54.7+i*.45,9.6,.05,'rgba(40,30,20,.3)');P.carriola(52.6,7.6,.5);if(!NV&&!ZCALM)for(let i=0;i<3;i++)vivo('gallina',59+i*1.3+ri(-.3,.3),7.4+ri(0,2.4),{f:R()*9,c:pk(['#f1ede2','#b9743a','#3a3028'])});}
      else{for(let u=-9;u<L+9;u+=ri(3.5,6))P.albero(u,9+ri(-.6,.9),ri(1.5,2.3),pk(['#4f7a3c','#5f8444','#476e38']));for(let u=-8;u<L+8;u+=ri(2.2,3.4))P.cespo(u,6.6+ri(0,.4),ri(.5,.8));}
      rec('rete',5.4,1.9,-5.4,L+5.4,{rug:1,buchi:top?[ri(8,24),ri(44,60)]:[ri(10,L-10)]});
      fila(5.42,1.05,ZBON.paese,'legno',{den:top?.5:.3,scuri:1,u0:1,u1:L-1});
      if(top){gente(6.25,4,{cs:['#5a6a4a','#6a5a4a','#3a4a5a','#8a3a2a','#c9c2b0']});P.sedia(ri(12,22),6.3,ri(2.6,3.6));P.bici(ri(40,56),5.05,ri(-.15,.15));}
      if(s>1){P.cono(ri(8,14),3.4);}});
    lato(2+((seme>>1)&1),L=>{P.carriola(L-ri(6,12),3.3,ri(-.5,.5));ci(L-9,2.2,.22,'#8a8f96');});
    panchine('sedie',3.3);usura(0,GX-9,GX+9,.3,3,.2);
    if(!NV&&!ZCALM&&tipo!=='orto')ZBO.vivi.push({t:'gatto',y:-4.25,f:(seme%50),c:pk(['#2a2622','#c9833a','#e9e4d8','#7a7a78'])});
  }else if(cat===1){   // ===== SECONDA: rete verde o staccionata, lamiere, platani e ghiaia =====
    fine=chiudi(11.4,'#3a5032');macchie(.3,5,18,1,2.4,'rgba(126,108,72,.2)');const st=vr===1?'staccionata':'rete';
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;
      if(vr===2&&(s===0||s===2)){P.ghiaia(-M,L+M,5.7,11.4,'#b0a68e');P.posti(top?4:8,top?62:L-8,6.6,10.6,.5);}
      else if(vr===1&&s!==1){P.solchi(-M,L+M,7.6,12.4,'#8a7048');P.ghiaia(-M,L+M,5.7,7.6);}
      else{P.ghiaia(-M,L+M,5.7,7.5);for(let u=-7+ri(0,3);u<L+8;u+=ri(6.5,8.5))P.albero(u,9.6+ri(-.3,.4),ri(2.2,2.8),pk(['#5a8440','#648c46','#4f7a3c']));}
      rec(st,5.4,st==='rete'?1.9:1.2,-5.4,L+5.4,{verde:1});fila(5.42,1.05,ZBON.paese,'lamiera',{den:top?.72:.4,scuri:1,u0:.5,u1:L-.5,sf:3});
      if(top){gente(6.3,6);P.bici(ri(6,20),6.4,ri(-.2,.2)+1.57);}});
    panchine('plastica',3.6);usura(0,GX-9,GX+9,.3,3,.16);lato(2+((seme>>1)&1),L=>{P.carriola(L-ri(5,10),3.6,ri(-.5,.5));P.palloni(L/2+ri(9,12),3.4);});
    if(!ZCALM&&!NV&&vr!==2)for(let i=0;i<5;i++)ZBO.vivi.push({t:'foglia',x:ri(0,PW),y:-ri(1,4.5),f:R()*20,c:pk(['#c9833a','#b8622a','#d9a84a'])});
  }else if(cat===2){   // ===== PRIMA: muretto bianco, lamiere, gradoni o parcheggio, il chiosco che fuma =====
    fine=chiudi(11.4,'#3a5032');const gs=vr===0?2:vr===1?3:-1;
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;P.ghiaia(-M,L+M,5.6,7.2,'#b6ad98');
      if(s===gs){P.gradoni(8,L-8,7.2,10.6,.4,[c1,c2,'#c9c2b0']);}
      else if(vr===2&&top){P.asfalto(-M,L+M,7.2,11.4);P.posti(3,63,7.4,11.2,.62);}
      else for(let u=-7+ri(0,3);u<L+8;u+=ri(6,8.5))P.albero(u,9.6+ri(-.3,.4),ri(2,2.7),pk(['#5a8440','#648c46','#4f7a3c']));
      rec('muro',5.3,.95,-5.3,L+5.3);fila(5.32,1.05,ZBON.paese.concat(ZBON.zona.slice(0,6)),'lamiera',{den:top?.9:.55,scuri:1,u0:.3,u1:L-.3,sf:7});
      if(top){gente(6.3,7);const u=vr===2?ri(8,14):ri(48,58);rr(u+.25,6.6,3,2.2,.1,'rgba(10,26,16,.26)');rr(u,6.8,3,2.2,.1,'#b8442a');for(let i=0;i<6;i++)rc(u+i*.5,6.8,.25,2.2,'rgba(247,243,227,.85)');rr(u+3.3,7.2,.9,.6,.08,'#30343a');if(!ZCALM)vivo('fumo',u+3.75,7.5,{n:3});}});
    panchine('plastica',3.6);usura(0,GX-9,GX+9,.3,2.6,.12);lato(2+((seme>>1)&1),L=>{P.palloni(L/2+ri(9,12),3.4);P.cassa(L/2-ri(9,11),3.5);});
  }else if(cat===3||cat===4){   // ===== PROMOZIONE ed ECCELLENZA: striscia di cemento, fila di cartelloni, pista consumata o tribunetta =====
    const ecc=cat===4,trib=vr===1?0:2+(seme&1);
    if(vr===0){fine=tn('#8a5a44');pista(6.4,M+2,'#93604a',5,'rgba(240,228,206,.34)');macchie(6.6,11.5,40,1,3,'rgba(110,120,80,.16)');}else fine=chiudi(11.4,'#3a5032');
    anello(4.5,6.4,tn('#a9a79e'),0);for(const s of [0,1,2,3])lato(s,L=>{for(let u=-4;u<L+4;u+=3)ln(u,4.5,u,6.4,.04,'rgba(50,50,46,.25)');});
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;
      if(vr!==0){if(s===trib||(ecc&&s===0)){P.gradoni(top?-2:6,top?L+2:L-6,6.6,11.6,ecc?.62:.46,[c1,c2,'#c9c2b0'],ecc?zBoMix(c1,'#8a8f96',.45):null);rec('transenna',6.45,1,top?-2:6,top?L+2:L-6);}
        else if(vr===2&&s!==1){P.asfalto(-M,L+M,7.6,11.4);P.posti(4,L-4,7.8,11.2,.55);for(let u=-6;u<L+6;u+=1.5)P.cespo(u,7+ri(-.1,.1),.62,'#3f6a38');}
        else for(let u=-7+ri(0,3);u<L+8;u+=ri(5.5,8))P.albero(u,9.3+ri(-.4,.5),ri(2,2.7),pk(['#4f7a3c','#5a8440','#476e38']));}
      fila(4.8,1.12,ZBON.zona,'pvc',{den:top?1:(ecc?.9:.7),scuri:1,u0:top?-1:1,u1:top?L+1:L-1,sf:s});
      if(top&&vr===0){P.cono(ri(6,12),7.6);P.cono(ri(14,20),8.8);gente(7,2);}});
    panchine('plastica',3.3);lato(2+((seme>>1)&1),L=>{P.palloni(L/2+ri(9,12),3.4);P.cassa(L/2-ri(9,11),3.5);});
    if(!ZCALM&&!NV&&!WET&&(seme&4)){lato(0,()=>vivo('irrig',ri(8,16),3.4,{}));}
    if(ecc)for(const s of [0])lato(s,L=>{for(const u of [GX-11,GX+11])P.persona(u,3.6,Math.PI,'#d9d24a','#3a2a1c');});
  }else if(cat===5){   // ===== SERIE D: il comunale con la pista di atletica, due file di cartelloni =====
    fine=tn(['#8f5540','#566e8a','#7d6044'][vr]);pista(7.3,M+2,['#9c5a42','#5f7896','#8a6a4a'][vr],4,'rgba(244,234,214,.6)');
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;fila(4.7,1.05,ZBON.zona,'pvc',{scuri:1,u0:top?-1.5:.5,u1:top?L+1.5:L-.5,sf:s});if(s<2){fila(5.95,1.1,ZBON.zona,'pvc',{scuri:1,u0:-2.4,u1:L+2.4,sf:s+5});}});
    // pedane negli angoli: sabbia del lungo, cerchio del peso, ostacoli accatastati
    lato(0,L=>{const u=vr===0?ri(40,46):ri(20,26);for(let i=0;i<6;i++){g.save();g.translate(u+i*1.22+.4,-(7.9+i*.0));g.scale(1/k,1/k);zBoScr(g,''+(i+1),.7*k,.8*k,'rgba(246,240,224,.75)','A');g.restore();}});
    lato(1,L=>{const u=vr===1?-4.5:L+4.5;g.strokeStyle='rgba(246,244,234,.8)';g.lineWidth=.07;g.beginPath();g.arc(u,-4,1.07,0,7);g.stroke();ci(u,4,1,tn('#a9a79e'));});
    lato(0,L=>{for(const u of [GX-12,GX+12.6])P.persona(u,3.7,Math.PI,'#d9d24a','#3a2a1c');for(let i=0;i<3;i++){const u=vr===2?ri(4,14):ri(54,64);om(.5,c=>rc(u,9.6+i*.25,1.2,.1,c));rc(u,9.6+i*.25,1.2,.08,'#f4f1e6');}P.fotografo(GX+ri(13,17),3.9,0);});
    panchine('plastica',3.4);lato(2+((seme>>1)&1),L=>{P.palloni(L/2+ri(10,13),3.4);P.cassa(L/2-ri(10,12),3.5);});
    if(!ZCALM&&!NV&&!WET&&(seme&4))lato(0,()=>vivo('irrig',ri(52,60),3.2,{}));
  }else if(cat===6){   // ===== SERIE C: cartelloni fitti, la tribuna comincia subito =====
    fine=chiudi(11.5,'#5a5d60');const pis=STADIUM==='grande'&&vr===0;
    if(pis){pista(6.3,9.4,'#a35a44',5,'rgba(244,234,214,.6)',2);}else anello(4.4,7,tn('#8f918c'),0);
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0,v0=pis?9.5:7;tribuna(v0,s===1?.5:.72,zBoMix(c1,'#7a7f86',.5));rec('transenna',v0-.1,1.05,-M,L+M,{col:'#dfe3e6'});
      if(s!==1)striscioni(v0+.05,top?3:5);fila(4.8,1.15,ZBON.nazione,'pvc',{scuri:1,u0:top?-2:0,u1:top?L+2:L,sf:s*3});
      if(top){for(const u of [GX-10.5,GX+11.5])P.fotografo(u+ri(-.5,.5),3.9,ri(-.3,.3));for(const u of [GX-17,GX+18])P.persona(u,3.8,Math.PI,'#d9d24a','#3a2a1c');}});
    panchine('plastica',3.5,c1);lato(2+((seme>>1)&1),L=>{P.palloni(L/2+12,3.4);P.cassa(L/2-11,3.5);});
  }else if(cat===7||cat===8){   // ===== SERIE B e SERIE A: bordo pulito, girevoli o luminosi, fotografi, raccattapalle, telecamere =====
    const A_=cat===8,pis=/storico/.test(STADIUM)&&vr!==1;fine=chiudi(11.5,A_?'#3d4046':'#55585c');
    anello(2.6,4.75,tn(A_?'#2f6a3c':'#3f7a44'),0);if(A_&&!NV){for(const s of [0,1,2,3])lato(s,L=>{g.save();g.beginPath();g.rect(-4.75,-4.75,L+9.5,2.15);g.clip();g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=.5;g.beginPath();for(let u=-6;u<L+6;u+=1.6){g.moveTo(u,-2.6);g.lineTo(u+2.15,-4.75);}g.stroke();g.restore();});}
    riga(2.6,0,.05,'rgba(246,248,242,.22)');
    if(pis)pista(6.2,9.6,A_?'#8a4f44':'#9a5846',5,'rgba(244,234,214,.6)',2);else anello(4.75,7.2,tn(A_?'#5d6066':'#7d8082'),0);
    const nomi=A_?ZBON.mondo:ZBON.nazione;ZBO.led=null;
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0,v0=pis?9.7:7.2;tribuna(v0,s===1?.7:A_?.95:.84,zBoMix(c1,'#5a5f66',A_?.3:.45));rec('transenna',v0-.1,1.05,-M,L+M,{col:A_?'#c9ced4':'#dfe3e6'});if(s!==1)striscioni(v0+.05,top?4:6);
      if(A_){const f=[[top?-2.5:-1,(top?L+5:L+2),nomi[0]]];cart(f[0][0],4.8,f[0][1],1.2,nomi[0],'led');if(s!==1)ZBO.vivi.push({t:'led',s,u:f[0][0],w:f[0][1],v:4.8,h:s<2?1.2:.85});
        for(let u=f[0][0]+6;u<f[0][0]+f[0][1];u+=6)s<2?ln(u,s===1?3.6:4.8,u,s===1?4.8:6,.05,'rgba(0,0,0,.5)'):ln(u,4.8,u,5.65,.05,'rgba(0,0,0,.5)');}
      else{const F=fila(4.8,1.15,nomi,'pvc',{scuri:1,u0:top?-2:0,u1:top?L+2:L,sf:s*3});if(s!==1&&!ZCALM){let n=0;for(let i=1;i<F.length&&n<(top?4:5);i+=top?2:4,n++){const q=F[i],alt=nomi[(seme+i*5+s)%nomi.length];if(s===0)cart(q[0],4.8,q[1],1.15,q[2],'rot');ZBO.vivi.push({t:'rot',s,u:q[0],w:q[1],v:4.8,h:s<2?1.15:.85,a:q[2],b:alt[0]===q[2][0]?nomi[(seme+i*5+s+1)%nomi.length]:alt,f:n*2.3});}}}
      if(top){const xs=A_?[-15.5,-13.2,-11.4,-9.6,9.8,11.6,13.6,16]:[-12.5,-10.4,10.6,12.8];for(const d of xs){const u=GX+d+ri(-.3,.3),v=3.85+ri(-.1,.15);P.fotografo(u,v,ri(-.35,.35));if(A_&&!ZCALM)vivo('flash',u,v+.5,{});}
        for(const u of [GX-21,GX+22,GX-28,GX+29])P.seduto(u,3.9,0,'#2a2e36',A_?'#e0672a':'#d9d24a');if(A_){P.telecamera(GX-7.2,3.9,ri(-.2,.2));for(let u=-3;u<L+3;u+=A_?8.5:13)P.persona(u+ri(-1,1),6.4,0,'#d9d24a','#22252c');}}
      if(s>1){P.telecamera(L/2+ri(-1,1),3.7,0);if(A_){P.telecamera(L-16.5,3.7,0);P.telecamera(16.5,3.7,0);}for(const u of [L-9,L-26,9,26])P.seduto(u,3.9,0,'#2a2e36',A_?'#e0672a':'#d9d24a');}});
    panchine(A_?'moderna':'plastica',A_?3.4:3.5,c1);lato(2+((seme>>1)&1),L=>{P.palloni(L/2+16,3.5);P.cassa(L/2-15,3.6);P.cassa(L/2-16,3.6,'#d15f3a');});
  }
  // ================= I MONDI DELLE SFIDE =================
  else if(mondo==='vercelli'){   // 1908-22: campo nudo, steccato di assi, biciclette appoggiate, platani; un paio di réclame dipinte
    fine=chiudi(11.4,'#465a3c');macchie(.3,5.5,34,1,2.8,'rgba(126,108,72,.28)');
    for(const s of [0,1,2,3])lato(s,L=>{const top=s===0;for(let u=-7+ri(0,3);u<L+8;u+=ri(6,8))P.albero(u,9.2+ri(-.3,.5),ri(2.2,3),'#56783f');P.ghiaia(-M,L+M,7.2,7.9,'#a89e88');
      rec('legno',5.6,1.5,-5.6,L+5.6,{col:'#4a3826'});if(top){fila(5.62,.95,ZBON.vercelli,'epoca',{den:.34,u0:6,u1:62,w:5});for(let i=0;i<9;i++){const u=ri(2,66);if(Math.abs(u-GX)<5.5)continue;   // biciclette appoggiate allo steccato, viste di fianco
          g.strokeStyle='#1e1e1e';g.lineWidth=.06;for(const d of [-.52,.52]){g.beginPath();g.arc(u+d,-5.6-.36,.34,0,7);g.stroke();}g.beginPath();g.moveTo(u-.52,-5.96);g.lineTo(u-.1,-6.5);g.lineTo(u+.38,-6.5);g.lineTo(u+.52,-5.96);g.moveTo(u-.1,-6.5);g.lineTo(u+.05,-5.96);g.lineTo(u+.38,-6.5);g.moveTo(u+.38,-6.5);g.lineTo(u+.3,-6.75);g.lineTo(u+.5,-6.75);g.stroke();}
        for(let u=1;u<67;u+=ri(.7,2.6))if(R()<.7){ci(u,7.22,.17,pk(['#d9d2bf','#2a2a2a','#5a5a5a','#8a8a8a']));ci(u,7.24,.3,'rgba(20,20,20,.35)');ci(u,7.3,.14,pk(['#2a2a2a','#4a4a4a','#c9c2b0']));}}
      else gente(4.6,s===1?0:10,{cs:['#2a2a2a','#4a4a4a','#3a3a3a'],cap:'#c9c2b0'});});
    if(!ZCALM)for(let i=0;i<5;i++)ZBO.vivi.push({t:'foglia',x:ri(0,PW),y:-ri(1,4.8),f:R()*20,c:'#9a9a9a'});
  }else if(mondo==='tregua'){   // Natale 1914: terra di nessuno. Neve, crateri, reticolati, il bordo della trincea. Niente di moderno
    fine=chiudi(11.6,'#b9b9b9');
    for(const s of [0,1,2,3])lato(s,L=>{for(let i=0;i<(s<2?7:10);i++){const u=ri(-6,L+6),v=ri(2.6,10.5);if(s===0&&Math.abs(u-GX)<7&&v<5)continue;P.cratere(u,v,ri(.6,1.9));}
      // reticolati: cavalletti a croce e matasse di filo
      const v=s<2?7.4:6.2;g.strokeStyle='rgba(40,40,40,.75)';g.lineWidth=.045;g.beginPath();for(let u=-8;u<L+8;u+=.16){const y=-(v+Math.sin(u*5.2)*.22+Math.sin(u*.9)*.5);u<=-8?g.moveTo(u,y):g.lineTo(u+Math.cos(u*5.2)*.12,y);}g.stroke();
      for(let u=-8;u<L+8;u+=ri(2.2,3.2)){const y=v+Math.sin(u*.9)*.5;ln(u-.3,y-.3,u+.3,y+.3,.1,'#3a3a3a');ln(u-.3,y+.3,u+.3,y-.3,.1,'#3a3a3a');g.fillStyle='rgba(30,30,30,.2)';g.fillRect(u+.1,-y+.2,.7,.1);}
      if(s===0||s===1){   // la trincea: sacchi, tavole, fucili a fascio
        rc(-M,9.4,L+2*M,1.7,'#3f3f3f');for(let u=-M;u<L+M;u+=1.3)rc(u,9.6,1.1,1.25,pk(['#5a5a5a','#666','#515151']));for(const w of [9.1,11.05])for(let u=-M+ri(0,.5);u<L+M;u+=.78)rr(u,w,.7,.36,.14,pk(['#a8a8a8','#b9b9b9','#9a9a9a','#c4c4c4']));
        for(let i=0;i<5;i++){const u=ri(4,L-4);if(s===0&&Math.abs(u-GX)<6)continue;for(const a of [-.5,0,.5])ln(u,8.2,u+Math.sin(a)*.6,8.2+Math.cos(a)*.6+.1,.05,'#2a2a2a');}
        if(s===0)for(const u of [GX-13,GX+15,GX-27]){ci(u,9.1+.2,.42,'rgba(20,20,20,.3)');for(let i=0;i<5;i++){const a=i*1.257+.3;g.fillStyle='#3d3d3d';g.beginPath();g.moveTo(u,-9.1);g.lineTo(u+Math.cos(a)*.5,-9.1-Math.sin(a)*.5);g.lineTo(u+Math.cos(a+.6)*.3,-9.1-Math.sin(a+.6)*.3);g.fill();}ci(u,9.1,.2,'#4a4a4a');if(!ZCALM)vivo('lume',u,9.1,{f:R()*5});else ci(u,9.1,.09,'#f2f2f2');}}
      // cappotti e berretti lasciati in mucchio, una cassetta
      for(let i=0;i<4;i++){const u=ri(3,L-3),w=ri(2.2,4.6);if(s===0&&Math.abs(u-GX)<7)continue;el(u,w,ri(.4,.7),ri(.25,.4),R()*3,pk(['#4a4a4a','#5a5a5a','#3a3a3a']));if(R()<.5)rr(u+.8,w-.2,.6,.4,.04,'#7a7a7a');}});
  }else if(mondo==='highbury'){   // 1934: striscia di cenere stretta, muretto bianco, gradinate piene di berretti; nessuna réclame
    fine=chiudi(11.5,'#4a4a4a');pista(2.9,4.7,'#77736c',0,null);
    for(const s of [0,1,2,3])lato(s,L=>{P.gradoni(-M,L+M,5.6,M+.2,.97,['#3a3a3a','#555','#6a6a6a','#2a2a2a']);for(let u=-8;u<L+8;u+=ri(3.5,5))for(const v of [7.4,9.9])ln(u,v,u+1.6,v,.07,'rgba(235,235,235,.6)');rec('muro',4.7,.85,-4.7,L+4.7,{col:'#e2e2e2'});
      if(s===0)for(const u of [GX-9.5,GX+10.5]){P.seduto(u,3.9,0,'#3a3a3a');rr(u-.18,4.25,.36,.3,.04,'#1e1e1e');}});
    panchine('sedie',3.5);
  }else if(mondo==='spezia'){   // Arena di Milano, luglio 1944: pista di carbonella, muretto, macerie dei bombardamenti
    fine=chiudi(11.6,'#5a5a5a');pista(5,10.4,'#6f6a64',5,'rgba(230,230,230,.28)');
    for(const s of [0,1,2,3])lato(s,L=>{rec('muro',10.4,.8,-10.4,L+10.4,{col:'#bdbdbd'});for(let i=0;i<(s<2?3:5);i++){const u=ri(-4,L+4);P.macerie(u,ri(9,10.6),ri(.9,1.8));}
      if(s===0){P.macerie(ri(6,14),5.6,1.3);P.macerie(ri(50,60),6,1.5);P.macerie(GX+ri(-3,3),7.2,1.1);gente(11.4,9,{cs:['#3a3a3a','#555','#2a2a2a'],cap:'#8a8a8a'});for(const u of [GX-11])P.seduto(u,4,0,'#3a3a3a');}
      for(let i=0;i<3;i++){const u=ri(4,L-4);el(u,ri(5.6,9.6),ri(.5,1.4),ri(.3,.6),R(),'rgba(50,50,50,.18)');}});
    panchine('sedie',3.5);
  }else if(mondo==='napoli'){   // 1962: pista intorno, poche réclame, i fotografi col lampo
    fine=chiudi(11.6,'#666');pista(5.6,M+2,'#8a8580',5,'rgba(240,240,240,.5)');
    for(const s of [0,1,2,3])lato(s,L=>{fila(4.5,1.05,ZBON.napoli,'epoca',{den:s===0?.62:.4,scuri:1,u0:1,u1:L-1,sf:s});
      if(s===0){for(const d of [-11,-9.2,10.4]){P.seduto(GX+d,3.7,ri(-.3,.3),'#2a2a2a');if(!ZCALM)vivo('flash',GX+d,4.1,{});}for(const u of [8,60])P.persona(u,6.8,0,'#3a3a3a','#1e1e1e');}});
    panchine('plastica',3.5,'#777');
  }else if(mondo==='cagliari'){   // Amsicora 1970: pista di terra rossa, anello di cemento, muretto, poche réclame
    fine=chiudi(11.6,'#7d7a72');pista(5.3,9.3,'#b0674a',5,'rgba(244,234,214,.5)');anello(9.3,11.7,tn('#b3afa3'),5);riga(10.5,5,.06,'rgba(60,60,56,.3)');
    for(const s of [0,1,2,3])lato(s,L=>{rec('muro',11.2,.8,-M,L+M,{col:'#d6d0c0'});fila(4.4,1.05,ZBON.cagliari,'ottanta',{den:s===0?.66:.42,scuri:1,u0:1,u1:L-1,sf:s});
      if(s===0){for(const d of [-10.6,11])P.fotografo(GX+d,3.7,ri(-.3,.3));gente(10.6,5);}});
    panchine('plastica',3.5,c1);
  }else if(mondo==='milan'||mondo==='vicenza'){   // San Siro 1983 e Vicenza 1998: niente pista, tribune addosso
    const mi=mondo==='milan';fine=chiudi(11.5,mi?'#4a4d58':'#55585c');anello(mi?2.8:2.4,mi?6.3:5.2,tn(mi?'#5f7186':'#6f7f6a'),0);if(mi){anello(6.3,7.2,'#30333c',0);riga(6.3,0,.07,'rgba(230,234,240,.5)');}
    for(const s of [0,1,2,3])lato(s,L=>{const v0=mi?7.2:5.4;tribuna(v0,.97,zBoMix(c1,'#5a5f66',.4));rec('transenna',v0-.05,1.1,-M,L+M,{col:'#cfd4da'});if(s!==1)striscioni(v0+.1,s===0?4:6);
      fila(mi?4.7:3.7,1.12,mi?ZBON.ottanta:ZBON.vicenza.slice(0,4).concat(ZBON.inglese.slice(0,6)),mi?'ottanta':'pvc',{scuri:1,u0:s===0?-2:0,u1:s===0?L+2:L,sf:s*2});
      if(s===0)for(const d of mi?[-12,-10.2,10.4,12.4]:[-10.5,10.8]){P.fotografo(GX+d,mi?3.8:2.9,ri(-.3,.3));}});
    panchine('plastica',mi?3.5:2.6,c1);
  }else if(mondo==='roma'||mondo==='lazio'||mondo==='verona'||mondo==='wembley'){   // le piste: Olimpico rosso (notte e giorno), Bentegodi, la sabbia dei levrieri
    const we=mondo==='wembley',ve=mondo==='verona';fine=tn(we?'#b59a6c':ve?'#8f5a48':'#9a4a3c');
    pista(we?5.6:5.8,M+2,we?'#c2a878':ve?'#9c6450':'#a8513f',5,we?null:'rgba(247,238,220,.66)');
    if(we){riga(5.6,5,.09,'rgba(246,244,234,.8)');riga(10.6,5,.09,'rgba(246,244,234,.8)');for(const s of [0,1,2,3])lato(s,L=>{for(let u=-3;u<L+3;u+=ri(.3,.7))ln(u,ri(6,10.3),u+ri(1,3),ri(6,10.3),.05,'rgba(120,96,50,.14)');});}
    const nomi=we?ZBON.wembley:ve?ZBON.verona:ZBON.roma;
    for(const s of [0,1,2,3])lato(s,L=>{fila(4.6,1.12,nomi,we?'pvc':'ottanta',{scuri:1,u0:s===0?-2:0,u1:s===0?L+2:L,sf:s*2});
      if(s===0){for(const d of [-12.4,-10.4,10.6,12.6])P.fotografo(GX+d,3.7,ri(-.3,.3));for(const u of [GX-20,GX+21])P.seduto(u,3.8,0,'#2a2e36','#d9d24a');for(const u of [6,30,52])P.persona(u,7.2,0,'#27384a','#1e1a16');
        }
      if(ve&&NV&&s!==1){for(let u=1;u<L-1;u+=ri(3,5.5)){if(s===0&&Math.abs(u-GX)<6.5)continue;P.cumulo(u,ri(1.9,2.9),ri(.45,.75));if(R()<.4)P.pala(u+ri(.6,1),ri(2.2,2.8),ri(-.5,.5));}}});
    if(mondo==='roma'){   // finale in casa, notte: la bolgia. Curva addosso alla pista, striscioni, torce, fumo giallo e rosso, rotoli di carta dappertutto
      const gr=['#b8232a','#e9a81a','#b8232a','#e9a81a','#f4f1e6'];for(const s of [0,1,2,3])lato(s,L=>{P.gradoni(-M,L+M,9.6,M+.2,.99,s===1?['#c8202f','#f4f1e6']:gr,null,.9);rec('transenna',9.5,1.05,-M,L+M,{col:'#cfd4da'});
        if(s!==1)for(let i=0;i<(s?7:4);i++){const w=ri(5,8);P.tifo((i+.5)*L/(s?7:4)+ri(-3,3)-w/2,9.65,w,s?'':ZBOU[(seme+i)%ZBOU.length],i%2?'#b8232a':'#e9a81a',i%2?'#e9a81a':'#7a1418');}
        carta(s,L,['#f4f1e6','#f4f1e6','#e9a81a','#b8232a'],s===0?2.2:1);for(let i=0;i<L/5;i++){const u=ri(-2,L+2),v=ri(5.9,9.3);g.strokeStyle='rgba(244,241,230,.75)';g.lineWidth=.06;g.beginPath();g.moveTo(u,-v);g.bezierCurveTo(u+ri(-1,1),-v-ri(.3,1),u+ri(-1.5,1.5),-v+ri(-.4,.4),u+ri(-2.4,2.4),-v-ri(.2,1.2));g.stroke();ci(u,v,.1,'#f4f1e6');}
        if(s===0&&!ZCALM){for(const u of [GX-14,GX-5,GX+6,GX+15,GX+24,GX-25])vivo('bengala',u+ri(-1.5,1.5),ri(8.2,10.8),{f:R()*9});for(let i=0;i<7;i++)vivo('fumo',ri(2,L-2),ri(7.5,11),{c:i%2?'#e9b23a':'#d8403a',n:4,g:ri(1.6,2.6),f:R()*9});vivo('bengala',ri(8,20),6.6,{f:3});}
        if(s>1&&!ZCALM)for(let i=0;i<3;i++){vivo('bengala',ri(4,34),ri(9.8,11),{f:R()*9});vivo('fumo',ri(4,34),ri(8,11),{c:i%2?'#e9b23a':'#d8403a',n:3,g:2,f:R()*9});}});}
    panchine('plastica',3.5,c1);
  }else if(mondo==='calais'){   // 2000: campetto di provincia, ringhiera bianca, cartelli semplici, gente in piedi
    fine=chiudi(11.4,'#3d5236');for(const s of [0,1,2,3])lato(s,L=>{P.ghiaia(-M,L+M,4.6,6.4,'#aaa596');rc(-M,6.4,L+2*M,5,tn('#557a44'));
      rec('transenna',4.4,1.05,-4.4,L+4.4);fila(4.42,.95,ZBON.calais,'pvc',{den:s===0?.7:.4,scuri:1,u0:1,u1:L-1,sf:s});gente(5.2,s===1?4:s===0?12:16,{cs:['#c23a2a','#e0b92a','#2a2e36','#3a4a6a','#c9c2b0','#c23a2a']});
      if(s===0){for(let u=-6;u<L+6;u+=ri(2,3))P.cespo(u,10.6+ri(-.3,.3),ri(.7,1),'#476e38');P.fotografo(GX+10.4,3.4,.2);}});
    panchine('plastica',3,c1);
  }else if(mondo==='martin'){   // Paraguay 1999: stadio stretto, rete alta, cartelli, coriandoli e strisce di carta per terra
    fine=chiudi(11.5,'#55585c');anello(4.3,7,tn('#8a8c86'),0);
    for(const s of [0,1,2,3])lato(s,L=>{tribuna(7,.96,null);rec('rete',6.4,2.1,-M,L+M,{});fila(4.5,1.12,ZBON.martin,'pvc',{scuri:1,u0:s===0?-2:0,u1:s===0?L+2:L,sf:s*2});
      for(let i=0;i<L*3.2;i++){const u=ri(-3,L+3),v=ri(.25,6.2);if(s===0&&Math.abs(u-GX)<4.8&&v<3.6&&R()<.6)continue;gira(u,v,R()*3,()=>{g.fillStyle=pk(['#f4f1e6','#f4f1e6','#e9eef2','#d9452f','#2f66b8','#f4f1e6']);g.globalAlpha=ri(.55,.95);g.fillRect(-.09,-.04,ri(.1,.24),.07);g.globalAlpha=1;});}
      for(let i=0;i<L/3.2;i++){const u=ri(-2,L+2),v=ri(.4,4);if(s===0&&Math.abs(u-GX)<5&&v<3.8)continue;g.strokeStyle='rgba(244,241,230,.8)';g.lineWidth=.05;g.beginPath();g.moveTo(u,-v);g.bezierCurveTo(u+ri(-1,1),-v-ri(.3,1),u+ri(-1.5,1.5),-v+ri(-.4,.4),u+ri(-2,2),-v-ri(.2,1.2));g.stroke();}
      if(s===0)for(const d of [-11.5,-9.8,10,12])P.fotografo(GX+d,3.6,ri(-.3,.3));});
    panchine('plastica',3.3,c1);
  }else if(mondo==='bhutan'){   // Thimphu 2002: pista di terra, steccato di legno, il filo delle bandiere di preghiera
    fine=chiudi(11.5,'#4a5a3a');pista(4.9,9.9,'#b08a5a',5,'rgba(244,236,214,.3)');
    for(const s of [0,1,2,3])lato(s,L=>{rec('staccionata',10.2,1.2,-M,L+M,{col:'#7a5236'});gente(11,s===1?6:14,{cs:['#8a2a2a','#b8622a','#5a2a3a','#3a3f47','#c9a23a','#7a2a2a']});
      if(s!==1){const cs=['#2f66b8','#f4f1e6','#c23a2a','#2f8a4a','#e9c22a'];for(let u=2;u<L-4;u+=13){for(const q of [u,u+11]){om(2.4,c=>ci(q,4.35,.08,c));ci(q,4.35,.09,'#6a4a2c');}ln(u,4.35,u+11,4.35,.03,'rgba(240,240,235,.75)');
          if(ZCALM)for(let i=0;i<19;i++){g.fillStyle=cs[i%5];g.fillRect(u+.5+i*.54,-4.35,.4,.3);}else vivo('prece',u+.5,4.35,{n:19,cs,f:u});}}
      if(s===0)P.fotografo(GX+10.5,3.5,.2);});
    panchine('sedie',3.4);
  }else if(mondo==='scilly'){   // Garrison Field: erba ruvida, muretti a secco, ginestre, scogli e mare; piove sempre
    fine=chiudi(11.7,'#5f7f86');
    for(const s of [0,1,2,3])lato(s,L=>{const mare=s===0||s===3;rc(-M,7,L+2*M,5.2,mare?'#6a6f66':'#4f6a40');
      if(mare){rc(-M,9.6,L+2*M,2.6,'#5f7f86');for(let u=-M;u<L+M;u+=ri(.8,1.7)){el(u,ri(8.2,9.5),ri(.5,1.1),ri(.35,.7),R()*3,pk(['#5a5d58','#6f726a','#4a4d4a','#7d8078']));}for(let u=-M;u<L+M;u+=ri(1.2,2.6))el(u,9.8+ri(0,.5),ri(.5,1.2),.16,0,'rgba(236,244,244,.65)');if(!ZCALM)for(const u of [ri(6,20),ri(28,44),ri(50,L-6)])vivo('spruzzo',u,9.7,{f:R()*7});}
      else for(let u=-8;u<L+8;u+=ri(1.6,3)){P.cespo(u,ri(7.6,11),ri(.6,1.2),'#4f6f3c');if(R()<.5)for(let i=0;i<4;i++)ci(u+ri(-.5,.5),ri(7.6,11),.09,'#d9c23a');}
      for(let i=0;i<L*1.6;i++){const u=ri(-5,L+5),v=ri(.3,6);if(s===0&&Math.abs(u-GX)<5&&v<3.8)continue;g.strokeStyle=R()<.5?'rgba(40,70,36,.4)':'rgba(170,190,120,.35)';g.lineWidth=.05;g.beginPath();g.moveTo(u,-v);g.lineTo(u+ri(-.12,.12),-v-ri(.2,.42));g.moveTo(u+.1,-v);g.lineTo(u+.24,-v-ri(.15,.3));g.stroke();}
      const c=s===2?ri(20,40):-99;if(c>0){P.sassi(-6,c-1.2,6.2,.8);P.sassi(c+1.2,L+6,6.2,.8);ln(c-1.2,6.6,c+.9,7.6,.1,'#6a5236');}else P.sassi(-6.4,L+6.4,6.2,.8);
      for(let i=0;i<(s<2?4:6);i++){const u=ri(2,L-2),v=ri(1.6,5.4),rx=ri(.6,1.5);if(s===0&&Math.abs(u-GX)<6.5&&v<4)continue;P.pozza(u,v,rx,rx*ri(.35,.55),ri(-.3,.3));if(!ZCALM&&i<2)vivo('onda',u,v,{r:rx*.7,f:R()*3});}
      if(s===0){P.bici(ri(8,16),5.9,ri(-.1,.1));P.bici(ri(50,58),5.9,ri(-.1,.1));for(const u of [ri(22,26),ri(44,48)])rr(u,5.3,.9,.5,.2,pk(['#27384a','#7a2e22']));gente(5.4,3,{cs:['#c9a23a','#2f5a8a','#c23a2a']});}});
  }else if(mondo==='istanbul'){   // Atatürk, 25 maggio 2005: catino enorme con la pista, notte, una curva rossa che fuma, coriandoli
    arena({pista:'#9a5846',v0:10.2,nomi:ZBON.mondo,st:'pvc',cs:['#c8202f','#c8202f','#f4f1e6'],csL:{1:['#c8202f','#16181d','#f4f1e6']},q:.85,tifo:1,fumo:[['#d8323a',5]],beng:3,lampi:1,cori:['#f4f1e6','#f4f1e6','#c8202f','#e9eef2','#d9c24a'],coriD:.9,fine:'#3a3d48'});
  }else if(mondo==='amsterdam'){   // Amsterdam, 29 giugno 2000: arancione dappertutto, tribune addosso, sera
    arena({run:'#3f7a44',v0:6.6,nomi:ZBON.mondo,st:'pvc',cs:['#f07a1a','#f58a2a','#e86a10','#f4f1e6'],csL:{1:['#2f66b8','#f4f1e6','#2f66b8']},q:.92,sed:'#f07a1a',tifo:1,fumo:[['#f58a2a',2]],lampi:1,fine:'#4a3a2e'});
  }else if(mondo==='napoli90'){   // San Paolo, 3 luglio 1990: notte d'estate, pista, réclame di fine anni Ottanta
    arena({pista:'#a8553f',v0:10.2,nomi:ZBON.ottanta,st:'ottanta',cs:['#2f66b8','#7fb0e0','#f4f1e6'],q:.6,tifo:1,beng:2,lampi:1,pan:'plastica',fine:'#3d4250'});
  }else if(mondo==='monaco'||mondo==='sanmarino'||mondo==='leicester'){   // arene moderne: nastro luminoso, tribune strette
    const le=mondo==='leicester';arena({run:le?'#2f6a3c':'#2a5f38',v0:le?6.4:7,nomi:le?ZBON.inglese:ZBON.mondo,st:'led',cs:le?['#2f5fb8','#2f5fb8','#f4f1e6']:[c1,c2,c1],q:le?.85:.7,sed:le?'#2f5fb8':c1,tifo:1,lampi:1,fine:le?'#2a3550':'#3d4046',fumo:mondo==='monaco'?[['#e9e6dc',2]]:null});
  }else if(mondo==='torino'){   // Torino 2006-07: stadio senza più pista, inverno, cappotti scuri
    arena({run:'#4f7a50',v0:6.8,nomi:ZBON.nazione,st:'pvc',cs:['#f4f1e6','#16181d','#16181d'],q:.42,tifo:1,pan:'plastica',fine:'#4a4d52',extra:(s,L)=>{if(!NV)for(let i=0;i<L/6;i++)el(ri(0,L),ri(.4,4.4),ri(1,2.4),ri(.5,1),0,'rgba(235,242,246,.1)');}});
  }else if(mondo==='udine'){   // Udine, agosto 2012: la pista intorno, sera d'estate
    arena({pista:'#9a5a48',v0:10,nomi:ZBON.nazione,st:'pvc',cs:['#f4f1e6','#16181d','#f4f1e6'],q:.6,tifo:1,lampi:1,pan:'plastica',fine:'#444850'});
  }else if(mondo==='palermo'){   // Palermo, 1 marzo 2009: derby al sole, fumo rosa e arancione
    arena({run:'#4a8046',v0:7,nomi:ZBON.nazione,st:'pvc',cs:['#f2a0b8','#16181d','#f2a0b8'],csL:{1:['#c8202f','#2f66b8','#c8202f']},q:.8,sed:'#f2a0b8',tifo:1,fumo:[['#f29ab4',3],['#f08a3a',2]],beng:1,pan:'plastica',cori:['#f2a0b8','#f4f1e6','#f2a0b8'],coriD:.5,fine:'#6a5d58'});
  }else if(mondo==='coffs'){   // Coffs Harbour, 11 aprile 2001: campetto con la ringhiera, palme, l'oceano in fondo
    fine=chiudi(11.7,'#3f86a8');for(const s of [0,1,2,3])lato(s,L=>{const mare=s===0;rc(-M,6,L+2*M,6.2,tn('#5f8f4a'));if(mare){rc(-M,8.6,L+2*M,1.6,'#e3d3a2');rc(-M,10,L+2*M,2.2,'#3f86a8');for(let u=-M;u<L+M;u+=ri(1.5,3.2))el(u,10.1+ri(0,.3),ri(.8,1.8),.14,0,'rgba(240,248,248,.75)');if(!ZCALM)for(const u of [ri(8,22),ri(30,44),ri(52,L-4)])vivo('onda',u,10.6,{r:2.4,f:R()*3});}
      for(let u=-6+ri(0,4);u<L+6;u+=ri(6,10))palma(u,(mare?7.3:8.6)+ri(-.5,.5),ri(1.5,2.1));rec('transenna',4.5,1.05,-4.5,L+4.5);fila(4.52,.95,ZBON.coffs,'pvc',{den:mare?.75:.4,scuri:1,u0:1,u1:L-1,sf:s});gente(5.3,s===1?5:mare?12:16,{cs:['#e9c22a','#2f8a4a','#2f66b8','#f4f1e6','#c23a2a']});
      if(mare){P.fotografo(GX+10.4,3.5,.2);for(let i=0;i<5;i++)P.sedia(ri(48,60),5.6+ri(0,.5),ri(2.8,3.4));}});
    panchine('plastica',3.2,c1);
  }else if(mondo==='castel'){   // il paese di montagna in Serie B: muretto, lamiere, abeti, la neve spalata a mucchi
    fine=chiudi(11.5,'#3a4a3a');const gs=2+(seme&1);for(const s of [0,1,2,3])lato(s,L=>{P.ghiaia(-M,L+M,5.5,7,'#aeb0aa');if(s===gs||s===0)P.gradoni(s?6:-2,s?L-6:L+2,7,11.4,.8,[c1,c2,'#c23a2a'],null,.5);else for(let u=-7;u<L+8;u+=ri(3.4,5))P.albero(u,9.4+ri(-.6,.8),ri(1.3,1.9),pk(['#2f5238','#355a3c','#2a4a34']));
      rec('muro',5.3,.95,-5.3,L+5.3);fila(4.5,1.1,ZBON.zona.concat(ZBON.nazione.slice(0,5)),'pvc',{scuri:1,u0:s===0?-1:1,u1:s===0?L+1:L-1,sf:s*2});
      if(s!==1)for(let u=1.5;u<L-1;u+=ri(4,7)){if(s===0&&Math.abs(u-GX)<6.5)continue;P.cumulo(u,ri(2.2,3.2),ri(.45,.75));if(R()<.35)P.pala(u+ri(.6,1),ri(2.4,3),ri(-.5,.5));}if(s===0)fotografi([-10.5,10.8],3.9);});
    panchine('plastica',3.5,c1);
  }else if(mondo==='crotone'){   // Crotone 2016-17: stadio piccolo di Serie A, sole, le biciclette appoggiate
    fine=chiudi(11.5,'#5a5d60');anello(4.5,6.8,tn('#8f918c'),0);for(const s of [0,1,2,3])lato(s,L=>{P.gradoni(-M,L+M,6.8,M+.2,.9,['#c8202f','#27408a','#c8202f'],null,.75);rec('transenna',6.7,1.05,-M,L+M,{col:'#dfe3e6'});if(s!==1)striscioni(6.85,s?5:3);
      fila(4.8,1.15,ZBON.nazione,'pvc',{scuri:1,u0:s===0?-2:0,u1:s===0?L+2:L,sf:s*3});if(s===0){fotografi([-12.5,-10.4,10.6,12.8],3.85,1);for(const u of [15,17.2,54,56.4,58])P.bici(u+ri(-.3,.3),3.7,1.57+ri(-.3,.3));}if(s>1)P.telecamera(L/2,3.7,0);});
    panchine('plastica',3.5,c1);
  }else if(mondo==='conifa'){   // Londra 2018, il Mondiale di Nessuno: campi dei dilettanti, ringhiera, bandierine di nazioni improbabili
    fine=chiudi(11.4,'#3d5236');for(const s of [0,1,2,3])lato(s,L=>{P.ghiaia(-M,L+M,4.6,6.2,'#a8a498');rc(-M,6.2,L+2*M,6,tn('#557a44'));if(s===2+(seme&1))P.gradoni(18,L-18,6.4,9.8,.7,['#c23a2a','#e9c22a','#2f8a4a','#2f66b8'],null,.6);else for(let u=-6;u<L+6;u+=ri(4,7))P.albero(u,9.6+ri(-.5,.6),ri(1.8,2.6),'#4a7340');
      rec('transenna',4.4,1.05,-4.4,L+4.4);fila(4.42,.95,ZBON.inglese,'lamiera',{den:s===0?.6:.35,scuri:1,u0:1,u1:L-1,sf:s});gente(5.2,s===1?5:s===0?14:18,{cs:['#c23a2a','#e0b92a','#2f8a4a','#3a4a6a','#c9c2b0','#7a3a8a','#e07a2a']});
      if(s!==1){const cs=['#c23a2a','#f4f1e6','#2f8a4a','#e9c22a','#2f66b8','#16181d','#e07a2a'];for(let u=3;u<L-12;u+=24){for(const q of [u,u+10]){ci(q,6.3,.09,'#e9e9e2');}ln(u,6.3,u+10,6.3,.03,'rgba(240,240,235,.75)');if(ZCALM)for(let i=0;i<17;i++){g.fillStyle=cs[i%7];g.fillRect(u+.5+i*.54,-6.3,.4,.3);}else vivo('prece',u+.5,6.3,{n:17,cs,f:u});}}});
    panchine('plastica',3,c1);
  }else{fine=chiudi(11.6,'#3a5032');}
  if(mondo!=='tregua'&&mondo!=='scilly'&&mondo!=='zaire')pioggiaPozze(lv<3&&!mondo?9:5,1.2,4.2);
  // bandierine d'angolo (non a Natale del '14: lì ci sono i berretti)
  if(mondo!=='tregua')for(const [x,y] of [[0,0],[PW,0],[0,PL],[PW,PL]])bandierina(x,y);
  // l'ultimo metro sfuma nel colore che continua fuori dall'immagine
  sfuma(10.6,11.6,fine);anello(11.6,M+3,fine,0);
  // grana leggera anche sul bordo, come sull'erba
  if(typeof GRAINPAT!=='undefined'&&GRAINPAT){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='overlay';g.globalAlpha=.2;g.fillStyle=GRAINPAT;const a=Math.round(M*k),w=g.canvas.width,h=g.canvas.height;g.fillRect(0,0,w,a);g.fillRect(0,h-a,w,a);g.fillRect(0,a,a,h-2*a);g.fillRect(w-a,a,a,h-2*a);}
  g.restore();T.edge=fine;ZBO.ok=1;ZBO.bn=BN;ZBO.nomi=nomiLed||ZBON.mondo;ZBO.tex={};ZBO.ms=performance.now()-t0;
}

// ---------- le poche cose che si muovono: disegnate sopra al campo, sotto a giocatori e pallone ----------
function zBoTela(nm,w,h,kk){   // faccia di un cartellone, pronta: per i girevoli e i luminosi
  const key=nm[0]+'|'+Math.round(w*10)+'|'+Math.round(h*10),T_=ZBO.tex;if(T_[key])return T_[key];const c=document.createElement('canvas');c.width=Math.round(w*kk);c.height=Math.round(h*kk);const g=c.getContext('2d');
  g.fillStyle=ZBO.bn?zBoGr(nm[1]):nm[1];g.fillRect(0,0,c.width,c.height);g.fillStyle='rgba(255,255,255,.2)';g.fillRect(0,0,c.width,1.5);g.translate(c.width/2,c.height/2);zBoScr(g,nm[0],(w-.5)*kk,h*.78*kk,ZBO.bn?zBoGr(nm[2]):nm[2],nm[3]);return T_[key]=c;}
function zBoNastro(L_,h,kk){   // il nastro luminoso della Serie A: tutti i nomi in fila, scorre piano
  const T_=ZBO.tex;if(T_.led)return T_.led;const N=ZBO.nomi,c=document.createElement('canvas'),g=c.getContext('2d');g.font=zBoFont('L',h*.74*kk);let w=0;const ws=N.map(n=>{g.font=zBoFont(n[3],h*.74*kk);const m=g.measureText(n[0]).width+3.4*kk;w+=m;return m;});
  c.width=Math.min(4096,Math.ceil(w));c.height=Math.round(h*kk);const q=c.width/w;let x=0;g.textBaseline='alphabetic';N.forEach((n,i)=>{const m=ws[i]*q;g.fillStyle=n[1];g.fillRect(x,0,m+1,c.height);g.save();g.translate(x+m/2,c.height/2);zBoScr(g,n[0],m-1.6*kk*q,h*.74*kk,n[2],n[3]);g.restore();x+=m;});
  g.globalAlpha=.16;g.fillStyle='#000';for(let y=0;y<c.height;y+=3)g.fillRect(0,y,c.width,1);g.globalAlpha=1;return T_.led={c,w:c.width/kk};}
function zBoVivo(){if(!ZBO.ok||!ZBO.vivi.length)return;try{zBoVivo0();}catch(e){ZBO.vivi=[];if(typeof showErr==='function')showErr('bordo',e);}}
function zBoVivo0(){
  const V=ZBO.vivi,t=anim,vh=H/S,hw=W/(2*S),rm=Math.max(vh,W/S)*.75,cxm=camX,cym=camTop+vh/2,gr=ZBO.bn?zBoGr:(c=>c);
  const visto=(x,y,m)=>camRot?Math.abs(x-cxm)<rm+m&&Math.abs(y-cym)<rm+m:x>camX-hw-m&&x<camX+hw+m&&y>camTop-m&&y<camTop+vh+m;
  const wxv=(typeof wind!=='undefined'&&wind)?wind:{x:0,y:0,val:0},wa=Math.atan2(wxv.y||0,wxv.x||.001),wv=Math.min(1,(wxv.val||0)/6);
  const lat=(s,fn)=>{ctx.save();const o=s===0?[0,0]:s===1?[PW,PL]:s===2?[0,PL]:[PW,0];ctx.translate(wx(o[0]),wy(o[1]));ctx.rotate([0,Math.PI,-Math.PI/2,Math.PI/2][s]);ctx.scale(S,S);fn();ctx.restore();};
  for(let i=0;i<V.length;i++){const o=V[i];
    if(o.t==='band'){if(!visto(o.x,o.y,1))continue;const x=wx(o.x),y=wy(o.y),a=(wv>.05?wa:.5)+Math.sin(t*(2.2+wv*4)+o.x)*(.25+.2*wv),l=(.5+.12*Math.sin(t*5+o.y))*S,c=Math.cos(a),s=Math.sin(a);
      ctx.fillStyle=o.c;ctx.beginPath();ctx.moveTo(x,y-.1*S);ctx.lineTo(x+c*l-s*.06*S,y+s*l*.8);ctx.lineTo(x,y+.14*S);ctx.fill();ctx.fillStyle='#f7f3e3';ctx.beginPath();ctx.arc(x,y,Math.max(1.2,.07*S),0,7);ctx.fill();}
    else if(o.t==='led'){if(o.s===0?camTop>-3.5:o.s===1?camTop+vh<PL+3.5:!camRot&&hw<PW/2+3)continue;const N=zBoNastro(o.w,1.2,Math.min(44,Math.max(20,S*dpr*1.15))),sc=(t*1.35+o.s*17)%N.w;
      lat(o.s,()=>{const h=o.h,y=-o.v-h;ctx.save();ctx.beginPath();ctx.rect(o.u,y,o.w,h);ctx.clip();if(o.s>1){ctx.translate(o.u+o.w/2,y+h/2);ctx.rotate(Math.PI);ctx.translate(-(o.u+o.w/2),-(y+h/2));}
        // solo il pezzo che si vede
        let a0=o.u,a1=o.u+o.w;if(o.s===0){a0=Math.max(a0,camRot?-6:camX-hw-1);a1=Math.min(a1,camRot?40:camX+hw+1);}
        for(let x=o.u-sc+Math.floor((a0-o.u+sc)/N.w)*N.w;x<a1;x+=N.w)ctx.drawImage(N.c,x,y,N.w,h);ctx.restore();ctx.fillStyle='rgba(255,255,255,.1)';ctx.fillRect(o.u,y,o.w,h*.08);});}
    else if(o.t==='rot'){if(o.s===0?camTop>-3.5:!camRot&&hw<PW/2+3)continue;const P_=9,u=((t+o.f)%(2*P_))/P_,ph=u%1,kk=Math.min(44,Math.max(20,S*dpr*1.15)),A=zBoTela(u<1?o.a:o.b,o.w,1.15,kk),B=ph>.94?zBoTela(u<1?o.b:o.a,o.w,1.15,kk):null;
      lat(o.s,()=>{const h=o.h,y=-o.v-h;if(o.s>1){ctx.translate(o.u+o.w/2,y+h/2);ctx.rotate(Math.PI);ctx.translate(-(o.u+o.w/2),-(y+h/2));}ctx.drawImage(A,o.u,y,o.w,h);
        if(B){const q=(ph-.94)/.06,n=Math.max(4,Math.round(o.w/.5)),sw=o.w/n;for(let j=0;j<n;j++){const ww=sw*q;ctx.drawImage(B,(j*sw+(sw-ww)/2)/o.w*B.width,0,ww/o.w*B.width,B.height,o.u+j*sw+(sw-ww)/2,y,ww,h);}}});}
    else if(o.t==='flash'){const n=Math.floor(t*2.2),hsh=hash2(n,i*7+3);if(hsh>.035)continue;const f=t*2.2-n;if(f>.16||!visto(o.x,o.y,1))continue;const x=wx(o.x),y=wy(o.y),r=(.5+1.6*f/.16)*S;ctx.save();ctx.globalAlpha=.85*(1-f/.16);ctx.fillStyle='#ffffff';ctx.beginPath();ctx.arc(x,y,r*.35,0,7);ctx.fill();ctx.globalAlpha*=.4;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();ctx.restore();}
    else if(o.t==='gatto'){const per=70,u=((t+o.f)%per)/per;let x,se=0,dir=1;if(u<.42)x=-6+u/.42*46;else if(u<.6){x=40;se=1;}else{x=40+(u-.6)/.4*36;}if(!visto(x,o.y,1))continue;const px=wx(x),py=wy(o.y),k_=S,b=se?0:Math.sin(t*9)*.03*k_;
      ctx.fillStyle='rgba(12,26,18,.22)';ctx.beginPath();ctx.ellipse(px+.1*k_,py+.1*k_,(se?.2:.3)*k_,.13*k_,0,0,7);ctx.fill();ctx.fillStyle=o.c;ctx.beginPath();ctx.ellipse(px,py,(se?.19:.28)*k_,.12*k_,0,0,7);ctx.fill();ctx.beginPath();ctx.arc(px+(se?.12:.3)*k_,py-(se?.12:0)*k_+b,.1*k_,0,7);ctx.fill();
      ctx.strokeStyle=o.c;ctx.lineWidth=Math.max(1,.05*k_);ctx.lineCap='round';ctx.beginPath();ctx.moveTo(px-(se?.16:.26)*k_,py);ctx.quadraticCurveTo(px-.45*k_,py+(se?.2:Math.sin(t*3)*.12)*k_,px-(se?.1:.5)*k_,py+(se?.22:-.14+Math.sin(t*3)*.08)*k_);ctx.stroke();}
    else if(o.t==='gallina'){if(!visto(o.x,o.y,1))continue;const ph=(t*.5+o.f)%6,bx=o.x+(ph<2?Math.sin(ph*1.57)*.5:ph<4?.5-(ph-2)*.4:-.3+(ph-4)*.15),px=wx(bx),py=wy(o.y),k_=S,be=Math.max(0,Math.sin(t*7+o.f*3))*(ph>4?1:.2)*.08*k_;
      ctx.fillStyle='rgba(12,26,18,.2)';ctx.beginPath();ctx.ellipse(px+.07*k_,py+.07*k_,.2*k_,.13*k_,0,0,7);ctx.fill();ctx.fillStyle=o.c;ctx.beginPath();ctx.ellipse(px,py,.19*k_,.13*k_,0,0,7);ctx.fill();ctx.beginPath();ctx.arc(px+.17*k_+be,py-.02*k_,.07*k_,0,7);ctx.fill();ctx.fillStyle='#c23a2a';ctx.fillRect(px+.15*k_+be,py-.08*k_,.05*k_,.05*k_);}
    else if(o.t==='panno'){if(!visto(o.x,o.y,2))continue;const px=wx(o.x),py=wy(o.y),sw=1+.16*Math.sin(t*(1.6+wv*3)+o.f),h=(.24+.1*Math.sin(t*(1.6+wv*3)+o.f+1))*S;ctx.fillStyle='rgba(12,26,18,.2)';ctx.fillRect(px+.2*S,py+.14*S,o.w*S,h);ctx.fillStyle=o.c;ctx.fillRect(px,py-.02*S,o.w*S*sw*.94,h);}
    else if(o.t==='prece'){if(!visto(o.x,o.y,12))continue;ctx.save();ctx.translate(wx(o.x),wy(o.y));ctx.rotate(o.a);for(let j=0;j<o.n;j++){ctx.fillStyle=gr(o.cs[j%o.cs.length]);ctx.fillRect(j*.54*S,0,.4*S,(.3+.09*Math.sin(t*(3+wv*4)+o.f+j*.7))*S);}ctx.restore();}
    else if(o.t==='foglia'){const sp=.25+wv*1.4,x=((o.x+t*sp*Math.cos(wa)+o.f*3)%(PW+8)+PW+8)%(PW+8)-4,y=o.y+Math.sin(t*.7+o.f)*.5;if(!visto(x,y,1))continue;ctx.save();ctx.translate(wx(x),wy(y));ctx.rotate(t*1.3+o.f);ctx.fillStyle=o.c;ctx.beginPath();ctx.ellipse(0,0,.14*S,.07*S,0,0,7);ctx.fill();ctx.restore();}
    else if(o.t==='fumo'||o.t==='bengala'){if(!visto(o.x,o.y,6))continue;const be=o.t==='bengala',px=wx(o.x),py=wy(o.y);if(be){const pu=.75+.25*Math.sin(t*11+o.f*5)*Math.sin(t*4.3+o.f);ctx.save();ctx.globalCompositeOperation='lighter';const r=2.6*S;ctx.fillStyle=zRag(ctx,px,py,r,[[0,'rgba(255,90,50,'+(.55*pu).toFixed(3)+')'],[.3,'rgba(255,60,40,'+(.22*pu).toFixed(3)+')'],[1,'rgba(255,40,30,0)']]);ctx.fillRect(px-r,py-r,2*r,2*r);ctx.fillStyle='rgba(255,235,210,'+pu.toFixed(2)+')';ctx.beginPath();ctx.arc(px,py,.13*S,0,7);ctx.fill();ctx.restore();}
      const n=be?4:(o.n||3),gq=o.g||1;for(let j=0;j<n;j++){const u=((t*(be?.16:.22)/Math.sqrt(gq)+j/n+(o.f||0)*.1)%1),r=(.3+u*(be?2.4:1.3))*S*gq,dx=(Math.cos(wa)*(.6+wv*2.5)+.3)*u*2.2*S,dy=(Math.sin(wa)*(.6+wv*2.5)-.5)*u*2.2*S;ctx.globalAlpha=(be?.22:o.c?.26:.3)*(1-u)*Math.min(1,u*6);ctx.fillStyle=be?'#e9c9c0':ZBO.bn?'#ddd':(o.c||'#e9e6dc');ctx.beginPath();ctx.arc(px+dx,py+dy,r,0,7);ctx.fill();}ctx.globalAlpha=1;}
    else if(o.t==='lume'){if(!visto(o.x,o.y,2))continue;const px=wx(o.x),py=wy(o.y),pu=.7+.3*Math.sin(t*9+o.f)*Math.sin(t*5.1+o.f*2);ctx.save();ctx.globalAlpha=.5*pu;ctx.fillStyle='#ffffff';ctx.beginPath();ctx.arc(px,py,.5*S,0,7);ctx.fill();ctx.globalAlpha=1;ctx.beginPath();ctx.arc(px,py,.09*S,0,7);ctx.fill();ctx.restore();}
    else if(o.t==='onda'){if(!visto(o.x,o.y,2))continue;const u=((t*.6+o.f)%1),px=wx(o.x+Math.sin(o.f*9+Math.floor(t*.6+o.f))*o.r*.5),py=wy(o.y);ctx.strokeStyle='rgba(235,242,246,'+(.5*(1-u)).toFixed(2)+')';ctx.lineWidth=1;ctx.beginPath();ctx.ellipse(px,py,(.1+u*.5)*o.r*S,(.05+u*.25)*o.r*S,0,0,7);ctx.stroke();}
    else if(o.t==='spruzzo'){if(!visto(o.x,o.y,3))continue;const u=((t*.14+o.f)%1);if(u>.3)continue;const q=u/.3,px=wx(o.x),py=wy(o.y);ctx.fillStyle='rgba(240,246,246,'+(.7*(1-q)).toFixed(2)+')';for(let j=0;j<8;j++){const a=j*.785+o.f;ctx.beginPath();ctx.arc(px+Math.cos(a)*q*(1+.4*(j&1))*S,py+Math.sin(a)*q*(1+.4*(j&1))*S,(.1+.12*(1-q))*S,0,7);ctx.fill();}}
    else if(o.t==='irrig'){if(!visto(o.x,o.y,7))continue;const px=wx(o.x),py=wy(o.y),a=t*.9;ctx.fillStyle='#30343a';ctx.beginPath();ctx.arc(px,py,.1*S,0,7);ctx.fill();ctx.fillStyle='rgba(235,245,250,.6)';for(let j=1;j<10;j++){const r=j*.55*S,aa=a-j*.07;ctx.beginPath();ctx.arc(px+Math.cos(aa)*r,py+Math.sin(aa)*r,(.04+j*.012)*S,0,7);ctx.fill();}}
  }
}
