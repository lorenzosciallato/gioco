// ================= SFIDA · Joypad staccato: 11 aprile 2001, il 31-0 al contrario. Gli avversari stanno fermi, tranne quando il joypad si riattacca =================
var ZJP=null;
const ZJK={s:{name:'SMA',shirt:'#1f3f8f',shorts:'#f2f2f2',socks:'#c8202f',pill:'#1f3f8f',txt:'#ffffff'},a:{name:'AUS',shirt:'#f2c12e',shorts:'#1f7a4a',socks:'#f2c12e',pill:'#e0b01f',txt:'#123a24'},p:{name:'',shirt:'#7a7f88',shorts:'#1b1b1b',socks:'#7a7f88'}},ZJG=31,ZJE=9,ZJN=ZJG+ZJE;
function zJpVia(sub){ZPV=1;if(CAR)CAR.cur=null;CATEGORIA='Serie C';REGION='sud';URBAN=true;STADIUM='piccolo';WEATHER='sereno';HOME=ZJK.a;AWAY=ZJK.s;STRDIFF=0;PLAYER=ZPROT.sma2001[1];zLandFree();
  const vai=()=>{STAT.potenza=62;STAT.tecnica=78;STAT.velocita=60;STAT.visione=60;STAT.punizioni=70;hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}COMM_TOP=null;try{buildStrikeBG();}catch(e){}
    HOME=ZJK.s;AWAY=ZJK.a;TEST_AWAY=true;M=null;newMatch();MATCH.away=false;MATCH.started=true;MATCH.lines=[];MATCH.plan=[];MATCH.energy=1;KARMA=0;score={h:0,a:0};
    // il joypad si riattacca tre volte, per due o tre azioni
    const V=new Set();for(const a of [8,18,28]){const i=a+((Math.random()*4)|0),n=Math.random()<.5?2:3;for(let k=0;k<n;k++)V.add(i+k);}ZJP={n:0,er:0,on:V,sv:0,u:''};zJpTab();zJpAzione();zIris();};
  if(sub)vai();else zCurtain(HOME,AWAY,'<span>11 aprile 2001</span>',vai);}
const zJpMin=()=>Math.min(90,1+Math.round(ZJP.n*89/(ZJN-1))),zJpFermi=()=>!!ZJP&&!ZJP.on.has(ZJP.n);
function zJpTab(){const o=document.createElement('div');o.id='zRg';o.className='jp';if(UI.style.zoom)o.style.zoom=UI.style.zoom;const r=(k,h)=>'<div class="r"><b style="background:'+k.pill+';color:'+k.txt+'">'+k.name+'</b>'+h+'</div>';
  o.innerHTML='<div class="to"><button class="bk" aria-label="Bacheca">'+ZI.back+'</button><div class="sc">'+r(ZJK.s,'<strong class="g_">0</strong><em class="mi"></em>')+r(ZJK.a,'<strong>0</strong><span></span>')+'</div></div>';
  for(const e of o.querySelectorAll('button'))for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])e.addEventListener(t,x=>x.stopPropagation());
  stage.appendChild(o);o.querySelector('.bk').onclick=()=>{SND.tasto(0);zJpBac();};zJpSegna();za(o.querySelector('.to'),[{opacity:0,transform:'translateY(-40px)'},{opacity:1,transform:'none'}],{duration:420,easing:EO});}
function zJpSegna(gol){const o=document.getElementById('zRg');if(!o||!ZJP)return;const g=o.querySelector('.g_');g.textContent=score.h;o.querySelector('.mi').textContent=zJpMin()+"'";o.querySelector('.r span').innerHTML=Array.from({length:ZJE},(_,i)=>'<i class="'+(i<ZJP.er?'x':'')+'"></i>').join('');
  if(gol===1)za(g,[{transform:'scale(1)'},{transform:'scale(1.7)',offset:.35},{transform:'none'}],{duration:340,easing:ESP});else if(gol===0){const e=o.querySelectorAll('.r span i')[ZJP.er-1];if(e)za(e,[{transform:'scale(0)'},{transform:'scale(1.9)',offset:.5},{transform:'none'}],{duration:360,easing:ESP});}}
// un'azione attacca l'altra: tiro, volo, testa, da lontano, ogni tanto un rigore o una punizione
function zJpAzione(){let t;do t=pick(['A','A','A','A','G','E','C','A','G','E','D','P']);while((t==='P'||t==='D'||t==='E')&&t===ZJP.u);ZJP.u=t;res=null;aim=null;strike=null;if(ZOOM!==1)setZoom(1);MATCH.min=zJpMin();MATCH.pending=null;MATCH.fkPos=null;newMoment(t);M.keeper.kit=Object.assign({},M.keeper.kit,ZJK.p);M.poles=null;M.gate=null;M.cmd=null;if(wind){wind.val=0;wind.x=wind.y=0;}
  if(zJpFermi()){M.presser=null;for(const d of M.defs){d.face=Math.PI;d.moving=false;d.vx=d.vy=0;}}else{const b=M.ball;for(const d of M.defs)zGira(d,b.x,b.y,1);}
  st='aim';zJpSegna();}
// fermi com'erano: si rimettono al loro posto a ogni passo
function zJpBlocca(){return [...M.defs,M.keeper].map(p=>[p,p.x,p.y,p.phase,p.face]);}
function zJpTieni(L){for(const [p,x,y,f,a] of L){p.x=x;p.y=y;p.phase=f;p.face=a;p.vx=p.vy=0;p.moving=false;p.tackleS=null;p.lungeT=0;p.fallS=null;}const k=M.keeper;k.dive=0;k.diveT=0;k.lift=0;k.down=0;}
function zJpDopo(r){if(!ZJP||ZJP.fine)return;const ok=score.h>ZJP.sv;ZJP.sv=score.h;if(!ok)ZJP.er++;ZJP.n++;
  if(score.h>=ZJG||ZJP.er>ZJE){ZJP.fine=1;zJpSegna(ok?1:0);zJpFine(score.h>=ZJG);return;}zJpAzione();if(!ok)zJpSegna(0);}
const zJpT=g=>g?Math.max(.55,1.15-.025*score.h):.75;
// il risultato, enorme
function zJpGrande(){const u=Math.min(1,res.t/.2),e=1+1.1*Math.pow(1-u,3),f=Math.round(Math.min(W*.42,H*.26));ctx.save();ctx.translate(W/2,H*.47);ctx.scale(e,e);ctx.globalAlpha=Math.min(1,u*1.6);ctx.font='400 '+f+'px '+AFONT;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';ctx.lineWidth=f*.09;ctx.strokeStyle='#0c2442';ctx.strokeText(score.h,0,0);ctx.fillStyle='#fff';ctx.fillText(score.h,0,0);ctx.restore();}
function zJpBac(){zZaPulisci();st='hub';ZSFQ=1;ZSFP=2;showModePicker();setTimeout(zSfApri,90);}
function zJpFine(ok){if(document.getElementById('zZa'))return;if(ok){const F=zSfFatte();F.sma2001=1;try{localStorage.setItem('sz_sfide',JSON.stringify(F));}catch(e){}}
  st='scena';M.ms=1;M.zz={t:0,f:9};const o=document.createElement('div');o.id='zZa';o.className='rg';o.setAttribute('role','dialog');if(UI.style.zoom)o.style.zoom=UI.style.zoom;for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])o.addEventListener(t,e=>e.stopPropagation());
  o.innerHTML='<b class="ta">'+score.h+' - 0</b>'+(ok?'<img src="'+ZIC.premio+'" alt="">':'')+'<h2>'+(ok?'Sfida completata':'Sfida fallita')+'</h2><button class="zi-b" id="zzR"><span>Riprova</span></button><button class="zi-b" id="zzB">'+ZI.back+'<span>Bacheca</span></button>';
  stage.appendChild(o);za(o,[{opacity:0},{opacity:1}],{duration:220});[...o.children].forEach((e,i)=>za(e,[{opacity:0,transform:'translateY(34px) scale(.95)'},{opacity:1,transform:'none'}],{delay:120+i*80,duration:380,easing:EO}));if(ok&&!ZCALM){[0,4,7,12,16].forEach((n,i)=>zTock(n,.26,.45+i*.09));zVib([20,40,20,40,60]);}
  o.querySelector('#zzR').onclick=()=>{SND.tasto(0);o.remove();zZaPulisci();zJpVia(1);};o.querySelector('#zzB').onclick=()=>{SND.tasto(0);o.remove();zJpBac();};}
