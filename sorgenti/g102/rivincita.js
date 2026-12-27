// ================= SFIDA · Dolce rivincita: 31 maggio 2025, la finale persa 5-0. Va vinta con almeno cinque gol di scarto =================
var ZDR=null;
// la stessa partita secca serve a due finali da riscrivere: da: minuto e risultato di partenza, m: scarto che serve
const ZDK={int2025:{i:{name:'INT',shirt:'#f4c52e',shorts:'#1c1c22',socks:'#f4c52e',pill:'#e3b41f',txt:'#1c1c22'},p:{name:'PRG',shirt:'#18285c',shorts:'#18285c',socks:'#c8202f',pill:'#18285c',txt:'#ffffff'},g:'31 maggio 2025',lb:['31 maggio','2025'],m:5,sd:-.2,cp:'coppa3',reg:'nord',sk:[66,72,66,70,62]},
int2002:{i:{name:'INT',shirt:'#1d4fa3',shorts:'#1c1c22',socks:'#1c1c22',pill:'#1d4fa3',txt:'#ffffff'},p:{name:'LAZ',shirt:'#8cc6e8',shorts:'#f7f3e3',socks:'#f7f3e3',pill:'#8cc6e8',txt:'#0c2442'},g:'5 maggio 2002',lb:['5 maggio','2002'],m:1,sd:0,cp:'coppa',reg:'centro',sk:[66,72,74,72,58],da:[73,2,4]}};
function zDrVia(sub,id){id=id||'int2025';const Y=ZDK[id];ZPV=1;if(CAR)CAR.cur=null;CATEGORIA='Serie A';REGION=Y.reg;URBAN=true;STADIUM='grande';WEATHER='sereno';HOME=Y.p;AWAY=Y.i;PLAYER=ZPROT[id][1];zLandFree();
  const vai=()=>{[STAT.potenza,STAT.tecnica,STAT.velocita,STAT.visione,STAT.punizioni]=Y.sk;HOME=Y.i;AWAY=Y.p;STRDIFF=Y.sd+(ZIMP.dif===0?.07:ZIMP.dif===2?-.07:0);hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}try{buildStrikeBG();}catch(e){}COMM_TOP=null;
    M=null;if(ZOOM!==1)setZoom(1);TEST_AWAY=true;ZDR={id,Y};newMatch();MATCH.away=false;MATCH.started=true;MATCH.lines=[];MATCH.energy=1;MATCH.wr=2;KARMA=0;score={h:0,a:0};
    if(Y.da){const [m,h,a]=Y.da;score={h,a};MATCH.min=m;MATCH.energy=.62;MATCH.plan=zDrRimonta();addLine(Y.i.name+' '+h+' - '+a+' '+Y.p.name,'n',m);commSim();ZCS.min=m;ZCS.last=MATCH.lines[0];ZCS.ev=[{m:12,k:HOME},{m:20,k:AWAY},{m:24,k:HOME},{m:45,k:AWAY},{m:56,k:AWAY},{m:73,k:AWAY}];MATCH.hold=1.2;}
    else{MATCH.plan=zDrPiano();addLine("Calcio d'inizio",'n',0);}};
  if(sub){vai();zIris();}else zCurtain(HOME,AWAY,'<span>'+Y.g+'</span>',vai);}
// quattro palloni in un quarto d'ora
function zDrRimonta(){const P=[];for(let i=0;i<4;i++)P.push(75+i*4+((Math.random()*3)|0));return P;}
// sette o otto palloni a partita, a volte sei, a volte nove
function zDrPiano(){const r=Math.random(),n=r<.12?6:r<.48?7:r<.86?8:9,P=[];for(let i=0;i<n;i++)P.push(Math.round(4+(i+rand(.12,.88))*82/n));return P.sort((a,b)=>a-b);}
function zDrFine(ok){const Y=ZDR.Y,id=ZDR.id;if(document.getElementById('zZa'))return;if(ok){const F=zSfFatte();F[id]=1;try{localStorage.setItem('sz_sfide',JSON.stringify(F));}catch(e){}}
  const o=document.createElement('div');o.id='zZa';o.setAttribute('role','dialog');if(UI.style.zoom)o.style.zoom=UI.style.zoom;for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])o.addEventListener(t,e=>e.stopPropagation());
  o.innerHTML='<b class="ta">'+score.h+' - '+score.a+'</b>'+(ok?'<img src="'+ZIC[Y.cp]+'" alt="">':'')+'<h2>'+(ok?'Sfida completata':'Sfida fallita')+'</h2><button class="zi-b" id="zzR"><span>Riprova</span></button><button class="zi-b" id="zzB">'+ZI.back+'<span>Bacheca</span></button>';
  stage.appendChild(o);za(o,[{opacity:0},{opacity:1}],{duration:220});[...o.children].forEach((e,i)=>za(e,[{opacity:0,transform:'translateY(34px) scale(.95)'},{opacity:1,transform:'none'}],{delay:120+i*80,duration:380,easing:EO}));if(ok&&!ZCALM){[0,4,7,12,16].forEach((n,i)=>zTock(n,.26,.45+i*.09));zVib([20,40,20,40,60]);}
  o.querySelector('#zzR').onclick=()=>{SND.tasto(0);o.remove();zZaPulisci();zDrVia(1,id);};o.querySelector('#zzB').onclick=()=>{SND.tasto(0);o.remove();zZaPulisci();st='hub';ZSFQ=1;ZSFP=2;showModePicker();setTimeout(zSfApri,90);};}
