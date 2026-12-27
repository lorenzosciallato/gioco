// ================= LE LOCANDINE: la scheda di ogni sfida e' il manifesto di quel giorno =================
// il posto riempie lo schermo ed e' vivo; il titolo sta nel cielo, dietro lo stadio; il traguardo e la storia sono oggetti di quel mondo.
// Si muovono solo posizione e trasparenza; chiusa la scheda non resta acceso niente.
// ---- i mondi dipinti: altezza del disegno, dove comincia il primo piano, dove affonda il titolo, fin dove arriva il ritaglio
const ZLOK={bhutan:[1896,0.6044,0.6181,0.7099],cagliari:[1800,0.7,0.7044,0.7956],calais:[1648,0.6456,0.7294,0.8228],highbury:[1817,0.7258,0.7412,0.8128],lazio:[1877,0.6503,0.6567,0.822],martin:[1838,0.7867,0.7998,0.889],milan:[1843,0.7343,0.7679,0.8557],napoli:[1571,0.6756,0.6845,0.7723],roma:[1885,0.5977,0.6008,0.8004],spezia:[1583,0.7538,0.7841,0.899],tregua:[1762,0.5267,0.5687,0.6844],vercelli:[1756,0.7449,0.7688,0.8929],verona:[1571,0.5216,0.5318,0.6298],vicenza:[1493,0.7346,0.7614,0.8727],wembley:[1552,0.5992,0.674,0.8479],zaire:[1755,0.5968,0.6088,0.8405],scilly_alto:[1920,0,.3,0]},
// ---- gli stadi della carriera, col cielo trasparente: larghezza, dove affonda il titolo
 ZLOS={mln2005:[1285,0.125],ita2000:[919,0.083],ita1990:[1285,0.097],int2025:[919,0.083],lei2016:[1285,0.171],jvn2007:[1285,0.129],frz2004:[1285,0.093],crn2017:[1285,0.137],ctn2009:[1285,0.152],cnf2018:[1131,0.209],rig2026:[919,0.083],sma2001:[1131,0.166],udn2013:[1285,0.138],smr2030:[1189,0.246]},
// ---- il cielo di quel giorno: colori, luce sullo stadio, veli che si muovono, prato
 ZLOC={istanbul:['#060a22,#151b4c 58%,#43306e','brightness(.5) saturate(.85)',[['gl',9,70,'e8eeff'],['gl',91,70,'e8eeff'],['fl'],['po']],'#1f4a35',1],
  amsterdam:['#e85a12,#ff962b 52%,#ffd684','sepia(.4) saturate(1.5) hue-rotate(-14deg) brightness(.92)',[['fu',20,80,2.4,'ff8a1e'],['fu',72,82,2.2,'ff7410'],['po']],'#3d7a3a'],
  napoli90:['#08153f,#1a3a86 60%,#6172c4','brightness(.58) saturate(.9)',[['gl',8,72,'fff0c8'],['gl',92,72,'fff0c8'],['fl'],['po']],'#215238',1],
  monaco:['#0b1836,#1d4a76 56%,#e98d5e','brightness(.7) saturate(.9)',[['nu',20,.5,'f2b08a'],['gl',50,74,'ffe9c0'],['fl']],'#24573a'],
  leicester:['#34435f,#8187ab 56%,#f1b9a1','brightness(.8) saturate(.85)',[['nu',18,.7,'f3c0b4'],['nu',36,.5,'d9c4d4'],['ri',.3]],'#2f6a3e'],
  grigio:['#8e98a3,#c3c9cf 60%,#e4e6e8','grayscale(1) contrast(1.06)',[['ne',34,.8],['ne',60,.6]],'#6c6f6c'],
  toscana:['#35266f,#8a54a6 52%,#f3a36c','brightness(.86) sepia(.18)',[['nu',20,.6,'f6b7a0'],['po']],'#356b3a'],
  mare:['#2c8ad2,#7ac2ee 60%,#dbeff8','',[['nu',14,.95,'fdfaf0'],['nu',34,.6,'fdfaf0']],'#4f9a4a'],
  sicilia:['#2478cc,#82c0ea 62%,#f6e2ba','saturate(1.1)',[['nu',16,.9,'fff6e2'],['po']],'#58a04c'],
  londra:['#7890a8,#b6c6d1 60%,#e4e8e4','saturate(.8)',[['nu',12,.8,'eef1f1'],['nu',30,.7,'e3e8ea']],'#5a9450'],
  notte:['#040506,#10131b 60%,#1e2331','brightness(.42) saturate(.55)',[['gl',12,66,'ffffff'],['gl',88,66,'ffffff'],['fl']],'#173a29',1],
  console:['#0f3454,#2a7f9c 56%,#9cdac8','saturate(1.25) contrast(1.08)',[['nu',16,.7,'c9f2e6']],'#3f8f52'],
  alpi:['#243c76,#6a8dc4 56%,#f4caa2','brightness(.86)',[['nu',22,.6,'f6d3b6'],['gl',50,76,'fff0d0']],'#2f6a3e'],
  monte:['#469fde,#9dcff0 60%,#eef6fb','',[['nu',12,.95,'ffffff'],['nu',30,.6,'ffffff']],'#4f9a4a']},
// ---- ogni sfida: posto · carattere · colore e ombra del titolo · effetto · lato del premio · oggetto della storia · tabellone · inchiostro dei testi piccoli · numero grande
 ZLOX={sas1914:['w:tregua','"Pirata One"','#151515','#f1f1ee','st','c','lettera','assi','#1b1b1b','3–2'],
  vrc1922:['w:vercelli','Limelight','#f4f3ee','#141414','om','d','giornale','ott','#f4f3ee','7'],
  ita1934:['w:highbury','"League Spartan"','#f2f1ec','#0e0e0e','ri','c','pizza','mar','#f2f1ec','0–3'],
  spz1944:['w:spezia','"Stardos Stencil"','#b3201d','#101010','st','s','giornale','cas','#151515',''],
  npl1962:['w:napoli','"Playfair Display"','#fafaf6','#0c0c0c','om','d','tv62','l62','#111',''],
  cgl1970:['w:cagliari','"Abril Fatface"','#fff6dc','#8a2f22','ri','s','cartolina','t70','#fff6dc',''],
  zai1974:['w:zaire','Chango','#ffe45c','#1f6b45','ri','d','tv74','t74','#fff8dc','0–3'],
  mln1983:['w:milan','"Racing Sans One"','#fff7ee','#b81f2d','ri','c','televideo','t82','#fff7ee','55'],
  rmn1984:['w:roma','"Bowlby One"','#ffd34d','#8e1f2f','ri','c','biglietto','t82','#ffe9b0',''],
  vrn1985:['w:verona','"Alfa Slab One"','#f0cf3c','#24509c','ri','s','televideo','t82','#16305e',''],
  laz1987:['w:lazio','"Bebas Neue"','#ffffff','#2f7299','ri','d','rosa','t82','#ffffff','−9'],
  smd1992:['w:wembley','"DM Serif Display"','#ffffff','#2b3f8c','om','c','vhs','t92','#ffffff',''],
  vcz1998:['w:vicenza','Righteous','#ffffff','#a8242a','ri','d','vhs','t92','#ffffff',''],
  col1999:['w:martin','Bungee','#f4cf2b','#1f3f8f','ri','c','vhs','t92','#fff6c8','×3'],
  cls2000:['w:calais','"Yeseva One"','#f0c02c','#c8102e','ri','s','giornale','t92','#ffffff',''],
  msr2002:['w:bhutan','Shrikhand','#fff3d6','#b5461f','ri','c','fax','bhu','#ffffff','4–0'],
  scl2026:['w:scilly_alto','Gloock','#f7fbfa','#0f2a33','om','c','cartolina','lav','#eaf4f2',''],
  mln2005:['s:mln2005:istanbul','"Bebas Neue"','#ffffff','#c8102e','ri','c','biglietto','led','#ffffff',''],
  ita2000:['s:ita2000:amsterdam','Righteous','#ffffff','#1b3f8f','ri','d','sms','led','#fff',''+'×2'],
  ita1990:['s:ita1990:napoli90','"Racing Sans One"','#ffffff','#3b82cc','ri','s','vhs','t92','#ffffff',''],
  int2025:['s:int2025:monaco','Unbounded','#f4c52e','#101623','ri','c','smart','led','#ffffff','+5'],
  lei2016:['s:lei2016:leicester','Unbounded','#ffffff','#1f4c9f','ri','d','smart','led','#ffffff',''],
  jvn2007:['s:jvn2007:grigio','Anton','#111111','#f4f4f2','st','c','rosa','led','#111','−30'],
  frz2004:['s:frz2004:toscana','Cinzel','#ffffff','#5b3f97','ri','s','giornale','led','#ffffff',''],
  crn2017:['s:crn2017:mare','Anton','#ffffff','#c8322b','ri','d','smart','led','#0c2442',''],
  ctn2009:['s:ctn2009:sicilia','Bungee','#ffffff','#c8322b','ri','c','sms','led','#0c2442',''],
  cnf2018:['s:cnf2018:londra','"Bowlby One"','#ffffff','#1f6f78','ri','s','smart','led','#0c2442',''],
  rig2026:['s:rig2026:notte','Unbounded','#f7f3e3','#d65f39','ri','c','smart','led','#f7f3e3',''],
  sma2001:['s:sma2001:console','VT323','#fffbe0','#c8202f','ri','d','console','led','#ffffff','31–0'],
  udn2013:['s:udn2013:alpi','Anton','#ffffff','#101010','ri','s','smart','led','#ffffff',''],
  smr2030:['s:smr2030:monte','Cinzel','#ffffff','#2c6f9e','ri','c','smart','led','#0c2442','']},
 ZLOF='Limelight&family=Pirata+One&family=Yeseva+One&family=Stardos+Stencil:wght@700&family=Playfair+Display:ital,wght@1,900&family=Abril+Fatface&family=Chango&family=Racing+Sans+One&family=Bowlby+One&family=Alfa+Slab+One&family=Bebas+Neue&family=DM+Serif+Display:ital@1&family=Righteous&family=Bungee&family=Gloock&family=Shrikhand&family=Unbounded:wght@900&family=Cinzel:wght@900&family=VT323&family=Special+Elite&family=Courier+Prime';
const ZLOP=/*PREMI*/null;   // l'atlante dei premi illustrati: se manca restano coppe e medaglie di sempre
let ZLOFP=null;function zLoFont(){return ZLOFP||(ZLOFP=new Promise(ok=>{const l=document.createElement('link');l.id='zLoF';l.rel='stylesheet';l.onload=l.onerror=()=>ok();l.href='https://fonts.googleapis.com/css2?family='+ZLOF+'&display=swap';document.head.appendChild(l);setTimeout(ok,2500);}));}
const zLoEra=y=>y<=1930?'ott':y<=1965?'cuc':y<=1979?'fel':y<=1994?'nas':y<=2009?'sta':'mod';
// ---- gli oggetti che aprono la storia: disegnati a tinte piatte, come il resto del gioco
function zLoOgg(t,a){const P='<svg viewBox="0 0 100 100" aria-hidden="true">',o='<ellipse cx="52" cy="92" rx="36" ry="5" fill="rgba(0,0,0,.28)"/>';
  if(t==='lettera')return P+o+'<g transform="rotate(-8 50 55)"><path d="M26 14h46v52H26z" fill="#f4ead2"/><path d="M26 14h46v9H26z" fill="#e6d9b8"/><g stroke="#6b5a45" stroke-width="1.6" stroke-linecap="round" opacity=".75"><path d="M32 30h34M32 37h30M32 44h34M32 51h22"/></g><path d="M12 42h76v46H12z" fill="#d9c9a3"/><path d="M12 42l38 26l38-26v46H12z" fill="#e9dcba"/><path d="M12 88l30-26M88 88L58 62" stroke="#b7a57c" stroke-width="1.5" fill="none"/><rect x="68" y="66" width="13" height="15" fill="#8d2f25"/><rect x="70.500" y="68.500" width="8" height="10" fill="#c9785f"/><circle cx="62" cy="72" r="8" fill="none" stroke="#3f3a34" stroke-width="1.4" opacity=".7"/><path d="M54 70h16M54 74h16" stroke="#3f3a34" stroke-width="1.1" opacity=".7"/></g></svg>';
  if(t==='giornale'||t==='rosa'){const c=t==='rosa'?['#f6c9cf','#eeb2bb','#5a2a33']:['#eeeadf','#d8d3c4','#2b2b2b'];return P+o+'<g transform="rotate(-6 50 52)"><path d="M16 22h64l6 8v56H16z" fill="'+c[1]+'"/><path d="M12 18h66v66H12z" fill="'+c[0]+'"/><path d="M18 24h54v9H18z" fill="'+c[2]+'"/><path d="M18 38h54" stroke="'+c[2]+'" stroke-width="2.5"/><path d="M18 44h32v20H18z" fill="'+c[2]+'" opacity=".45"/><g stroke="'+c[2]+'" stroke-width="1.5" opacity=".6"><path d="M54 45h18M54 50h18M54 55h18M54 60h18M18 69h54M18 74h54M18 79h40"/></g></g></svg>';}
  if(t==='pizza')return P+o+'<path d="M58 58q24 2 28 16t-10 14" fill="none" stroke="#1c1c1c" stroke-width="9"/><path d="M58 58q24 2 28 16t-10 14" fill="none" stroke="#e9e7df" stroke-width="1.5" stroke-dasharray="2.500 4" /><circle cx="44" cy="48" r="35" fill="#8f9092"/><circle cx="44" cy="46" r="35" fill="#c9cacb"/><circle cx="44" cy="46" r="29" fill="none" stroke="#9c9d9f" stroke-width="2"/><circle cx="44" cy="46" r="20" fill="#eeeadf"/><circle cx="44" cy="46" r="20" fill="none" stroke="#2a2a2a" stroke-width="1.5"/><path d="M30 42h28M30 47h28M34 52h20" stroke="#2a2a2a" stroke-width="2.200"/><path d="M18 30q8-12 22-15" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/></svg>';
  if(t==='tv62'||t==='tv74'||t==='televideo'){const c=t==='tv62'?['#5e5c5a','#3a3d3d','#cfd2d0']:t==='tv74'?['#8a5a32','#1f5a3c','#ffe45c']:['#2c2c31','#12176e','#ffe94a'];return P+o+'<path d="M38 6l12 14l14-16" fill="none" stroke="#b9b9b4" stroke-width="2.500" stroke-linecap="round"/><rect x="8" y="20" width="84" height="62" rx="9" fill="'+c[0]+'"/><rect x="8" y="20" width="84" height="8" rx="4" fill="rgba(255,255,255,.16)"/><rect x="15" y="27" width="56" height="46" rx="10" fill="#0c0d0d"/><rect x="18" y="30" width="50" height="40" rx="8" fill="'+c[1]+'"/>'+(t==='televideo'?'<path d="M22 35h20v5H22z" fill="#35d6e6"/><path d="M46 35h18v5H46z" fill="#f04a4a"/><g stroke="'+c[2]+'" stroke-width="3"><path d="M22 47h40M22 54h34M22 61h38"/></g>':'<g stroke="'+c[2]+'" stroke-width="3" stroke-linecap="round"><path d="M26 43h34M30 51h26"/><path d="M34 60h18" opacity=".6"/></g>')+'<path d="M22 34q6-5 16-5" stroke="#fff" stroke-width="2" fill="none" opacity=".35"/><circle cx="81" cy="36" r="5" fill="#d9d7cf"/><circle cx="81" cy="51" r="5" fill="#d9d7cf"/><path d="M76 62h10M76 67h10M76 72h10" stroke="#111" stroke-width="2" opacity=".5"/><path d="M20 82l-3 9h8l2-9zM80 82l3 9h-8l-2-9z" fill="'+c[0]+'"/></svg>';}
  if(t==='cartolina')return P+o+'<g transform="rotate(7 50 52)"><rect x="10" y="24" width="80" height="54" rx="2" fill="#f6efdc"/><rect x="14" y="28" width="38" height="46" fill="#6bb6e0"/><path d="M14 60q10-10 19 0t19-4v18H14z" fill="#2f7fb5"/><path d="M14 66q12-6 22 0t16-2v10H14z" fill="#e9d59a"/><circle cx="42" cy="38" r="5" fill="#ffe08a"/><rect x="72" y="29" width="13" height="16" fill="'+a+'"/><rect x="74.500" y="31.500" width="8" height="11" fill="rgba(255,255,255,.5)"/><g stroke="#57606b" stroke-width="1.400"><path d="M57 52h28M57 59h28M57 66h28M57 73h18"/></g><circle cx="68" cy="40" r="7" fill="none" stroke="#3f3a34" stroke-width="1.2" opacity=".6"/></g></svg>';
  if(t==='biglietto')return P+o+'<g transform="rotate(-9 50 52)"><path d="M8 30h84v14a6 6 0 0 0 0 12v14H8V56a6 6 0 0 0 0-12z" fill="#f6efdc"/><path d="M8 30h84v9H8z" fill="'+a+'"/><path d="M66 30v40" stroke="#57606b" stroke-width="1.500" stroke-dasharray="3 3"/><g stroke="#23384f" stroke-width="2.600"><path d="M16 47h40M16 54h32"/></g><path d="M16 61h44" stroke="#23384f" stroke-width="1.500" opacity=".6"/><g fill="#23384f"><rect x="72" y="45" width="2" height="18"/><rect x="76" y="45" width="3.500" height="18"/><rect x="81.500" y="45" width="1.500" height="18"/><rect x="85" y="45" width="2.500" height="18"/></g></g></svg>';
  if(t==='vhs')return P+o+'<g transform="rotate(-5 50 54)"><rect x="6" y="26" width="88" height="54" rx="4" fill="#1b1b1e"/><rect x="6" y="26" width="88" height="5" rx="2" fill="#3a3a40"/><rect x="14" y="33" width="72" height="18" rx="1.500" fill="#f4f0e2"/><path d="M14 33h72v4H14z" fill="'+a+'"/><g stroke="#2a3038" stroke-width="1.600" stroke-linecap="round"><path d="M19 42q6-3 12 0t12 0t12 0M19 47h26"/></g><rect x="22" y="56" width="56" height="18" rx="3" fill="#0b0b0c"/><circle cx="35" cy="65" r="7" fill="#e9e7df"/><circle cx="65" cy="65" r="7" fill="#e9e7df"/><circle cx="35" cy="65" r="2.500" fill="#1b1b1e"/><circle cx="65" cy="65" r="2.500" fill="#1b1b1e"/><path d="M42 61h16v8H42z" fill="#3a2a22"/></g></svg>';
  if(t==='fax')return P+o+'<path d="M24 60V10q0-4 4-4h40q8 6 4 16v38z" fill="#f7f4ea"/><path d="M68 6q8 6 4 16l-8-2z" fill="#d9d4c2"/><g stroke="#3b3b3b" stroke-width="1.700" opacity=".75"><path d="M31 16h30M31 23h34M31 30h34M31 37h26M31 44h34M31 51h20"/></g><rect x="10" y="56" width="80" height="30" rx="5" fill="#d8d3c6"/><rect x="10" y="56" width="80" height="8" rx="4" fill="#efeadd"/><rect x="20" y="58" width="56" height="3.500" rx="1.700" fill="#2a2a2a"/><rect x="18" y="70" width="26" height="9" rx="2" fill="#31423a"/><g fill="#6d6a61"><circle cx="56" cy="72" r="2.300"/><circle cx="64" cy="72" r="2.300"/><circle cx="72" cy="72" r="2.300"/><circle cx="80" cy="72" r="2.300"/><circle cx="56" cy="79" r="2.300"/><circle cx="64" cy="79" r="2.300"/><circle cx="72" cy="79" r="2.300"/></g><circle cx="80" cy="79" r="2.300" fill="'+a+'"/></svg>';
  if(t==='sms')return P+o+'<g transform="rotate(8 50 50)"><path d="M40 12V4" stroke="#23262b" stroke-width="5" stroke-linecap="round"/><rect x="30" y="10" width="40" height="80" rx="11" fill="#2c3038"/><rect x="30" y="10" width="40" height="80" rx="11" fill="none" stroke="'+a+'" stroke-width="2.500"/><rect x="36" y="20" width="28" height="24" rx="2.500" fill="#b5c79a"/><g stroke="#2f3a22" stroke-width="2"><path d="M39 27h20M39 32h22M39 37h14"/></g><g fill="#c9cdd4"><rect x="37" y="52" width="7" height="5" rx="2"/><rect x="46.500" y="52" width="7" height="5" rx="2"/><rect x="56" y="52" width="7" height="5" rx="2"/><rect x="37" y="60" width="7" height="5" rx="2"/><rect x="46.500" y="60" width="7" height="5" rx="2"/><rect x="56" y="60" width="7" height="5" rx="2"/><rect x="37" y="68" width="7" height="5" rx="2"/><rect x="46.500" y="68" width="7" height="5" rx="2"/><rect x="56" y="68" width="7" height="5" rx="2"/><rect x="46.500" y="76" width="7" height="5" rx="2"/></g></g></svg>';
  if(t==='console')return P+o+'<path d="M50 34V20q0-10 12-10h6" fill="none" stroke="#2a2a2e" stroke-width="3.500" stroke-linecap="round"/><path d="M70 6v8M75 6v8" stroke="#b9b9b4" stroke-width="2.500" stroke-linecap="round"/><rect x="66" y="7" width="6" height="6" rx="1" fill="#2a2a2e"/><path d="M14 40q0-8 10-8h52q10 0 10 8l6 30q2 14-8 14q-7 0-12-12H28q-5 12-12 12q-10 0-8-14z" fill="#b9bcc2"/><path d="M14 40q0-8 10-8h52q10 0 10 8l1 5H13z" fill="#d6d8dc"/><path d="M24 46h6v-6h6v6h6v6h-6v6h-6v-6h-6z" fill="#2a2a2e"/><circle cx="70" cy="42" r="4" fill="#2f9a62"/><circle cx="79" cy="50" r="4" fill="#d6483e"/><circle cx="61" cy="50" r="4" fill="#d877a8"/><circle cx="70" cy="58" r="4" fill="#4a7fd0"/><rect x="43" y="52" width="6" height="3" rx="1.500" fill="#6a6d73"/><rect x="52" y="52" width="6" height="3" rx="1.500" fill="#6a6d73"/></svg>';
  return P+o+'<g transform="rotate(7 50 50)"><rect x="28" y="6" width="44" height="86" rx="8" fill="#16181d"/><rect x="31" y="10" width="38" height="78" rx="5" fill="#27324a"/><rect x="31" y="10" width="38" height="78" rx="5" fill="'+a+'" opacity=".35"/><rect x="35" y="30" width="30" height="26" rx="4" fill="#f4f5f7"/><rect x="38" y="34" width="6" height="6" rx="1.500" fill="'+a+'"/><g stroke="#2b3442" stroke-width="2"><path d="M47 37h14M38 45h23M38 50h17"/></g><rect x="43" y="13" width="14" height="3" rx="1.500" fill="#0c0d10"/><rect x="42" y="82" width="16" height="2.500" rx="1.200" fill="#f4f5f7" opacity=".7"/></g></svg>';}
// ---- il titolo: la riga che lo fa piu' grande possibile nello spazio del cielo
const ZLOW={'"Stardos Stencil"':'700','"Playfair Display"':'italic 900',Unbounded:'900',Cinzel:'900','"League Spartan"':'800','"DM Serif Display"':'italic 400'};
function zLoTit(el,t,fam,bw,bh,lh,mx,st){const g=document.createElement('canvas').getContext('2d'),w=t.replace(/-(?=\S)/g,'- ').split(' '),n=w.length;g.font=st+' 100px '+fam;const mis=s=>g.measureText(s.replace(/- /g,'-')).width||1;let best=null;
  const prova=L=>{const m=Math.max(...L.map(mis)),f=Math.min(bw/m*100,bh/(L.length*lh),mx);if(!best||f>best.f*1.04)best={f,L};};
  prova([t]);for(let i=1;i<n;i++){prova([w.slice(0,i).join(' '),w.slice(i).join(' ')]);for(let j=i+1;j<n;j++){prova([w.slice(0,i).join(' '),w.slice(i,j).join(' '),w.slice(j).join(' ')]);if(n>5)for(let k=j+1;k<n;k++)prova([w.slice(0,i).join(' '),w.slice(i,j).join(' '),w.slice(j,k).join(' '),w.slice(k).join(' ')]);}}
  el.style.fontSize=best.f.toFixed(1)+'px';el.innerHTML=best.L.map(l=>'<span>'+esc(l.replace(/- /g,'-'))+'</span>').join('');return best;}
// ---- gli stadi di oggi: cielo dipinto qui, stadio col cielo trasparente, titolo in mezzo
function zLoScn(sc,cf,W,H,bs){const [,id,ci]=cf[0].split(':'),S=ZLOS[id],C=ZLOC[ci],h=H*bs,w=Math.max(W*1.12,h*.42*S[0]/800),sh=w*800/S[0],px=w/1480*3.2,d=document.createElement('div');d.className='zvv zl-mo';d.dataset.k=ci;
  const V=ZCALM?[]:C[2].slice(0,ZVL<4?ZVL:9);
  d.innerHTML='<div class="qd" style="left:0;top:0;width:'+W+'px;height:'+h.toFixed(1)+'px;background:linear-gradient('+C[0]+')">'+(C[4]?'<u class="zl-st"></u>':'')+'<div class="zl-ti"></div><img alt="" src="c_'+id+'.webp" style="inset:auto;left:'+((W-w)/2).toFixed(1)+'px;top:'+(h-sh).toFixed(1)+'px;width:'+w.toFixed(1)+'px;height:'+sh.toFixed(1)+'px;'+(C[1]?'filter:'+C[1]:'')+'">'+V.map((v,i)=>{const [t,a,b,c,e]=v;
    if(t==='nu')return '<i class="nu" style="top:'+a+'%;height:'+(8-i*1.6)+'%;opacity:'+b+';background-image:'+zNuv(c)+';animation-duration:'+(95+i*46)+'s;animation-delay:-'+(30+i*37)+'s"></i>';
    if(t==='ne')return '<i class="ne" style="top:'+a+'%;opacity:'+b+';animation-duration:'+(21+i*7)+'s;animation-delay:-'+i*5+'s"></i>';
    if(t==='ri')return '<i class="ri" style="opacity:'+a+';background-image:url('+zFoglio('ri')+')"></i>';
    if(t==='po')return '<i class="po" style="background-image:url('+zFoglio('po')+')"></i>';
    if(t==='fu')return [0,1,2].map(j=>'<i class="fu" style="left:'+a+'%;top:'+b+'%;width:'+(26*c*px).toFixed(1)+'px;height:'+(26*c*px).toFixed(1)+'px;background:radial-gradient(closest-side,#'+e+',#'+e+'88 45%,transparent);animation-delay:-'+(j*2.4+i*.9)+'s"></i>').join('');
    if(t==='gl')return '<i class="gl" style="left:'+a+'%;top:'+b+'%;width:'+(120*px).toFixed(0)+'px;height:'+(120*px).toFixed(0)+'px;background:radial-gradient(closest-side,#'+c+'cc,#'+c+'33 42%,transparent);animation-delay:-'+i*1.7+'s"></i>';
    if(t==='fl')return [[14,88],[33,92],[52,87.5],[68,91],[86,89]].map((q,j)=>'<i class="fl" style="left:'+q[0]+'%;top:'+q[1]+'%;animation-delay:-'+(j*1.37).toFixed(2)+'s"></i>').join('');return '';}).join('')+'</div>';
  d.style.background='linear-gradient('+C[3]+' '+(bs*100-1)+'%,'+zShade(C[3],-.3)+')';sc.appendChild(d);zPolso(d);return {tb:h-sh+S[1]*sh,top:0,ti:d.querySelector('.zl-ti')};}
// ---- i premi: quelli illustrati se ci sono, altrimenti coppe e medaglie di sempre. Piu' traguardi: i piccoli d'argento e di bronzo, in fondo quello grande
function zLoPre(pr,x,si,cr,sp,P){const id=x.id,A=ZLOP&&ZLOP.premi,G=ZLOP&&ZLOP._.grande;let L;
  if(ZTRO[id])L=ZTRO[id].i.map((k,i)=>[k,zTfV(id)>>i&1]);else if(ZC2[id])L=[[ZC2[id],(si||0)>0],[x.c,(si||0)>1]];else L=[[x.c,!!si]];
  const n=L.length;let w=0;pr.innerHTML=L.map(([k,on],i)=>{const ul=i===n-1,q=A&&A[ul?id:n-i>2?'bronzo':'argento'],h=ul?P:P*(n>2?.46:.54);
    if(q&&(ul?A[id]:1)){const b=q.gbox,z=Math.min(h/b[3],(ul?P:h)/b[2]),S=G.cella*ZLOP._.colonne*z;w+=b[2]*z*(ul?1:.86);return '<i class="'+(ul?'gr_':'pi_')+(on?' on':'')+'" style="width:'+(b[2]*z).toFixed(1)+'px;height:'+(b[3]*z).toFixed(1)+'px;background:url('+G.file+') '+(-(q.gx+b[0])*z).toFixed(1)+'px '+(-(q.gy+b[1])*z).toFixed(1)+'px/'+S.toFixed(1)+'px '+S.toFixed(1)+'px no-repeat"></i>';}
    w+=h*(ul?1:.6);return '<img class="'+(ul?'gr_':'pi_')+(on?' on':'')+'" alt="" style="height:'+h.toFixed(0)+'px" src="'+(on?ZIC[k]:!ZTRO[id]&&ul&&cr&&x.me||sp[k])+'">';}).join('');return w;}
// ---- pezzi che servono anche al fischio finale: i colori, il posto, il titolo
function zLoCol(sk,x,cf){const id=x.id,PR=ZPROT[id]||[],mondo=cf[0][0]==='w'?cf[0].slice(2):'',k0=PR[2]||x.k[0],k1=PR[3]||x.k[1],ac=lum(x.k[0])>.8?(lum(x.k[1])>.8||lum(x.k[1])<.12?'#d65f39':x.k[1]):x.k[0],gr=mondo?(mondo==='scilly_alto'?'#24404a':ZVGR[mondo]||'#4f9a4a'):ZLOC[cf[0].split(':')[2]][3],S=(k,v)=>sk.style.setProperty(k,v);
  sk.dataset.lo=id;sk.dataset.ef=cf[4];sk.dataset.gs=cf[7];S('--tc',cf[2]);S('--ts',cf[3]);S('--ik',cf[8]);S('--tf',cf[1]+','+AFONT);S('--ac',ac);S('--at',lum(ac)>.55?'#0c1420':'#fff');S('--og',lum(gr)>.6?'#1a1a1a':'#fff');S('--m',k0);S('--nc',cdist(k0,k1)<150||Math.abs(lum(k0)-lum(k1))<.3?(lum(k0)>.5?'#0c2442':'#f7f3e3'):k1);}
function zLoPosto(sc,cf,W,H,bs){const mondo=cf[0][0]==='w'?cf[0].slice(2):'',h=H*bs;let tb,ti,mask='';
  if(mondo){const K=ZLOK[mondo],s=Math.max(W/1080,h/K[0]),h_=K[0]*s,w_=1080*s,top=h-h_,lf=(W-w_)/2;tb=top+K[2]*h_;ti=document.createElement('div');ti.className='zl-ti';
    if(K[3])mask='<img class="zl-m" alt="" src="m_'+mondo+'.webp" style="left:0;top:'+(K[1]*100-2/K[0]*100).toFixed(3)+'%;width:100%;height:'+((K[3]-K[1])*100+2/K[0]*100).toFixed(3)+'%">';
    const v=zVive(sc,mondo,bs);sc.appendChild(v);ti.style.cssText='left:'+(-lf).toFixed(1)+'px;top:'+(-top).toFixed(1)+'px;width:'+W+'px;height:'+H+'px';
    const metti=()=>{const q=v.querySelector('.qd');if(!q||q.contains(ti))return !!q;const im=q.querySelector('img');im.insertAdjacentElement('afterend',ti);if(mask)ti.insertAdjacentHTML('afterend',mask);return true;};
    if(!metti()){sc.appendChild(ti);ti.style.left=ti.style.top='0';const mo=new MutationObserver(()=>{ti.style.left=(-lf).toFixed(1)+'px';ti.style.top=(-top).toFixed(1)+'px';if(metti())mo.disconnect();});mo.observe(v,{childList:true});}
  }else{const R=zLoScn(sc,cf,W,H,bs);tb=R.tb;ti=R.ti;ti.style.cssText='left:0;top:0;width:'+W+'px;height:'+H+'px';}
  return {tb,ti,mondo};}
function zLoTitolo(ti,x,cf,W,H,tb,ty0,pad,bs,mx){const mondo=cf[0][0]==='w'?cf[0].slice(2):'',h=H*bs,T=s=>x.id==='ita1934'?ZV(s):s,fam=cf[1]+','+AFONT,h3=document.createElement('div');h3.className='tt';h3.setAttribute('role','heading');h3.setAttribute('aria-level','3');h3.textContent=T(x.t);ti.appendChild(h3);const cima=mondo==='scilly_alto';
  const fit=()=>{if(!h3.isConnected)return;const lh=cf[1]==='"Bebas Neue"'||cf[1]==='Anton'?.92:.96,up=!/Limelight|Pirata|Yeseva|Playfair|Abril|DM Serif|Gloock|Shrikhand/.test(cf[1]);h3.style.lineHeight=lh;h3.style.textTransform=up?'uppercase':'none';
    const tt=up?T(x.t).toUpperCase():T(x.t),bh_=Math.max(60,(cima?H*.3:tb-ty0)),b=zLoTit(h3,tt,fam,(W-2*pad)*.95,bh_,lh,mx,ZLOW[cf[1]]||'400'),f=b.f,alt=b.L.length*f*lh,giu=cima?0:Math.min(f*.07,mondo?(ZLOK[mondo][3]-ZLOK[mondo][2])*ZLOK[mondo][0]*Math.max(W/1080,h/ZLOK[mondo][0])-3:f*.16);
    h3.style.top=(cima?ty0+(bh_-alt)*.35:Math.max(ty0-4,tb-alt+giu)).toFixed(1)+'px';h3.style.setProperty('--e',Math.max(2,f*.05).toFixed(1)+'px');};
  fit();try{zLoFont().then(()=>document.fonts.load((ZLOW[cf[1]]||'400')+' 40px '+cf[1],x.t)).then(fit,()=>{});}catch(e){}return h3;}
// ---- si apre la locandina
function zLoApri(sk,x,O){const FP=zLoFont();const {si,cr,sp,dx,dy}=O,id=x.id,cf=ZLOX[id]||['s:a3:mare','Anton','#fff','#0c2442','ri','c','smart','led','#fff',''],W=sk.clientWidth,H=sk.clientHeight,mondo=cf[0][0]==='w'?cf[0].slice(2):'',fam=cf[1]+','+AFONT,E34=id==='ita1934',T=s=>E34?ZV(s):s,
    PR=ZPROT[id]||[],era=zLoEra(x.y),st_=ZSTO[id],multi=ZTRO[id]?ZTRO[id].t.map((t,i)=>[t,zTfV(id)>>i&1]):x.o2?[[x.o,(si||0)>0],[x.o2,(si||0)>1]]:null,fig=cf[9];
  sk.className='sk zlo';zLoCol(sk,x,cf);
  const bs=mondo==='scilly_alto'?1:mondo==='tregua'?.86:.8;
  sk.innerHTML='<div class="zl-sc"></div>'+(bs<1&&mondo!=='tregua'?'<i class="zl-pr" style="top:'+(bs*100)+'%"></i>':'')+'<i class="zl-ve"></i><p class="zl-tg">'+esc(T([x.s,x.an,x.f].filter(Boolean).join(' · ')))+'</p>'
   +'<div class="zl-h"><div class="zl-p"></div><div class="zl-o'+(multi?' mu':'')+'">'+(multi?multi.map(([t,on])=>'<p class="'+(on?'si':'')+'"><i>'+ZSPU+'</i>'+esc(T(t))+'</p>').join(''):'<p>'+esc(T(x.o))+'</p>')+'</div></div>'
   +(fig?'<div class="zl-g"><b>'+fig+'</b></div>':'')
   +(PR[0]!=null?'<i class="zl-n n-'+era+(si?' on':'')+'" role="img" aria-label="'+PR[0]+'"><b>'+PR[0]+'</b></i>':'')
   +(st_?'<button class="zl-s" aria-label="'+esc(x.t)+'" aria-haspopup="dialog">'+zLoOgg(cf[6],x.k[0])+'</button>':'')
   +'<div class="zl-b">'+(cr?'<p class="zl-a"><i></i>'+(cr.po?'Play-off':cr.lb||'Giornata '+(cr.n+1))+(cr.p?' · '+cr.p+'º':'')+'<span>'+cr.n+'/'+cr.t+'</span><u><s style="transform:scaleX('+Math.max(.02,cr.n/cr.t).toFixed(3)+')"></s></u></p>':'')
   +(ZGIO[id]?'<div class="bt"><button class="gi" data-g="'+id+'">'+(cr?'Continua':'Gioca')+'</button>'+(cr?'<button class="gz">Ricomincia</button>':'')+'</div>':'')+'</div>'
   +'<button class="x" aria-label="Chiudi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>'
   +(st_?'<div class="zl-r r-'+cf[6]+'" hidden role="dialog" aria-modal="true" aria-label="'+esc(x.t)+'"><div class="fo"><header><b>'+esc(T(x.t))+'</b><i>'+esc([x.s,x.an].filter(Boolean).join(' · '))+'</i></header><div class="te">'+st_.map(p=>'<p>'+p+'</p>').join('')+'</div><button class="rx" aria-label="Chiudi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div>':'');
  const Q=s=>sk.querySelector(s),sc=Q('.zl-sc'),h=H*bs;let tb,ti;
  {const R=zLoPosto(sc,cf,W,H,bs);tb=R.tb;ti=R.ti;}
  // --- le misure: tutto sta in uno schermo, qualunque esso sia
  const so0=Math.max(58,Math.min(W*.23,104)),pad=Math.max(12,Math.round(W*.035)),bh=Math.round(Math.max(46,Math.min(58,H*.066))),B=Q('.zl-b'),hb=Q('.zl-h'),ob=Q('.zl-o'),pr=Q('.zl-p'),gb=Q('.zl-g'),nb=Q('.zl-n'),sb=Q('.zl-s'),tg=Q('.zl-tg');
  sk.style.setProperty('--bh',bh+'px');sk.style.setProperty('--pad',pad+'px');
  const yB=H-12-(ZGIO[id]?bh:0)-(cr?30:0)-10,stretto=H<600;if(stretto)sk.classList.add('st');
  let yT=Math.min(tb+6,yB-Math.max(150,H*.3));const lato=cf[5],Hh=yB-yT;
  hb.style.cssText='top:'+yT.toFixed(0)+'px;height:'+Hh.toFixed(0)+'px';
  ob.style.maxWidth=(W-2*pad)+'px';const oh=ob.offsetHeight,pa=Hh-oh-4,np=ZTRO[id]?ZTRO[id].t.length:ZC2[id]?2:1;
  let P=Math.min(pa,W*(fig?.44:.5),320);if(np>1)P=Math.min(P,(W-2*pad-(fig?W*.3:so0))/(1+(np-1)*.5));
  const pw0=zLoPre(pr,x,si,cr,sp,P);pr.style.height=P.toFixed(0)+'px';pr.style.bottom=(oh+6)+'px';pr.style.setProperty('--p',P.toFixed(0)+'px');pr.dataset.n=np;
  const pw=Math.max(P*.6,pw0),cx=lato==='c'?W/2:lato==='s'?pad+pw/2+W*.04:W-pad-pw/2-W*.04;pr.style.left=(cx-pw/2).toFixed(0)+'px';pr.style.width=pw.toFixed(0)+'px';
  const base=yT+pa,lib=(a,b)=>({a,b,w:b-a}),SX=lib(pad,cx-pw/2-4),DX=lib(cx+pw/2+4,W-pad),gr=SX.w>=DX.w?SX:DX,pi=gr===SX?DX:SX;
  // il numero grande e l'oggetto della storia stanno ai lati del premio, in piedi sul prato; il numero di maglia e' appeso li' accanto
  const so=Math.round(Math.max(58,Math.min(W*.23,pa*.62,104))),ns=Math.round(Math.max(44,Math.min(W*.15,64)));
  let lg=fig?gr:null,ls=sb?(fig?(pi.w>=so*.8?pi:gr):gr):null;
  if(gb){const gw=Math.min(lg.w,Math.max(92,W*.3)),gh=Math.min(pa*.6,gw*.62);gb.style.cssText='left:'+(lg===SX?lg.b-gw:lg.a).toFixed(0)+'px;top:'+(base-gh-2).toFixed(0)+'px;width:'+gw.toFixed(0)+'px;height:'+gh.toFixed(0)+'px;font-size:'+Math.min(gh*.74,gw/(fig.length*.56)).toFixed(1)+'px';}
  if(sb){const lx=ls===lg?(lg===SX?lg.a:lg.b-so):(ls===SX?ls.a+(ls.w-so)*.35:ls.b-so-(ls.w-so)*.35),ty=ls===lg?base-so-Math.min(pa*.6,Math.min(lg.w,Math.max(92,W*.3))*.62)-6:base-so+4;sb.style.cssText='left:'+Math.max(4,Math.min(W-so-4,lx)).toFixed(0)+'px;top:'+Math.max(yT-so*.3,ty).toFixed(0)+'px;width:'+so+'px;height:'+so+'px';}
  if(nb){const ln=fig?(ls===pi?pi:gr):(ls===gr?pi:gr),stack=ln===ls,nx=ln===SX?ln.b-ns-Math.min(10,ln.w*.1):ln.a+Math.min(10,ln.w*.1),ny=stack?parseFloat(sb.style.top)-ns-4:base-ns-pa*.16;nb.style.cssText='left:'+Math.max(4,Math.min(W-ns-4,ln.w<ns?(ln===SX?4:W-ns-4):nx)).toFixed(0)+'px;top:'+Math.max(yT-ns*.5,ny).toFixed(0)+'px;width:'+ns+'px;height:'+ns+'px;font-size:'+(ns*.62).toFixed(1)+'px';}
  // --- il titolo affonda dietro lo stadio
  const h3=zLoTitolo(ti,x,cf,W,H,tb,Math.max(54,H*.075)+tg.offsetHeight,pad,bs,H*.19);
  // --- entra: il posto, il titolo che sale da dietro lo stadio, il premio che arriva dalla bacheca, gli oggetti che si posano
  zTock(5,.24);zTonf(.2);zVib(12);za(sk,[{opacity:0},{opacity:1}],{duration:180});za(sc,[{transform:'scale(1.09)'},{transform:'none'}],{duration:900,easing:EO});
  za(h3,[{transform:'translateY(46%)',opacity:0},{transform:'translateY(-3%)',opacity:1,offset:.7},{transform:'none',opacity:1}],{duration:620,delay:140,easing:'cubic-bezier(.2,.8,.3,1)'});if(!ZCALM)zNota(180,420,.3,.07,'triangle',.14);
  za(pr,[{transform:'translate('+(dx-(cx-W/2))+'px,'+(dy-(yT+P/2-H*.3))+'px) scale(.3)'},{transform:'translate(0,-12px) scale(1.07)',offset:.62},{transform:'translate(0,3px) scale(.98,1.02)',offset:.82},{transform:'none'}],{duration:520,easing:'cubic-bezier(.3,.7,.3,1)'});setTimeout(()=>{if(pr.isConnected){zTonf(.34);zVib(18);}},ZCALM?0:330);
  [tg,ob,gb,nb,sb].filter(Boolean).forEach((e,i)=>za(e,[{opacity:0,transform:'translateY(18px) scale(.7) rotate(var(--r,0deg))'},{opacity:1,transform:'translateY(-4px) scale(1.06) rotate(var(--r,0deg))',offset:.6},{opacity:1,transform:'rotate(var(--r,0deg))'}],{delay:330+i*70,duration:340,easing:'ease-out'}));
  [gb,nb,sb].filter(Boolean).forEach((e,i)=>setTimeout(()=>{if(e.isConnected)zTock(i*3-2,.1);},ZCALM?0:430+i*70));
  za(B,[{opacity:0,transform:'translateY(40px)'},{opacity:1,transform:'none'}],{delay:420,duration:320,easing:EO});
  // il lettore prende la sua misura una volta sola: il testo ci sta tutto, senza scorrere
  const R=Q('.zl-r');if(R){R.style.setProperty('--rw',Math.min(W-2*pad,440)+'px');R.style.setProperty('--rh',Math.min(H-2*pad-20,cf[6]==='sms'||cf[6]==='smart'?H*.82:H*.76,720)+'px');}
  const gi=Q('.gi');if(gi)try{gi.focus({preventScroll:true});}catch(e){}}
// ---- i tocchi dentro la locandina: la storia si apre e si chiude, il premio e il numero rispondono. true = ci ho pensato io
function zLoClic(e,sk){if(!sk.classList.contains('zlo'))return false;const R=sk.querySelector('.zl-r'),t=e.target;
  if(R&&!R.hidden){if(R.dataset.v)return true;R.dataset.v=1;zTock(-3,.16);zVib(8);const f=R.querySelector('.fo');za(f,[{transform:'none',opacity:1},{transform:'translateY(30px) scale(.86) rotate(-2deg)',opacity:0}],{duration:200,easing:EI,fill:'forwards'});const a=za(R,[{opacity:1},{opacity:0}],{duration:220,fill:'forwards'});setTimeout(()=>{R.hidden=true;delete R.dataset.v;a&&a.cancel();f.getAnimations().forEach(q=>q.cancel());sk.classList.remove('le');const s=sk.querySelector('.zl-s');s&&s.focus({preventScroll:true});},ZCALM?0:210);return true;}
  const s=t.closest('.zl-s');
  if(s&&R){R.hidden=false;sk.classList.add('le');const f=R.querySelector('.fo'),te=R.querySelector('.te'),q=s.getBoundingClientRect(),k=sk.getBoundingClientRect(),z=k.width/sk.clientWidth||1;let fs=19;te.style.fontSize=fs+'px';while(fs>11&&te.scrollHeight>te.clientHeight+1){fs-=.5;te.style.fontSize=fs+'px';}
    const fr=f.getBoundingClientRect(),ox=(q.left+q.width/2-fr.left-fr.width/2)/z,oy=(q.top+q.height/2-fr.top-fr.height/2)/z;
    za(R,[{opacity:0},{opacity:1}],{duration:200});za(f,[{transform:'translate('+ox+'px,'+oy+'px) scale(.12) rotate(-14deg)',opacity:.4},{transform:'translate(0,-8px) scale(1.03) rotate(1.2deg)',opacity:1,offset:.68},{transform:'none',opacity:1}],{duration:420,easing:'cubic-bezier(.3,.7,.3,1)'});
    [...te.children,R.querySelector('header')].forEach((p,i)=>za(p,[{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{delay:230+i*70,duration:260}));
    zVib([8,24,10]);zTock(7,.2);zTock(12,.14,.07);zRumore&&!ZCALM&&zNota(1400,500,.16,.03,'triangle',.02);const rx=R.querySelector('.rx');try{rx.focus({preventScroll:true});}catch(e){}return true;}
  const p=t.closest('.zl-p,.zl-n,.zl-g');
  if(p){zVib(8);zTock(p.classList.contains('zl-n')?9:2,.16);za(p,[{transform:'rotate(var(--r,0deg))'},{transform:'rotate(calc(var(--r,0deg) - 7deg)) scale(1.08)',offset:.3},{transform:'rotate(calc(var(--r,0deg) + 5deg)) scale(.98)',offset:.6},{transform:'rotate(var(--r,0deg))'}],{duration:420,easing:'ease-out',fill:'none'});return true;}
  if(t.closest('.zl-o,.zl-b')&&!t.closest('.gi,.gz'))return true;
  return false;}
