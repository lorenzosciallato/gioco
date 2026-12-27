// ================= I SUONI · un banco per livello e per epoca, caricato solo quando serve =================
const ambient=()=>{},sfx=(n,a,b)=>{try{ZTIFO.ev(n,a,b);}catch(e){}};
const ZTIFO=(()=>{const F={},B={},NO={},SHOT=['Conclusioni','Tiri lunghi','Calci piazzati','Colpi di testa'],IN=['comm','aim','strike','hit','fly','result','final','scena','drib'];
  // sfida -> banco e fischietto: N oggi, P paese, M anni 60-80, V anni 30-40, A 1908; la Tregua non ha arbitro
  const OT=['ott','M'],WE=['wem','N'],EP={vrc1922:['e13','A'],sas1914:['e14',''],ita1934:['e34','V'],spz1944:['e44','V'],npl1962:['nap','M'],cgl1970:['cag','M'],zai1974:['zai','M'],mln1983:OT,rmn1984:OT,vrn1985:OT,laz1987:OT,smd1992:WE,ita1990:WE,vcz1998:WE,msr2002:['bhu','N'],scl2026:['sc','P']};
  const MUS={vrc1922:['mgram'],spz1944:['mrad','mval']},DET=[null,['bum'],['tam2','tam2','bum'],['tam3','tam3','bum']];
  let lv=-1,fi='',ap='',letto=null,giu=0,gk=1,pv=null,shot=false,ohT=-9,golK='',hub=0,onda=0,alt=0,appT=-9,dT=0,dU='',scop=0,M0=null,te=0,bT=0,bV=0,mk=-9,rT=-9,wT=-9,t0=0,iT=-99,tF=0,arm=0,V=[],mu=null,muD=null,scn=0,X=[],a0=-99,gT=-99,gu=-9,cT=0,cK='',cH=null;
  const ora=()=>SND.ctx?SND.ctx.currentTime:0,uno=(...a)=>a[Math.floor(Math.random()*a.length)],rnd=(a,b)=>a+Math.random()*(b-a);
  const zEr=()=>TRIAL||ZJP||ZDC||ZUD?'':ZSD?'zai1974':ZDR?ZDR.Y.id||ZDR.id:ZRG?(ZRX&&!ZRG.solo?ZRX.id:''):CAR&&CAR.sfl||'',E_=()=>EP[zEr()];
  const liv=c=>{const e=E_();if(e)return e[0];const z=ZLV(c);return z<3?0:z<5?1:z<7?2:3;},fis=()=>{const e=E_();return 'f'+(e?e[1]:lv===0?'P':'N');},cuo=()=>!TRIAL&&zBn()>0,era=()=>typeof lv==='string',pieno=()=>zLvT(CATEGORIA)/8;
  // in piu' rispetto al banco: tamburi, neve a Verona, estate alla Lazio, radioline, fumogeni della finale
  const extra=()=>{const e=zEr(),L=[];if(lv===2)L.push('tam2');if(lv===3)L.push('tam3');if(e==='vrn1985'&&WEATHER==='neve')L.push('nev');if(e==='laz1987'&&WEATHER==='sereno'&&(CAR.po||[4,5,6,7].includes(new Date((CAR.fx[CAR.round]||{}).date||0).getMonth())))L.push('est');if(e==='laz1987'||e==='vrn1985')L.push('rad');if(e==='rmn1984'&&/finale/i.test(cpLab())&&!/semi|quart|ottav/i.test(cpLab()))L.push('fum');if(e==='rmn1984')L.push('rmn');return L;};
  const file=k=>F[k]||(F[k]=new Promise((ok,no)=>{const s=document.createElement('script');s.src='suoni'+k+'.js';s.onload=()=>{const Z=window.ZSTAD||{},q=k===''?'comuni':k;ok(Z[q]);delete Z[q];s.remove();};s.onerror=()=>{delete F[k];NO[k]=performance.now();s.remove();no();};document.head.appendChild(s);}));
  const dec=k=>{const C=SND.ctx;if(!C||B[k])return B[k]&&B[k].p||Promise.resolve();if(NO[k]&&performance.now()-NO[k]<15000)return Promise.resolve();const o=B[k]={};return o.p=file(k).then(R=>Promise.all(Object.keys(R).map(n=>{const s=atob(R[n]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Promise((y,z)=>{const q=C.decodeAudioData(u.buffer,y,z);if(q&&q.catch)q.catch(z);}).then(b=>{let a=0;if(k===''||k==='cuo'){const d=b.getChannelData(0);let m=0;for(let i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));while(a<d.length&&Math.abs(d[a])<m*.12)a++;a=Math.max(0,a/b.sampleRate-.002);}o[n]={b,a};}).catch(()=>{});}))).then(()=>{o.ok=1;delete F[k];}).catch(()=>{delete B[k];});};
  const pronto=k=>!!(B[k]&&B[k].ok)||!!NO[k];
  const suona=(x,v,o)=>{o=o||{};const C=SND.ctx;if(!C||!x||!(v>0))return null;const s=C.createBufferSource(),g=C.createGain(),n=C.currentTime+(o.t||0);s.buffer=x.b;s.playbackRate.value=o.r||1;let u=s;if(o.lp){const f=C.createBiquadFilter();f.type='lowpass';f.frequency.value=o.lp;s.connect(f);u=f;}u.connect(g);g.connect(SND.efx);if(o.su){g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(v,n+o.su);}else g.gain.value=v;
    if(o.giro){const D=Math.round(x.b.duration-.3);s.loop=true;s.loopStart=.12;s.loopEnd=D+.12;}s.start(n,(x.a||0)+(o.da||0));const h={s,g,n:o.n||'',f:o.giro?1e9:n+x.b.duration/(o.r||1)};s.onended=()=>{h.f=0;V=V.filter(q=>q!==h);};if(o.n)V.push(h);return h;};
  const play=(k,n,v,o)=>{let x=B[k]&&B[k][n];if(k===''&&cuo()){const c=B.cuo&&B.cuo[n==='c2'?'c1':n];if(c)x=c;}return suona(x,v,o);};
  // suoni lunghi con un nome: si possono sfumare. lun aspetta il banco, ma se arriva tardi lascia perdere
  const spegni=(h,d)=>{const n=ora(),g=h.g.gain;try{if(g.cancelAndHoldAtTime)g.cancelAndHoldAtTime(n);else{const v=g.value;g.cancelScheduledValues(n);g.setValueAtTime(v,n);}g.setTargetAtTime(0,n,d/3);h.s.stop(n+d*1.6);}catch(e){}h.f=0;},taci=(d,...L)=>{for(const h of V.slice())if(!L.length||L.includes(h.n)){spegni(h,d);V=V.filter(q=>q!==h);}},vivo=n=>V.some(h=>h.n===n);
  const lun=(k,n,v,o)=>{const t=performance.now(),q=ap;return dec(k).then(()=>{const r=(performance.now()-t)/1000;if(r>2.5||q!==ap)return;play(k,n,v,Object.assign({n},o,{t:Math.max(0,(o&&o.t||0)-r)}));});};
  const mio=()=>MATCH&&MATCH.away?.75:1,vg=()=>TRIAL?.55:era()?.96:.84+.16*pieno(),r1=()=>rnd(.985,1.015);
  const sale=(v,d)=>{const n=ora();if(n>bT||v>=bV){bV=v;bT=n+(d||1.2);}};                                              // un'ondata del pubblico: sale, poi si scioglie da sola
  const abbassa=(k,d)=>{giu=ora()+d;gk=k;};                                                                               // quando il pubblico reagisce, il brusio si fa da parte
  const delus=(k,t)=>{const b=B[lv]||{};scop^=1;play(lv,b.no2&&scop?'no2':'no1',k*vg(),{t,r:rnd(.97,1.02),n:'no'});};
  const delusi=(k,m)=>{const n=ora();if(n-ohT<(m||1.6)||n<tF)return;ohT=n;abbassa(.62,3.6);bV=0;bT=0;delus((k||1)*mio(),.02);};
  const plaudi=(k,t)=>{const n=ora();if(n-appT<2.2||n<tF)return;appT=n;abbassa(.8,2);play(lv,'app',k*vg(),{t:t||0,r:rnd(.98,1.02)});};
  const caldo=()=>B[lv].caldo||B[lv].fondo,kc=()=>B[lv]&&B[lv].caldo?1:2;                                                 // le epoche hanno un solo pubblico: quando si scalda e' lui stesso che cresce
  const botto=(v,t)=>play('','bum'+uno(1,2,3),v*rnd(.7,1),{t:t||0,r:rnd(.88,1.08),lp:rnd(2400,5500)}),festa=()=>{const z=zLvT(CATEGORIA);if(era()||z<4)return;for(let i=0,N=z<7?1:2;i<N;i++)botto(.28+.03*z,1+i*.9+Math.random()*.7);};
  // ---- pallone
  const calcia=(f,v,t)=>play('',f>.72?'c2':'c1',v,{t:t||0,r:rnd(.96,1.04)-.05*f}),tocca=(v,t)=>play('','tc',v,{t:t||0,r:rnd(.93,1.07)});
  const fischia=(v,t)=>{const n=ora();if(n<tF||!fi||fi==='f')return;wT=n;play(fi,'uno',v||1,{t:t||0,r:rnd(.995,1.005),n:'fi'});};
  const guanto=(v,t)=>{const n=ora()+(t||0);if(n-gu<.45)return;gu=n;play('','gu',v,{t:t||0,r:r1()});};                    // la respinta avvisa due volte: un colpo solo
  const lui=()=>!!(ZRG&&st==='scena'&&M&&M.rg),aw=()=>!!(MATCH&&MATCH.away);                                          // dal dischetto tira l'avversario e io sto in porta
  const boato=(v,t,dur)=>{taci(.4,'no','ins','gol');abbassa(.5,dur||3.4);gT=ora();play(lv,B[lv]&&B[lv].gol2&&(alt^=1)?'gol2':'gol1',vg()*v,{t:t||0,r:r1(),n:'gol'});sale(.9,6.5);};
  const male=(k,t)=>{taci(.5,'gol');ohT=ora();abbassa(.6,4.6);bV=0;bT=0;delus(k,t||.03);};
  // i rigori raccontati dalla telecronaca: tiro, esito, e la gente che risponde
  const dischetto=(io,ok,x)=>{calcia(.7,.7);const t=.42;if(ok)play('','re',.75,{t,r:r1()});else if(/parato|portiere/.test(x))guanto(.8,t);else if(/palo|traversa/.test(x))play('',uno('pa1','pa2'),.8,{t,r:r1()});if(io===ok)boato(aw()?.75:.9,t+.08);else male(.95*mio(),t+.1);};
  // come va a finire: un finale vinto non copre il boato che sta gia' suonando, uno perso non ripete la delusione
  const esito=v=>{const n=ora();if(v===1){if(n-gT<3&&vivo('gol')){sale(1,7);return;}boato(1.05);}else if(v===2)plaudi(1.1,.1);else if(n-ohT>3.5)male(.95);};
  // vinta o no: ogni sfida ha la sua regola. 1 riuscita, 0 fallita, 2 si va ai rigori o si e' vinto senza farcela
  const bilancio=()=>{const h=score.h,a=score.a,W=h>a?2:0;if(ZSD)return h>=a?1:0;if(ZDR){const Y=ZDR.Y;if(Y.tre)return h===3&&a===2?1:W;if(Y.ex)return h===Y.ex[0]&&a===Y.ex[1]?1:W;if((Y.wem||Y.rg)&&h===a)return 2;return h-a>=Y.m?1:W;}return h>a?1:h<a?0:2;};
  // la frase della telecronaca col suo tocco: piano, e solo se il pallone non l'hai appena mosso tu
  const fra=v=>{if(ora()-wT>3)fischia(v,.1);},FR=[[/dell'Argentina lo para/,()=>{calcia(.7,.6);guanto(.7,.4);male(.95,.5);}],[/^Espulso/,()=>{fischia(.9,.1);plaudi(.9,.9);}],[/fuorigioco/i,()=>fra(.6)],[/^(rigore|punizione|calcio piazzato).* per /i,()=>{fra(.75);if(/batte/.test(FR.x))calcia(.6,.36,1.1);}],[/^calcio d'angolo/i,()=>calcia(.5,.34,.7)],[/\bpara\b|parata|blocca|\bvola\b|ci mette il corpo|provvede/i,()=>guanto(.42,.12)],[/traversa!|palo\b|colpisce la traversa/i,()=>{calcia(.5,.3);play('',uno('pa1','pa2'),.34,{t:.3,r:r1()});}],[/di testa|cross|traversone|palla in (mezzo|area)/i,()=>{calcia(.5,.34);play('','te',.36,{t:.62,r:rnd(.95,1.05)});}],[/barriera|murata/i,()=>{calcia(.6,.36);tocca(.5,.22);}],[/tiro|punizione|rigore|angolo|conclusione|spazza|allontana|scampato|alta sopra|spegne sul|termina tra|^fuori$/i,()=>calcia(.6,.38)],
    [/palla|passaggio|imbucat|metri|spinge|attacca|sfond|avanz|avanti|contropiede|ripartono|corrono|affacciano|sortita|dribbling|inserisce|zona d'attacco|si gioca|scivola/i,()=>{tocca(.5);if(Math.random()<.6)tocca(.38,rnd(.28,.42));if(lv==='e14'&&Math.random()<.4)play(lv,'nev',.45,{t:.1,r:rnd(.94,1.05)});}]];
  const riga=x=>{const n=ora(),io=x&&x.startsWith(HOME.name+' ');if(x&&MATCH.so&&(io||x.startsWith(AWAY.name+' '))&&/ (segna|sbaglia|lo manda|prende|colpisce)/.test(x)){dischetto(io,/ segna/.test(x),x);return;}if(st!=='comm'||n-mk<2.6||n-rT<.45||n<tF||!x)return;for(const [q,f] of FR)if(q.test(x)){rT=n;FR.x=x;f();return;}};
  const n9=()=>ora(),segna=me=>{const k=(MATCH?MATCH.min:0)+'|'+score.h+'|'+score.a+(ZRG&&!ZRG.solo?'|'+ZRG.a.length+'|'+ZRG.b.length+'|'+me:MATCH&&MATCH.so?'|'+MATCH.so.a.length+'|'+MATCH.so.b.length:'');if(!TRIAL&&k===golK)return;golK=k;const aw=MATCH&&MATCH.away;alt^=1;const g=()=>B[lv]&&B[lv].gol2&&alt?'gol2':'gol1';taci(.4,'no','ins','gol');
    if(me||aw){if(me)gT=n9();abbassa(.5,me?3.4:2.2);play(lv,g(),vg()*(me?aw?.98:1.12:.92),{r:r1(),n:'gol'});sale(me?.9:.7,me?6.5:3.4);if(me){if(!TRIAL)festa();if(lv==='e44')play(lv,'cam',.6,{t:.5});if(B.fum&&B.fum.fum)play('fum','fum',.8,{t:1.4});}}
    else{ohT=n9();abbassa(.6,4.6);bV=0;bT=0;delus(1,.03);play(lv,'gol1',.12*vg(),{t:.1,lp:1100});}};
  // ---- prima della partita: ogni epoca si apre a modo suo, mentre c'e' il cartello
  const AP={npl1962:()=>{lun('nap','acc',.8);lun('nap','sig',.9,{t:1.7});},cgl1970:()=>lun('cag','pro',1,{su:.4}),vrc1922:()=>lun('e13','pia',.9,{su:.15}),spz1944:()=>lun('e44','sir',1,{t:.5,lp:1500}),mln1983:()=>lun('ott','vhs',.8,{t:.1})};for(const k of['rmn1984','vrn1985','laz1987'])AP[k]=AP.mln1983;
  const apre=id=>{ap=id;a0=-99;if(!SND.ctx)return;if(AP[id])a0=ora();taci(.3);dec('');const e=EP[id];if(e){dec(e[0]);if(e[1])dec('f'+e[1]);}if(AP[id])AP[id]();};
  const ev=(n,a,b)=>{if(!SND.ctx||!(TRIAL||MATCH))return;
    if(n==='colpo'){const h=M.type==='E',f=aim?aim.power:.7,p=(STAT.potenza||0)/100;taci(.3,'ins');if(h)play('','te',1,{r:rnd(.95,1.04)});else calcia(f+.15*p,.62+.38*f);mk=ora();}
    else if(n==='calcio'){taci(.3,'ins');if(ora()-mk>.9)calcia(.5,.7);mk=ora();if(lv==='e14')play(lv,'nev',.8,{t:.12,r:rnd(.94,1.05)});shot=!!(ZDC||ZUD||ZRG||MATCH&&MATCH.so||M.type==='P')||M.half==='opp'&&(SHOT.includes(M.cat)||M.type==='E'&&M.cat!=='Passaggi corti');sale(shot?1:.4,shot?1.5:.6);}
    else if(n==='mira'){if(lv===3&&M&&M.half==='opp'&&SHOT.includes(M.cat)&&ora()-iT>70&&Math.random()<.45){iT=ora();play(lv,'ins',.7,{su:.1,n:'ins'});}}
    else if(n==='tiro'){mk=ora();if(ZSD&&st==='scena'){play('','c2',.95);play(lv,'sor',1,{t:.4,n:'sor'});return;}calcia(.7,.8);shot=true;sale(1,1.5);}
    else if(n==='tocco'){tocca(.95);mk=ora();if(!TRIAL&&M&&st!=='hub'){plaudi(mio()*(M.dist>=20||M.type==='B'||M.type==='K'?1.05:.72),.12);sale(.5,1);}}
    else if(n==='attacco'){sale(a==='h'?.8:.6,2.2);}
    else if(n==='sfuma'){if(a==='h')delusi(.42,5);else if(MATCH.away)delusi(.36,5);else if(Math.random()<.5)plaudi(.5,.05);}
    else if(n==='parata'){guanto(1);if(lui()){mk=ora();boato(1.1,.06,3);}else delusi(shot?.95:.7,shot?1.6:3);shot=false;}
    else if(n==='palo'){play('',uno('pa1','pa2'),1,{r:r1()});const n=ora();if(!(ZDC&&ZDC.tg)&&n-ohT>1.6){ohT=n;abbassa(.6,4);bV=0;bT=0;delus(mio(),.16);}shot=false;}
    else if(n==='gol'){if(st==='fly')play('','re',.95,{r:r1()});shot=false;segna(true);}
    else if(n==='subito'){play('','re',.7,{r:r1()});segna(false);}
    else if(n==='nostra'){play('','gu',1,{r:r1()});if(!TRIAL){if(MATCH.away)delus(.7,.1);else{appT=-9;plaudi(1,.1);}}}
    else if(n==='spazza'){calcia(.6,.55);mk=ora();}
    else if(n==='oh'){if(st==='comm'||st==='scena')segna(false);}
    else if(n==='fuori'){if(a==='Fuorigioco'){fischia(.85);delusi(.5,3);}else if(lui()){mk=ora();boato(.95,.05,3);}else if(shot||ZDC||ZUD)delusi(a==='Fuori'?.95:.8);else if(!TRIAL&&M&&M.half==='opp')delusi(.4,4);shot=false;}
    else if(n==='esito')esito(a);
    else if(n==='fallo')fischia(.9);
    else if(n==='riga'){riga(b);if(!a||a==='n')return;sale(a==='h'?.45:.34,1);}
    else if(n==='fischio'){if(a!=='fine'){const via=MATCH&&!MATCH.started;if(via){taci(1.4,'acc','sig','pia','pro','vhs');sale(.8,2);if(lv==='sc')play(lv,'cor',.8,{t:1.1});play('','c1',.4,{t:.75,r:rnd(.96,1.04)});}fischia(1);if(via)mk=ora();else if(MATCH&&MATCH.halftime)play(lv,'app',vg()*.9,{t:.9});return;}
      // la fine: il triplice intero, una volta sola e senza niente sopra; in trincea chiude l'armonica
      const n=ora();if(n<tF)return;taci(.12,'fi','ins');const x=B[fi]&&B[fi].tre;if(x){tF=n+x.b.duration;play(fi,'tre',1,{n:'tre'});}else tF=n+4;const W=bilancio(),t=x?2.6:.3;if(lv==='e14'){play(lv,'app',.8,{t});arm^=1;play(lv,arm?'arm1':'arm2',.9,{t:1.7,n:'arm'});}else if(!W)delus(.9*mio(),t);else{abbassa(.7,6);play(lv,W===1?'gol1':'app',vg()*mio()*(W===1?.8:.95),{t,su:.2,n:'gol'});}}};
  const giro=(n,x,da)=>{const C=SND.ctx,s=C.createBufferSource(),g=C.createGain();s.buffer=x;s.loop=true;const D=Math.round(x.duration-.3);s.loopStart=.12;s.loopEnd=D+.12;g.gain.value=0;s.connect(g);g.connect(SND.efx);const o=da==null?Math.random()*D:da%D;s.start(n,.12+o);return {s,g,o};};
  // ---- qualcosa da lontano, ogni tanto: mai due volte di fila la stessa se ce n'e' un'altra
  const lontano=()=>{const L=era()?['det','det2'].filter(k=>B[lv][k]):(DET[lv]||[]).slice();if(B.rad&&B.rad.rad)L.push('rad');const P=L.filter(k=>k!==dU),k=(P.length?uno(...P):L[0]);dU=k;if(!k)return;const v=rnd(.55,.95),o={r:rnd(.97,1.03),n:'det'};if(k==='bum')botto(.24);else if(k==='rad')play('rad','rad',v,o);else if(k[0]==='t')play(k,'tam',v,o);else play(lv,k,v,o);};
  // ---- la musica d'epoca nei menu di Vercelli e di La Spezia, al posto di quella del gioco
  const vm=()=>.85*zVol(ZIMP.mus),smorza=(h,n)=>{h.g.gain.cancelScheduledValues(n);h.g.gain.setTargetAtTime(0,n,.16);try{h.s.stop(n+1);}catch(e){}},musica=n=>{const L=CAR&&ZHUB&&!document.getElementById('zcur')?MUS[CAR.sfl]:null;
    if(mu&&mu.L!==L){muD={L:mu.L,i:mu.i,da:n-mu.t};smorza(mu,n);mu=null;}if(!L)return;
    if(mu){if(n<mu.fine){const v=vm();if(Math.abs(v-mu.v)>.004){mu.v=v;mu.g.gain.cancelScheduledValues(n);mu.g.gain.setTargetAtTime(v,n,.05);}if(n>mu.fine-14)dec(L[(mu.i+1)%L.length]);return;}muD={L,i:(mu.i+1)%L.length,da:0};mu=null;}
    // si riprende da dov'era, come una radio lasciata accesa; finito un pezzo si aspetta un attimo e parte l'altro
    const D=muD&&muD.L===L?muD:{i:0,da:0},k=L[D.i];if(!pronto(k)){dec(k);return;}const x=B[k]&&B[k].m;if(!x)return;const C=SND.ctx,s=C.createBufferSource(),g=C.createGain(),da=D.da<x.b.duration-3?D.da:0,v=vm();s.buffer=x.b;s.connect(g);g.connect(SND.out);g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(v,n+(da?1:.15));s.start(n,da);mu={L,i:D.i,s,g,t:n-da,v,fine:n+x.b.duration-da+1.4};};
  // il brusio e' sempre acceso, dal prima del calcio d'inizio alla fine; il pubblico caldo gli sale sopra con la tensione
  const via=(n,d)=>{if(!letto)return;const L=letto;letto=null;for(const q of [L.a,L.b,L.c])if(q){q.g.gain.cancelScheduledValues(n);q.g.gain.setTargetAtTime(0,n,d);try{q.s.stop(n+d*5.5);}catch(e){}}};
  const segui=()=>{const C=SND.ctx;if(!C||C.state!=='running')return;const n=C.currentTime,dt=Math.min(.1,n-t0);t0=n;musica(n);if(!document.getElementById('zLu'))taci(1.2,'fan');const ok=(MATCH||TRIAL)&&!ZHUB&&IN.includes(st);
    if(ZHUB){if(!hub)hub=n;else if(hub>0&&n-hub>1.2){hub=-1;dec('');if(CAR&&CAR.cat){const k=liv(CAR.cat);if(!B[k])file(k).catch(()=>{});}}}else hub=0;
    if(!ok){scn=0;if(letto){via(n,.45);for(const h of V.slice())if(h.n==='gol'){spegni(h,3);V=V.filter(q=>q!==h);}taci(.7);cH=null;cT=0;tF=0;if(lv==='nap'&&(!MATCH||MATCH.over))play(lv,'spe',.8,{t:.15});}return;}
    const k=liv(CATEGORIA);if(k!==lv||MATCH!==M0){if(k!==lv)via(n,.3);lv=k;golK='';try{X=extra();}catch(e){X=[];}}fi=fis();dec('');dec(lv);if(fi!=='f')dec(fi);if(cuo())dec('cuo');for(const x of X)dec(x);
    if(MATCH!==M0){M0=MATCH;golK='';shot=false;te=0;bT=0;tF=0;onda=n+4;dT=n+rnd(12,32);const T=['',lv,fi,cuo()?'cuo':'',...X];for(const q in B)if(!T.includes(q)&&B[q].ok)delete B[q];}
    const Z=ZSD&&st==='scena'?1:0;if(Z!==scn){scn=Z;if(Z){if(B.zai&&B.zai.att)play('zai','att',1,{giro:1,su:.5,n:'att'});else scn=0;}else taci(1.6,'att');}
    if(letto&&letto.k!==lv)via(n,.3);
    if(!letto&&B[lv]&&B[lv].ok&&B[lv].fondo&&X.every(pronto)){const f=X.includes('nev')&&B.nev&&B.nev.fondo||B[lv].fondo;const a=giro(n,f.b);letto={k:lv,a,b:giro(n,caldo().b,B[lv].caldo?null:a.o+rnd(5,9)),c:X.includes('est')&&B.est&&B.est.fondo?giro(n,B.est.fondo.b):null,va:0,vb:0,m:kc()};if(letto.c)letto.c.g.gain.setTargetAtTime(.9,n,.8);}
    if(!letto)return;if(n>a0+2.4&&!document.getElementById('zcur'))taci(2.6,'pro');
    if(n>onda){onda=n+5+Math.random()*7;sale(.28+Math.random()*.3,.8+Math.random()*1.2);}
    if(n>dT&&!TRIAL){if(st==='hit'||st==='strike'||st==='fly'||st==='final'||scn||n<giu+1.5)dT=n+4;else{dT=n+rnd(25,60);lontano();}}
    const opp=M&&M.half==='opp',base=scn?0:st==='strike'||st==='hit'?(opp?.72:.42):st==='aim'?(opp?.36:.24):st==='fly'?(shot?1:.4):st==='scena'?.4:.14,to=Math.max(base,n<bT?bV:0);
    te+=(to-te)*(1-Math.exp(-dt/(to>te?(st==='strike'?.9:.22):1.5)));
    const te_=ap==='npl1962'?[1.9,5]:[.8,2.6],ing=Math.max(0,Math.min(1,(n-a0-te_[0])/te_[1])),g=vg()*(scn?.25:1)*ing*(B.rmn?1.12:1),du=n<giu?gk:1,va=g*du,vb=letto.m*g*(n<giu?.4*gk:letto.m>1?.32+.68*te:.5+.8*te);if(Math.abs(va-letto.va)>.01){letto.va=va;letto.a.g.gain.setTargetAtTime(va,n,.25);}if(Math.abs(vb-letto.vb)>.012){letto.vb=vb;letto.b.g.gain.setTargetAtTime(vb,n,vb<letto.vb?.12:.05);}curva(n,ing);};
  // Roma 1984: la curva canta quasi sempre. I cori si danno il cambio ogni 20-40 secondi e si abbassano quando tutto lo stadio reagisce
  const curva=(n,ing)=>{const K=B.rmn&&B.rmn.ok?['coro1','coro2','bolgia'].filter(k=>B.rmn[k]):[];if(!K.length)return;if(n>cT){cT=n+rnd(20,40);const P=K.filter(k=>k!==cK),k=P.length?uno(...P):K[0];if(cH&&cK===k)return;if(cH){spegni(cH,3);V=V.filter(q=>q!==cH);}cK=k;cH=play('rmn',k,.001,{giro:1,n:'coro'});if(cH)cH.v=0;}
    if(cH){const v=(n<giu?.45:st==='final'?.7:.8+.35*te)*ing;if(Math.abs(v-cH.v)>.02){cH.v=v;cH.g.gain.setTargetAtTime(v,n,n<giu?.25:.9);}}};
  const fan=(n,v)=>{const A=SND.ctx;if(!A||A.state!=='running')return;const x=performance.now(),go=b=>{if(b&&performance.now()-x<400)suona({b,a:0},v,{n:n==='fan2'?'stacco':'fan'});},b=ZSUB[n+'_'];b?go(b):zSuoP(n).then(go);};
  const zitto=d=>{const P=pv;pv=null;if(!P)return;const n=ora();for(const q of P.g)try{q.gain.cancelScheduledValues(n);q.gain.setTargetAtTime(0,n,(d||.4)/3);}catch(e){}for(const s of P.s)try{s.stop(n+(d||.4)+.3);}catch(e){}clearTimeout(P.t);};
  const prova=async(c,q)=>{zitto(.25);const C=SND.ctx;if(!C)return 0;const k=liv(c),T=pv={g:[],s:[],t:0};for(const x in B)if(x!==''&&x!==''+k&&x!==''+lv&&B[x].ok)delete B[x];await Promise.all([dec(''),dec(k)]);if(pv!==T||!B[k]||!B[k].fondo)return 0;
    const n=C.currentTime+.05,v=.84+.16*zLvT(c)/8,A=giro(n,B[k].fondo.b),D=giro(n,(B[k].caldo||B[k].fondo).b),Z=C.createGain();A.g.gain.setTargetAtTime(v,n,.2);D.g.gain.setValueAtTime(.5*v,n);D.g.gain.linearRampToValueAtTime(1.3*v,n+2.3);Z.gain.value=v;Z.connect(SND.efx);
    const via=(p,m,t,k)=>{const x=B[p]&&B[p][m];if(!x)return 0;const s=C.createBufferSource();s.buffer=x.b;const w=C.createGain();w.gain.value=k||1;s.connect(w);w.connect(Z);s.start(n+t,x.a);T.s.push(s);return x.b.duration;},giuA=()=>{A.g.gain.setTargetAtTime(.62*v,n+2.7,.2);D.g.gain.setTargetAtTime(.2*v,n+2.6,.15);};via('','c2',2.0,.9);let d;if(q==='palo'){via('',uno('pa1','pa2'),2.5);d=via(k,'no1',2.68);giuA();}else if(q==='gol'){const z=zLvT(c);if(z>3)via('','bum'+uno(1,2,3),3.8,.28+.03*z);via('','re',2.62);d=via(k,'gol1',2.62);D.g.gain.setTargetAtTime(.2*v,n+2.7,.15);A.g.gain.setTargetAtTime(.5*v,n+2.7,.2);A.g.gain.setTargetAtTime(v,n+7,1.5);D.g.gain.setTargetAtTime(.5,n+7,1.5);}else if(q==='app'){via('','tc',2.5);d=via(k,'app',2.55);D.g.gain.setTargetAtTime(.55,n+3.4,.6);}else{via('','gu',2.55);d=via(k,'no1',2.58);giuA();}
    T.g.push(A.g,D.g,Z);T.s.push(A.s,D.s);T.t=setTimeout(()=>{if(pv===T)zitto(1.2);},(2.6+d)*1000);return 2.6+d;};
  return {ev,segui,liv,prova,zitto,apre,fan,get muto(){return !!(CAR&&MUS[CAR.sfl]);},get pv(){return !!pv;},get banchi(){return B;},get stato(){return {er:zEr(),lv,fi,letto:letto&&[+letto.va.toFixed(2),+letto.vb.toFixed(2),letto.c?1:0],shot,te:+te.toFixed(2),V:V.map(h=>h.n),mu:mu&&mu.L[mu.i],X,B:Object.keys(B)};},dett(){dT=0;}};})();
