
# ================= BACHECA DELLE SFIDE v2 (alt7): campo vero a destra, mobile nuovo, premi illustrati, numero sul piedistallo, niente scatti =================
# Righe da aggiungere in fondo a g102/partita.py. Servono: g102/bacheca.js, g102/bacheca.css, premi.json (accanto a g102/) e in g102/pub: premi.webp, premi_g.webp, campo_dx.webp
_bj=open('g102/bacheca.js',encoding='utf8').read();_bc=open('g102/bacheca.css',encoding='utf8').read()
_bm=json.load(open('g102/premi.json',encoding='utf8'))['premi'];_bj=_bj.replace('/*@@MAPPA*/{}',json.dumps({k:v['i'] for k,v in _bm.items()},separators=(',',':')))
_ba,_r=_bj.split('//@@TESTA\n');_bt,_r=_r.split('//@@MEZZO\n');_bz,_r=_r.split('//@@CODA\n');_bk,_bp=_r.split('//@@APRI\n')
# la vecchia zSfide: restano solo la scheda (apri, chiudi, tocchi), tutto il resto e' nuovo
_i=b.index('async function zSfide(D,torna){');_j=b.index('\nfunction zSfApri(){',_i);_v=b[_i:_j];_k=b.index('\nfunction ',_j+9)
_a1=_v.index("const sk=Q('.sk');function apri(b){");_a2=_v.index("\n  o.fuori=()=>{");_a3=_v.index("\n  const chiudi=",_a2);_a4=_v.index("\n  // ---- ritorno",_a3)
assert _a1<_a2<_a3<_a4
b=b[:_i]+_ba+_bt+'  '+_v[_a1:_a2]+'\n'+_bz.rstrip('\n')+_v[_a3:_a4]+'\n'+_bk.rstrip('\n')+'\n'+_bp.strip('\n')+b[_k:]
for _n in ('zSfide','zSfApri','zBaPrep','zBaIdle','zBaCostruisci','zBaPremio','zBaNum','zBaArte','zBaButta','zBaFirma','zBaMask','zBaVisti','zBaImg'):assert len(re.findall(r'function '+_n+r'\(',b))==1,_n
for _n in ('const ZBA=','const ZBAM=','const ZBAC=','const zBaPos='):assert b.count(_n)==1,_n
r(".zfl{backface-visibility:hidden}",".zfl{backface-visibility:hidden}\n"+_bc)
# col menu fermo si prepara la bacheca in anticipo
r("zOn('mSfi',zSfApri);}","zOn('mSfi',zSfApri);zBaIdle();}")
