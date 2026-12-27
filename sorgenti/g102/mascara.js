// ================= SFIDA · Da centrocampo: 1 marzo 2009, 44' del primo tempo, sullo 0-2. Un tiro solo =================
var ZDC=null;
const ZMK={c:{name:'CTN',shirt:'#c8322b',shorts:'#6fb2df',socks:'#c8322b',pill:'#c8322b',txt:'#ffffff'},p:{name:'PLR',shirt:'#f0a3bd',shorts:'#1b1b1b',socks:'#1b1b1b',pill:'#e58aa8',txt:'#2b0f1a'},k:{name:'',shirt:'#d9ea3a',shorts:'#d9ea3a',socks:'#d9ea3a'}};
function zMsVia(sub){ZPV=1;if(CAR)CAR.cur=null;CATEGORIA='Serie A';REGION='sud';URBAN=true;STADIUM='grande';WEATHER='sereno';HOME=ZMK.p;AWAY=ZMK.c;STRDIFF=0;PLAYER=ZPROT.ctn2009[1];zLandFree();
  const vai=()=>{STAT.potenza=62;STAT.tecnica=80;STAT.velocita=60;STAT.visione=60;STAT.punizioni=60;hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}COMM_TOP=null;try{buildStrikeBG();}catch(e){}
    HOME=ZMK.c;AWAY=ZMK.p;TEST_AWAY=true;M=null;newMatch();MATCH.away=false;MATCH.started=true;MATCH.lines=[];MATCH.plan=[];MATCH.min=44;MATCH.energy=1;KARMA=0;score={h:2,a:0};ZDC={};zMsScena();zIris();};
  if(sub)vai();else zCurtain(HOME,AWAY,'<span>1 marzo 2009</span>',vai);}
// il pallone e' gia' li' sopra di te: si prende la mira, poi scende dall'alto e va colpito prima che tocchi terra
function zMsScena(){res=null;aim=null;strike=null;if(ZOOM!==1)setZoom(1);newMoment('G');const P=(x,y,k,f)=>{const p=mk(GX+x,y,k);p.face=f;return p;},b=M.ball,X=9+rand(-.4,.4),Y=47.2;   // posizioni prese dal video di quel gol (ripresa dall'alto, dietro la porta)
  const cv=P(.4,41.8,HOME,Math.PI*.9);
  M.mates=[cv,P(-13,42.5,HOME,.2),P(6.2,52.6,HOME,.2),P(5,59,HOME,0)];
  M.defs=[P(8.6,37.6,AWAY,Math.PI),P(1.4,40.4,AWAY,Math.PI),P(-6.2,40,AWAY,Math.PI),P(-1.8,49.4,AWAY,Math.PI),P(4.2,49.6,AWAY,1.6),P(11.4,53.4,AWAY,0)];
  Object.assign(M,{ms:1,half:'opp',gv:'mid',auto:false,cross:null,pressing:false,presser:null,poles:null,gate:null,cmd:null,kicker:null,ribPos:'bottom'});if(wind){wind.val=0;wind.x=wind.y=0;}
  Object.assign(M.keeper,{x:GX+.6,y:9,kit:ZMK.k,dive:0,diveT:0,lift:0,down:0,hold:false,slow:M.keeper.slow||.3});
  M.ball.x=GX+X;b.y=Y;b.z=.45;b.vx=b.vy=b.vz=0;M.trail=[];camRot=0;camTarget=GX;setCam();camX=GX;zMsCam();for(const q of [...M.defs,...M.mates])zGira(q,b.x,b.y,1);st='aim';}
function zMsCam(){const vh=H/S;camTop=Math.max(-14,Math.min(-4.5,54.5-vh));}
// il pallone scende dall'alto, quasi dritto, ogni volta un po' diverso
function zMsCade(s){const T=rand(.78,1),gy=H*.84,vy=rand(.02,.16)*H;s.x=W*rand(.3,.7);s.y=-s.r;s.vx=(Math.random()<.5?-1:1)*W*rand(.03,.16);s.vy=vy;s.ay=2*(gy+s.r-vy*T)/(T*T);s.bnc=0;}
// da lontanissimo: la forza la da' la freccia, l'altezza il punto in cui colpisci
function zMsCalcio(u,v,p){const T=[[-1,0],[-.35,1],[0,7.4],[.25,11.2],[.5,13.2],[.75,14.6],[1,15.8]],x=clamp(v,-1,1);let vz=T[6][1];for(let i=1;i<7;i++)if(x<=T[i][0]){const a=T[i-1],c=T[i];vz=a[1]+(c[1]-a[1])*(x-a[0])/(c[0]-a[0]);break;}
  return [(11.2+11.4*p)*(1-.08*Math.min(1,Math.abs(u)))*(x<0?1.12:1),vz*(.55+.45*Math.min(1,p/.8))];}
// il portiere corre all'indietro verso la porta, poi si tuffa come sempre
function zMsPort(dt){const k=M.keeper,b=M.ball;if(!M.kicked||k.dive||k.down>0||k.hold||st!=='fly')return false;if(M.t<.5){k.moving=false;return true;}
  const t=b.vy<-.5&&b.y>k.y?(b.y-k.y)/-b.vy:9,px=b.x+b.vx*Math.min(t,3);if(t<.45)return false;
  const dy=k.y-1,dx=clamp(px,GX-POST+.4,GX+POST-.4)-k.x;if(dy>0)k.y-=Math.min(dy,2*dt);k.x+=Math.sign(dx)*Math.min(Math.abs(dx),2.1*dt);k.moving=dy>.05||Math.abs(dx)>.05;k.phase+=dt*16;return true;}
function zMsDopo(r){if(document.getElementById('zZa'))return;const ok=!!(r&&r.kind==='goal'&&r.sub!=='Sulla respinta!');if(ok){const F=zSfFatte();F.ctn2009=1;try{localStorage.setItem('sz_sfide',JSON.stringify(F));}catch(e){}}
  st='scena';M.zz={t:0,f:9};ZDC.fine=1;
  const o=document.createElement('div');o.id='zZa';o.setAttribute('role','dialog');if(UI.style.zoom)o.style.zoom=UI.style.zoom;for(const t of ['pointerdown','mousedown','touchstart','pointerup','touchend'])o.addEventListener(t,e=>e.stopPropagation());
  o.innerHTML=(ok?'<b class="ta">0 - 3</b><img src="'+ZIC.premio+'" alt="">':'')+'<h2>'+(ok?'Sfida completata':'Sfida fallita')+'</h2><button class="zi-b" id="zzR"><span>Riprova</span></button><button class="zi-b" id="zzB">'+ZI.back+'<span>Bacheca</span></button>';
  stage.appendChild(o);za(o,[{opacity:0},{opacity:1}],{duration:220});[...o.children].forEach((e,i)=>za(e,[{opacity:0,transform:'translateY(34px) scale(.95)'},{opacity:1,transform:'none'}],{delay:80+i*60,duration:340,easing:EO}));if(ok&&!ZCALM){[0,4,7,12,16].forEach((n,i)=>zTock(n,.26,.45+i*.09));zVib([20,40,20,40,60]);}
  o.querySelector('#zzR').onclick=()=>{SND.tasto(0);o.remove();zZaPulisci();zMsVia(1);};o.querySelector('#zzB').onclick=()=>{SND.tasto(0);o.remove();zZaBacheca();};}
