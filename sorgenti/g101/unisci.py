import re,json,shutil
b=open('sch/a1/index.html',encoding='utf8').read()
def r(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
r('<title>1 Menu iniziale</title>','<title>Serie Z — Il calcio partendo dal basso</title>')
b=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Serie Z, gioco di carriera calcistica per telefono: parti dalla Terza Categoria e provi ad arrivare in Serie A. Si tira e si passa trascinando il dito e colpendo il pallone al momento giusto; fuori dal campo ci sono allenamenti, soldi, sponsor, negozio e vita privata. Menu illustrato con paesaggio di campagna, musica e impostazioni di difficoltà e volume.">',b,1)
# pulsanti del menu
i=b.index("zOn('mCar',showCareerMenu);zOn('mSingle'");j=b.index("\n",i)
b=b[:i]+"zOn('mCar',showCareerMenu);zOn('mNew',()=>{});zOn('mSingle',zImpApri);}   // La Locura: per ora non apre niente"+b[j:]
i=b.index("['mCar','mNew','mSingle'].forEach((id,i)=>{zOn(id,id===");j=b.index("\n",i);b=b[:i]+b[j:]
r("const ZVER={m1:","UI.addEventListener('pointerdown',e=>{if(e.target.closest&&e.target.closest('.zmb'))SND.tasto(0);});UI.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.closest('.zmb'))SND.tasto(0);});\nconst ZVER={m1:")
# musica: accompagna le schermate, tace in partita
r("  const vol=()=>{if(!A)return;mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus),A.currentTime,.03);","  let amb=1;const scena=v=>{if(v===amb||!A)return;amb=v;mus.gain.cancelScheduledValues(A.currentTime);mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus)*v,A.currentTime,v?.5:.35);};\n  const vol=()=>{if(!A)return;mus.gain.setTargetAtTime(MV*zVol(ZIMP.mus)*amb,A.currentTime,.03);")
r("return {vol,verso,on,","return {scena,vol,verso,on,")
r("buildTexts();newMatch();\n","setInterval(()=>SND.scena(UI.style.display==='none'||(MATCH&&MATCH.started&&!MATCH.over&&st!=='hub')?0:1),200);\nbuildTexts();newMatch();\n")
# difficolta': Media = il gioco com'era; Facile e Difficile cambiano pallone, portiere, pressione e forza dell'avversario
r("const ROLL={","const zDif=(f,d)=>ZIMP.dif===0?f:ZIMP.dif===2?d:1;   // facile, difficile (media = 1)\nconst ROLL={")
r("const dur=ROLL[CATEGORIA]*rand(0.92,1.08);","const dur=ROLL[CATEGORIA]*zDif(1.18,.85)*rand(0.92,1.08);")
r("rand(-0.08,0.1))/KQ[CATEGORIA]","rand(-0.08,0.1))/(KQ[CATEGORIA]*zDif(.88,1.1))",2)
r("k.x+=k.dive*8.5*KQ[CATEGORIA]*f*dt","k.x+=k.dive*8.5*KQ[CATEGORIA]*zDif(.9,1.07)*f*dt")
r("2.6*KQ[CATEGORIA]*dt","2.6*KQ[CATEGORIA]*zDif(.9,1.07)*dt")
r("v=PRESS[CATEGORIA]*(1.15","v=PRESS[CATEGORIA]*zDif(.82,1.18)*(1.15")
r("STRDIFF=(me.str-op.str)/100-(C.hard?.09:0);","STRDIFF=(me.str-op.str)/100-(C.hard?.09:0)+(ZIMP.dif===0?.07:ZIMP.dif===2?-.07:0);")
# pulizia del riquadro di prova
b=re.sub(r"\n#zProva[^\n]*","",b);b=re.sub(r"\n@media\(max-height:700px\)\{#zProva[^\n]*","",b);b=re.sub(r"\n@keyframes zpr[^\n]*","",b)
r("@media(max-height:700px){#zProva div{min-height:29px!important}#zProva button{height:29px!important}}","")
r("setTimeout(()=>{const w=document.getElementById('zProva');if(w)w.classList.add('su');},ZCALM?0:4.5*ZBT);","")
i=b.index("const ZTAG=")+11;j=b.index(";\nconst ZSP",i);T=json.loads(b[i:j]);b=b[:i]+json.dumps({'frecce':T['frecce']},ensure_ascii=False)+b[j:]
open('g101/g101.html','w',encoding='utf8').write(b);open('g101/pub/dbg.html','w',encoding='utf8').write(b.replace("requestAnimationFrame(loop);\n})();","window.__ev=c=>eval(c);requestAnimationFrame(loop);\n})();"))
shutil.copy('sch/a1/f1.mp3','g101/pub/f1.mp3');print(len(b),[m for m in re.findall('zProva',b)])
