_c="// ---------- prima della partita può succedere qualcosa ----------"
import sys as _sy;_sy.path.insert(0,'.');import pacchi as _pk
_t=_pk.JS+''.join(open('sor/imprevisti%s.js'%n,encoding='utf8').read()+'\n' for n in ('','2','3'))
_t='\n'.join(q for q in _t.split('\n') if not q.startswith(('function zsP(','function zsVia(','function zsE(','  frame(zHead(t,o.k||')))   # quelle nuove stanno in imprevisti4
_t+=''.join(open('sor/%s.js'%n,encoding='utf8').read()+'\n' for n in ('imprevisti4','tessuto','viso','figlia','amore','nonna','minghioni','ko','bimbi','trasloco','sagra','radio','poker','losco'))
r(_c,_t+_c)
# le carte dei rapporti: tolta la versione che si ammucchiava al centro
_i=b.index('// ---------- le coppie: scoperte, girate, ammucchiate');_j=b.index('// ---------- procuratore e preparatore: tre livelli');b=b[:_i]+open('sor/carte.js',encoding='utf8').read()+b[_j:]
i_=b.index('#ui .hxnv{flex:none');b=b[:i_]+open('sor/imprevisti.css',encoding='utf8').read()+b[i_:]
fz('cpPrima',("function cpPrima(C,go){","function cpPrima(C,go){if(zsIn)return;",1),("C.evK=k;","C.evK=k;{const z_=zsQuale(C);if(z_){carSave();zsFai(C,z_,go);return;}}",1))
fz('carStatusCalc',("if(e<30||b<10)","if(CAR.outM&&CAR.outM===CAR.year+'.'+CAR.round+(CAR.xm?'x':''))return 'non convocato';if(CAR.mgS)return 'non convocato';if(e<30||b<10)",1))
fz('carPreMatch',("const tired=C.energy<30;if(!tired)C.rel.boss=Math.max(0,C.rel.boss-3);","const tired=C.energy<30,mal=!!C.mgS,det=!tired&&!mal&&!!C.outM;C.outM=0;C.mgP=0;if(mal){C.mgS=0;C.mgR=1;}if(!tired&&!det&&!mal)C.rel.boss=Math.max(0,C.rel.boss-3);",1),
 ("(tired?'Energia sotto il 30%: guardi la partita dalla tribuna.'","(mal?'La pozione del dottor Minghioni ti ha fatto male: salti questa partita.':tired?'Energia sotto il 30%: guardi la partita dalla tribuna.':det?'Il mister te l\\'aveva detto: guardi la partita dalla tribuna.'",1),
 ("(tired?'':'zg2')","(tired||det||mal?'':'zg2')",1),("(tired?'':'<div class=\"zstat\">","(tired||det||mal?'':'<div class=\"zstat\">",1))
# giocare arretrato: quasi tutto nella propria meta' campo, una o due volte in area avversaria su calcio d'angolo
fz('cpEntra',("C.cur={home,","C.cur={arr:C.arr&&C.arr===C.year+'.'+C.round+(C.xm?'x':'')?1:0,ang:0,home,",1))
fz('pickType',("function pickType(){","function pickType(){if(CAR&&CAR.cur&&CAR.cur.arr&&!CAR.sfl){const q=CAR.cur;if(q.ang<2&&Math.random()<.2){q.ang++;addLine('Calcio d\\'angolo per '+HOME.name+': salgono i difensori','h');return Math.random()<.7?'E':'G';}return 'F';}",1))
fz('carHome',("function carHome(){","function carHome(){setTimeout(zsScalda,2500);",1),("if(C.round>=C.fx.length&&","if(C.mx&&C.round>=C.fx.length){zMxFine(C);return;}if(C.round>=C.fx.length&&",1))
r("if(cup)C.xmD=0;else C.round++;","if(cup)C.xmD=0;else{C.round++;if(C.mx)C.mx.n++;}")
r("(CAR&&UI.style.display!=='none'&&ZFN[CAR.sfl])||'';","(CAR&&UI.style.display!=='none'&&ZFN[CAR.sfl])||(CAR&&CAR.mx&&!CAR.sfl&&CAR.cur?'messico':'');")
# la moglie, sopra la fidanzata
r("const RLN={boss:'Mister',","const RLN={mo:'Moglie',boss:'Mister',")
r("const cpRl=C=>['boss','team','fans',...","const cpRl=C=>['boss','team','fans',...(C.rel.mo>0?['mo']:[]),...")
r("rln=(C,k)=>k==='gf'?","rln=(C,k)=>k==='mo'?(C.fem?'Marito':'Moglie'):k==='gf'?")
r("const ZACT={boss:","const ZACT={mo:['Una sera per voi due','e',10],boss:")
r("const ZMSG={boss:","const ZMSG={mo:['Serata perfetta.','Ti sei addormentato sul divano.'],boss:")
r("const MEMI={boss:","const MEMI={mo:['ragazza','cono','telefono','pedalo'],boss:")
fz('carRels',("['fans','tifosi'],","['fans','tifosi'],...(C.rel.mo>0?[['mo','ragazza']]:[]),",1))
fz('zWeekEvents',("  if(hasGf(C)){","  if(C.rel.mo>0){C.rel.mo=Math.max(1,C.rel.mo-5);if(C.rel.mo<10){C.rel.mo=0;C.dv=1;}}\n  if(hasGf(C)){",1))
_i=b.index('#ui .hxnv{flex:none');b=b[:_i]+"#ui .zsn .zp1+.zp1{margin-top:8px}#ui .zsn{padding:12px 18px 14px}#ui .zsn:empty{display:none}\n"+b[_i:]
# in Messico parla spagnolo
r(_c,open('sor/spagnolo.js',encoding='utf8').read()+_c)
fz('buildTexts',("  'Palla persa':[P+' perde palla','Pallone perso da '+H,'L\\'azione di '+H+' si esaurisce','Palla persa in mezzo al campo']};}","  'Palla persa':[P+' perde palla','Pallone perso da '+H,'L\\'azione di '+H+' si esaurisce','Palla persa in mezzo al campo']};if(P!=='Rossi'||H!=='x'){try{if(zEs())zMxTesti(P,H,A);}catch(e){}}}",1))
fz('addLine',("function addLine(text,team,min,isGoal){","function addLine(text,team,min,isGoal){try{text=zMxL(text);}catch(e){}",1))
fz('rc',("function rc(k,arg){","function rc(k,arg){if(zEs()&&ZESB[k])return pick(ZESB[k])(arg);",1))
fz('cpTitolo',("function cpTitolo(C,r){","function cpTitolo(C,r){if(zEs())return zMxTit(C,r);",1))
fz('cpAltra',("function cpAltra(C){","function cpAltra(C){if(zEs())return '';",1))
fz('cpPrima',("const r=Math.random();carSave();","const r=C.mx?1:Math.random();carSave();",1))
fz('cpAltrove',("function cpAltrove(C){","function cpAltrove(C){if(C.mx)return;",1))
fz('zTitleCase',("if(CAR&&CAR.sfl&&ZLT[s])return s;","if(CAR&&CAR.sfl&&ZLT[s])return s;if(ZMXN[s])return ZMXN[s];",1))
r("const XT={};","const ZMXN={'UNION COLIBRI':'Unión Colibrí','ATLETICO MEZQUITE':'Atlético Mezquite','HALCONES DEL CERRO':'Halcones del Cerro','CARPINTEROS DEL RIO':'Carpinteros del Río','ESTRELLA DE BARRO':'Estrella de Barro','OBREROS DEL SUR':'Obreros del Sur'},XT={};")
fz('zClassi',("po=PZ?PZ[1]:!ko&&u>1;","po=PZ?PZ[1]:!ko&&u>1&&!C.mx;",1),(":C.sfl==='jvn2007'?3:LDN(C.cat)",":C.sfl==='jvn2007'?3:C.mx?0:LDN(C.cat)",1),(":ko?2:nz?0:LUP(C.cat)",":ko?2:nz?0:C.mx?1:LUP(C.cat)",1))
# le ragazze arrivano con la loro scena, non piu' col messaggio
fz('zWeekEvents',("else if(!hasGf(C)&&sy>=GF_STYLE&&","else if(0&&!hasGf(C)&&sy>=GF_STYLE&&",1))
# Dottor Minghioni: potenza +50 per una partita; quella dopo stai male, non giochi e non recuperi
fz('carApplySkills',("STAT.potenza=c(k.power+(b?b[4]:0));","STAT.potenza=c(k.power+(b?b[4]:0)+(CAR.mgP&&!CAR.sfl?50:0));",1))
fz('carFinish',("  C.apps++;C.gol+=goals;","  if(C.mgP){C.mgP=0;C.mgS=1;}\n  C.apps++;C.gol+=goals;",1))
fz('carWeekly',("function carWeekly(o){","function carWeekly(o){const mal=CAR.mgR;CAR.mgR=0;",1),("rec=Math.floor(8.5*rest)","rec=mal?0:Math.floor(8.5*rest)",1),("C.rel.gf>=50?4:0","C.rel.gf>=50&&!mal?4:0",1),("casa=Math.round(casa);const pr=pk","casa=mal?0:Math.round(casa);const pr=mal?0:pk",1))
# le lasagne della nonna: in quella partita tutte le abilita' scendono di 10
fz('carApplySkills',("c=v=>Math.max(0,Math.min(100,Math.round(v)));","la=!CAR.sfl&&CAR.las&&CAR.las===zLasOggi(CAR)?10:0,c=v=>Math.max(0,Math.min(100,Math.round(v)-la));",1))
# il giorno dopo la pozione: pallino KO al posto di Gioca, e toccandolo parte l'arresto
_ko='\'<button class="hxgo ko" id="hPlay" aria-label="KO"><svg viewBox="0 0 64 60"><circle cx="32" cy="30" r="27" style="fill:#f7f3e3;stroke:none"/><path d="M13 22l12-5M51 22l-12-5" style="fill:none;stroke:#0a2442;stroke-width:4;stroke-linecap:round"/><circle cx="22" cy="30" r="3.6" style="fill:#0a2442;stroke:none"/><circle cx="42" cy="30" r="3.6" style="fill:#0a2442;stroke:none"/><path d="M21 46q11-10 22 0" style="fill:none;stroke:#0a2442;stroke-width:4;stroke-linecap:round"/><path class="g" d="M54 14c4 6 5 8 5 11a5 5 0 0 1-10 0c0-3 1-5 5-11z" style="fill:#7ba7d3;stroke:none"/></svg>KO</button>\''
fz('carHome',("<button class=\"hxgo\" id=\"hPlay\">'+ZL.play+'Gioca</button></div>'","'+(C.mgS?"+_ko+":'<button class=\"hxgo\" id=\"hPlay\">'+ZL.play+'Gioca</button>')+'</div>'",1),("why=e<50?","why=C.mgS?'Stai male':e<50?",1))
fz('cpPrima',("if(zsIn)return;","if(zsIn)return;if(C.mgS&&!C.sfl){zsFai(C,'ko',go);return;}",1))

# questi inviti adesso sono scene animate: via dalla lista vecchia
import re as _re
_e0=b.index('const EVN=[');_e1=b.index('const DLM=',_e0);_ev=b[_e0:_e1]
for _n in ('briscola','sagra','pallone','radio','mister','trasloco'):
    _ev,_k=_re.subn(r"\n\['%s','.*"%_n,'',_ev,count=1);assert _k==1,_n
b=b[:_e0]+_ev+b[_e1:]

fz('cpPrima',('!C.xm)cpBusta(C,go)',"!C.xm)zsFai(C,'losco',go)",1))
# la fascia: solo dai 22 anni e coi tre rapporti dall'80% in su (contano anche appena prima della partita, che puo' abbassarli)
r("function carFinish(int_){","// capitano: almeno 22 anni, e mister, compagni e tifosi almeno all'80%\nconst zFascia=C=>C.age>=22&&['boss','team','fans'].every(k=>Math.round(C.rel[k]||0)>=80);\nfunction carFinish(int_){")
fz('carFinish',("nat=x&&x.c==='n';","nat=x&&x.c==='n',fas=zFascia(C);",1),("C.rel.boss>=80&&C.rel.team>=65&&C.clubA[C.club]>=8","(fas||zFascia(C))&&C.clubA[C.club]>=8",1),("C.cap&&C.rel.boss<50","C.cap&&C.rel.boss<60",1))
r("/dribbling|intervist/i.test(OBJ[i][1])","/dribbling|intervist|prima dei 18 anni/i.test(OBJ[i][1])")
# via gli imprevisti segnaposto (solo icona): inviti, dilemmi, sfortune. Restano le scene e le scarpe usate del vecchio compagno
i0=b.index("if(r<.24)cpEvento(C,go);");i1=b.index("else go();}",i0);b=b[:i0]+"if(r<.025&&C.srLvl>=4&&!C.bst&&!C.xm)zsFai(C,'losco',go);else if(r<.055&&!cpBoot(C))cpExScarpe(C,go);"+b[i1:]
for _n in ('cpEvento','cpDilemma','cpSfiga'):
    _i=b.index('function %s('%_n);_j=b.index('\n',_i)
    while not _re.match(r'\n(function|const|let|async|//)',b[_j:_j+10]):_j=b.index('\n',_j+1)
    b=b[:_i]+b[_j+1:]
for _a,_z in (('const EVN=[','const DLM='),('const DLM=','const SFG='),('const SFG=','\n')):
    _i=b.index(_a);_j=b.index(_z,_i);b=b[:_i]+b[_j:]
