# ===== LA FUGA IN MESSICO: il campetto di li', la mappa, il volo =====
r(_c,open('sor/squadremx.js',encoding='utf8').read()+open('sor/campomx.js',encoding='utf8').read()+open('sor/volo.js',encoding='utf8').read()+open('sor/messico2.js',encoding='utf8').read()+open('sor/piccione.js',encoding='utf8').read()+open('sor/piccione2.js',encoding='utf8').read()+open('sor/calcio.js',encoding='utf8').read()+open('sor/chiappe.js',encoding='utf8').read()+open('sor/zolle.js',encoding='utf8').read()+open('sor/calcio2.js',encoding='utf8').read()+_c)
fz('zStad',("zEp()?(CAR&&CAR.sfl||'')+zBn():''].join()","zEp()?(CAR&&CAR.sfl||'')+zBn():'',CAR&&CAR.mx&&!CAR.sfl?'mx':''].join()",1),("zStadDraw(g,W,H,zMu()?3:ZLV(cat),kit,null,w);if(CAR&&CAR.sfl==='rmn1984')","if(CAR&&CAR.mx&&!CAR.sfl)zMxDraw(g,W,H,w);else zStadDraw(g,W,H,zMu()?3:ZLV(cat),kit,null,w);if(CAR&&CAR.sfl==='rmn1984')",1))
i_=b.index('#ui .hxnv{flex:none');b=b[:i_]+open('sor/messico.css',encoding='utf8').read()+b[i_:]
# la scena finisce da sola nella plancia messicana
r("  if(zsMorta){UI.replaceChildren();","  if(zsQui===2){zsQui=false;return;}if(zsMorta){UI.replaceChildren();")
r("zsQui=true;await zsVia(1);const vo=await VO;","zsQui=true;await zsVia(1);const vo=await VO;")
fz('cpPrima',("if(zsIn)return;","if(zsIn||zsQui)return;if(C.mx&&C.mx.sc){zMxScelta(C).then(carHome);return;}",1))
# plancia: Torna in Italia al posto del contratto
r("<section class=\"hxpg\">'+zPgCt(C)+'</section>","<section class=\"hxpg\">'+(C.mx?zPgTorna(C):zPgCt(C))+'</section>")
r("zSwInit(C);zPgOn(C);const q=s=>","zSwInit(C);zPgOn(C);if(C.mx)zOn('mxIt',()=>{if(C.mx.n>=15)zMxTorna(C);});const q=s=>")
r("L.lastChild.textContent=i?ZPGN[i-1]:'';","const NM=k=>k===2&&CAR&&CAR.mx&&!CAR.sfl?'Torna in Italia':ZPGN[k];L.lastChild.textContent=i?NM(i-1):'';")
r("R.firstChild.textContent=i<P.length-1?ZPGN[i+1]:'';","R.firstChild.textContent=i<P.length-1?NM(i+1):'';")

# stemmi, maglie e stoffa delle messicane
fz('zCrest',("if(ZNN[t.name]){zScudo(g,x,y,r,ZNN[t.name],1);return;}","if(ZNN[t.name]){zScudo(g,x,y,r,ZNN[t.name],1);return;}if(ZMXK[t.name]){const e=r*1.1;zMxPosa(g,zMxImg(t.name,'l'),x-e,y-e,2*e,2*e);return;}",1))
r("function zDivisa(g,x,y,s,K){","function zDivisa(g,x,y,s,K){if(zMxCasa(K)){const k=s/376/.83,m=zMxImg(K.name,'m');zMxPosa(g,m,x-3.96*k,y-17.035*k,320*k,340*k);return;}")
r("function zNumM(g,x,y,s,K,n,nome){const c2=cdist","function zNumM(g,x,y,s,K,n,nome){const c2=zMxCasa(K)?zMxCasa(K)[1]:cdist")
fz('sprCell',("+kit.shirt+kit.shorts+kit.socks;","+kit.shirt+kit.shorts+kit.socks+(mS?kit.name:'');",1),("const vv=L===5?","const mS=zMxStoffa(kit,CW,CH),vv=L===5?",1),("tg.fillStyle=col;tg.fillRect(0,0,CW,CH);","if(mS&&li===L-3)tg.drawImage(mS,0,0);else{tg.fillStyle=col;tg.fillRect(0,0,CW,CH);}",1))

# quindici su quindici: la plancia resta li', con Torna in Italia acceso
fz('carHome',("if(C.mx&&C.round>=C.fx.length){zMxFine(C);return;}if(C.round>=C.fx.length&&","if(C.mx&&C.mx.pic){zStad(C.cat,carTeam(C.club),0,'sereno');zMode('pitch');zMxPicc(C);return;}if(C.mx&&C.round>=C.fx.length&&!C.mx.fin){zMxFine(C);return;}if(!C.mx&&C.round>=C.fx.length&&",1),(",0,g.w);",",0,g?g.w:'sereno');",1))
r("  zOn('hTab',carTable);zOn('hPlay',()=>cpPrima(CAR,carGo));","  if(C.mx&&C.mx.fin){const h=UI.querySelector('.hx'),w=document.getElementById('hSw');h.classList.add('fin');document.getElementById('hPlay').disabled=true;h.querySelector('.hxtk .lbl').textContent='Final';w.scrollLeft=w.children[2].offsetLeft;}\n  zOn('hTab',carTable);zOn('hPlay',()=>cpPrima(CAR,carGo));")
r("const g=carMyGame(),me=cpMe();if(C.xm)return '<span class=\"me\">'","const g=carMyGame(),me=cpMe();if(C.mx&&C.mx.fin)return '<span class=\"me\"><b>'+cpNm(C.club)+'</b>&ensp;'+chPosCar()+'.º en la tabla</span>';if(C.xm)return '<span class=\"me\">'")
fz('zClassi',("<td><span class=\"zdot\"","<td>'+(ZMXK[t.name]?'<img class=\"zmxl\" alt=\"\" src=\"mx_l'+('0'+ZMXK[t.name][0]).slice(-2)+'.webp\">':'<span class=\"zdot\"",1),("'+tm.shorts+' 55%)\"></span>'+cpNm","'+tm.shorts+' 55%)\"></span>')+cpNm",1))
fz('zHubSync',("function zHubSync(){","function zHubSync(){stage.classList.toggle('mxh',!!(CAR&&CAR.mx&&!CAR.sfl));",1))

# in partita: terra battuta, tribuna messicana, colori messicani, nomi con gli accenti
r("function isDirt(){return ","function isDirt(){return !!(CAR&&CAR.mx&&!CAR.sfl)||")
r("zMC=()=>zBn()?null:ZCMO[zMondo()]||null;","zMC=()=>zBn()?null:CAR&&CAR.mx&&!CAR.sfl?ZCMX:ZCMO[zMondo()]||null;const ZCMX=['#9a4a26','#7a2a44','58,20,34'];")
fz('commTop',("if(zBn()===14)zAlto14(a,W,H+2*ZPADY);else zStadDraw","if(zBn()===14)zAlto14(a,W,H+2*ZPADY);else if(zEs())zMxDraw(a,W,H+2*ZPADY,'sereno');else zStadDraw",1),("ZSD?['22 giugno','1974']:","ZSD?['22 giugno','1974']:zEs()?['Quinta','División']:",1))
r("zT4=s=>zBn()===34?ZV(s):s,","zT4=s=>zBn()===34?ZV(s):ZMXK[s]?zTitleCase(s).toUpperCase():s,")
# lo stipendio che e' uno scherzo, finche' non rinnovi o cambi squadra
r("const ctNow=C=>{const b=","const ctNow=C=>{if(C.ct.sch&&C.ct.sch===C.ct.lv+1)return [1,0,0];const b=")
r("ok:x=>{C.ct.x=(C.ct.x||[0","ok:x=>{delete C.ct.sch;C.ct.x=(C.ct.x||[0")
fz('zCurNo',("zRighe(g,Q[i].name,","zRighe(g,ZMXK[Q[i].name]?zTitleCase(Q[i].name).toUpperCase():Q[i].name,",1))
# il forziere da 3000
r("['forziere','Forziere di monete','250 monete','2,99 €']","['forziere','Forziere di monete','3.000 monete','2,99 €']")
r("k==='forziere')C.stars+=250","k==='forziere')C.stars+=3000")
r("e.onclick=()=>cpPaga(e.dataset.pg,carShop);","e.onclick=()=>cpPaga(e.dataset.pg,()=>ZSHB&&ZSHB.mx&&CAR.stars>=ZSHB.mx?ZSHB():carShop());")
