// ---------- dentro la categoria: le strisce diventano i gironi, poi le squadre con lo stemma a fianco
// dati di prova: le stesse sei squadre per ogni regione
const SQ=['Borgo Vecchio','Atletico Bar Sport','Virtus Campanile','Real Canonica','Dinamo Piazzetta','Sporting Sagra'],
 GIR={3:2,5:2,6:4,7:8,8:6};
let liv='cat',nuovo='',ape=0,tl=0,us=0,gir=-1,squ=-1,attesaAp=0,squT=0;
const nG=()=>GIR[sel]||0,fas=i=>{const[a,b]=TA[i];if(sel<0||ape<=0)return[a,b];return[mx(a,i<=sel?Y0:HH,ape),mx(b,i<sel?Y0:HH,ape)];},molla=u=>u<=0?0:u>=1?1:1-Math.exp(-6*u)*Math.cos(u*10);
const TITOLI={cat:'Scegli la categoria',gir:'Scegli il girone',squ:'Scegli la squadra'};
function livello(n){nuovo=n;us=.16;bott();}
function livelli(dt){ora_l=ora;if(attesaAp>0){attesaAp-=dt;if(attesaAp<=0){liv='';livello(nG()?'gir':'squ');}}
 const m=(nuovo||liv)==='cat'||(nuovo||liv)===''?0:1;if(m!==apV){apV=m;ap0=ape;apt=0;}if(apt<.42){apt+=dt;const u=cl(apt/.42,0,1);ape=mx(ap0,m,m?1-Math.pow(1-u,3.200):ss(0,1,u));if(u>=1)ape=m;}
 if(nuovo){us-=dt;if(us<=0){liv=nuovo;nuovo='';tl=0;titolo(TITOLI[liv]);if(liv==='cat'){sel=-1;ape=0;apV=0;gir=-1;}if(liv!=='squ')squ=-1;if(liv==='cat'||liv==='gir'&&gir>=0)gir=-1;bott();}}else tl+=dt;}
let ora_l=0,apV=0,ap0=0,apt=9;
// dove sta ogni cosa: vale per il disegno e per il tocco
const griglia=n=>{const c=n>10?2:1,r=Math.ceil(n/c),y0=Y0+57,h=(HH-y0)/r;return Array.from({length:n},(_,i)=>({x:c>1?(i%c)*195:0,y:y0+Math.floor(i/c)*h,w:390/c,h,g:Math.floor(i/c)}));},postiG=()=>griglia(nG()),postiS=()=>griglia(SQ.length);
// stemma generico: la forma e la decorazione escono dal nome, i colori sono uguali per tutti perche' quelli veri non li sappiamo
const FO=['M-15-17Q0-12 15-17V2C15 11 7 17 0 20-7 17-15 11-15 2z','M0-19A19 19 0 1 1-.01-19z','M-15-14Q-7-15 0-20 7-15 15-14C17-2 14 12 0 20-14 12-17-2-15-14z','M-16-17H16V4L0 20-16 4z'],vale=t=>[...t].reduce((a,c)=>(a*31+c.charCodeAt(0))%99991,7);
function stemma(t,x,y,k){const v=vale(t),F=P2(FO[v%4]),d=(v>>3)%4,in_=t.split(' ').filter(q=>q.length>1).map(q=>q[0]).slice(0,2).join('').toUpperCase();X.save();X.translate(x,y);X.scale(k,k);X.lineJoin='round';X.save();X.translate(1,2.500);X.fillStyle='rgba(16,42,22,.35)';X.fill(F);X.restore();X.fillStyle='#12304f';X.fill(F);X.save();X.clip(F);X.fillStyle='#24507a';if(d===0)X.fillRect(0,-25,30,50);else if(d===1)X.fillRect(-6,-25,12,50);else if(d===2){X.beginPath();X.moveTo(-25,-14);X.lineTo(-14,-25);X.lineTo(25,14);X.lineTo(14,25);X.fill();}else X.fillRect(-25,-25,50,17);X.restore();X.strokeStyle=GS;X.lineWidth=2.600;X.stroke(F);X.fillStyle=GS;X.font='15px Anton,Impact,sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillText(in_,0,.8);X.restore();}
function strisceD(P_,nome,on,al,ste){const c=P_.length>10,f0=Math.min(c?17:ste?25:34,P_[0].h*.44);X.font=f0+'px Anton,Impact,sans-serif';const ks=Math.min(1.150,P_[0].h/50),mw=Math.max(...P_.map((_,i)=>X.measureText(nome(i)).width)),st=ste?46*ks:0,f=Math.min(1,(P_[0].w-24-st)/mw)*f0,x0=c?12:195-(Math.min(mw,P_[0].w-24-st)+st)/2;
 P_.forEach((p,i)=>{const u=(tl-p.g*.045)/.24;if(u<=0)return;const e=eo(u),s=(p.g+i%(c?2:1))%2,q=i===on,b=p.y+p.h;X.save();X.globalAlpha=al;X.beginPath();if(p.g%2)X.rect(p.x+p.w*(1-e)-(p.x?0:70),p.y,p.w*e+140,p.h+1);else X.rect(p.x-(p.x?0:70),p.y,p.w*e+(p.x||!c?140:0)*e+(p.x?0:70),p.h+1);X.clip();X.fillStyle=q?TE:s?'#496b45':'#5c8054';X.fillRect(p.x-(p.x?0:70),p.y,p.w+140,p.h+1);if(q){X.fillStyle='#97442a';X.fillRect(p.x-(p.x?0:70),b-5,p.w+140,6);}
  const y=p.y+p.h/2-(q?2:0),sa=q?Math.min(0,-9*Math.sin(PI*cl((ora-squT)/240,0,1))):0;if(ste)stemma(nome(i,1),p.x+x0+19*ks,y+sa,ks*Math.min(1,e*1.100));X.font=f.toFixed(1)+'px Anton,Impact,sans-serif';X.fillStyle='#fffaf0';X.textBaseline='middle';if(ste){X.textAlign='left';X.fillText(nome(i),p.x+x0+st,y+1);}else{X.textAlign='center';X.fillText(nome(i),p.x+p.w/2,y+1);}X.restore();});}
function dentro(){if(ape<.02)return;const al=nuovo?cl(us/.16,0,1):1;if(liv==='gir')strisceD(postiG(),i=>'GIRONE '+'ABCDEFGHI'[i],gir,al,0);else if(liv==='squ')strisceD(postiS(),(i,k)=>k?SQ[i]:SQ[i].toUpperCase(),squ,al,1);X.save();X.globalAlpha=ape;X.fillStyle='#fdf6e3';X.fillRect(-70,Y0+54,530,3);X.restore();}
