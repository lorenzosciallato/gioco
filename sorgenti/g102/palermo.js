// ================= SFIDA · l'incubo di Martin: Argentina-Colombia, 4 luglio 1999. Si para soltanto, il resto lo racconta la telecronaca =================
const ZPK={c:{name:'COLOMBIA',shirt:'#f4cf2b',shorts:'#1f3f8f',socks:'#c8322b',pill:'#e3b91a',txt:'#2b2100'},a:{name:'ARGENTINA',shirt:'#8ec7ea',shorts:'#1b1b1b',socks:'#f2f2f2',pill:'#5fa8d8',txt:'#0c2442'},p:{name:'',shirt:'#3f9b5b',shorts:'#1b1b1b',socks:'#3f9b5b'}},ZPT='Palomo';
// i fatti veri, minuto per minuto: r = rigore da parare, g = gol nostro
const ZPF={5:{r:1},10:{t:'Rigore per la Colombia',s:'h'},11:{g:1},47:{t:'Rigore per la Colombia',s:'h'},48:{t:'Il portiere dell\'Argentina lo para',s:'a'},70:{t:'Espulso un difensore dell\'Argentina',s:'a'},75:{r:1},77:{t:'Cacciato in tribuna l\'allenatore dell\'Argentina',s:'a'},80:{g:1},87:{g:1},90:{r:1}};
function zPmVia(){ZPV=1;if(CAR)CAR.cur=null;CATEGORIA='Serie A';REGION='centro';URBAN=false;STADIUM='grande';WEATHER='sereno';HOME=ZPK.c;AWAY=ZPK.a;STRDIFF=0;PLAYER='Galero';zLandFree();
  zCurtain(HOME,AWAY,'<span>4 luglio 1999</span>',()=>{hideUI();buildTexts();buildGrass();try{buildWeatherMap();}catch(e){}try{buildPitchTex();buildPitchCache();}catch(e){}COMM_TOP=null;ZRG={solo:1,a:[],b:[],sv:0,kt:ZPK.a,kp:ZPK.p,dopo:zPmDopo};
    M=null;if(ZOOM!==1)setZoom(1);TEST_AWAY=true;newMatch();MATCH.away=false;MATCH.started=true;MATCH.lines=[];MATCH.plan=[];MATCH.energy=1;KARMA=0;score={h:0,a:0};zRgTab();addLine("Calcio d'inizio",'n',0);});}
function zPmMin(){const m=++MATCH.min,f=ZPF[m];for(const q of MATCH.queued)addLine(q.text,q.team);MATCH.queued=[];
  if(m===45){addLine('Fine primo tempo  '+score.h+' - '+score.a,'n',45);MATCH.halftime=true;sfx('fischio');return;}
  if(f){if(f.r){addLine('Rigore per l\'Argentina','a',m);addLine('Sul dischetto va '+ZPT,'a');MATCH.pending={type:'V'};MATCH.pendingT=1.7;}else if(f.g){score.h++;addLine('GOL!','h',m,true);MATCH.hold=GOAL_PAUSE;}else{addLine(f.t,f.s,m);MATCH.hold=Math.max(MATCH.hold,.9);}return;}
  if([1,2,3].some(k=>ZPF[m+k])||m>88)return;   // vicino ai fatti veri non succede altro
  if(Math.random()<.1){const t=Math.random()<.45?'h':'a';addLine(pick(SIMIN)(t==='h'?HOME.name:AWAY.name),t,m);sfx('attacco',t);MATCH.queued.push({text:pick(SIMOUT),team:t});}}
function zPmDopo(Z){if(!ZRG)return;if(!Z.ok){score.a++;zRgFine(0);return;}
  if(ZRG.sv>=3){zRgFine(1);return;}
  M=null;st='comm';MATCH.tick=0;addLine('Il portiere para il rigore','h',MATCH.min);MATCH.hold=1.6;zIris();}
