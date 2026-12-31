// ================= LE SQUADRE MESSICANE: stemmi, maglie, stoffa dei giocatori =================
// nome: [disegno, colore del numero, c1, c2, c3, trama della stoffa in campo]
const ZMXK={'DEPORTIVO NOPALES':[1,'#f2f2f2','#2f8f4e','#bfe3c4','#d9447b','punti'],'REAL TLACUACHE':[2,'#f7f3e3','#6b4a8c','#f2c230','#d9447b','collana'],'UNION COLIBRI':[3,'#f7f3e3','#14a098','#c81e5a','#f0b12f','spalle'],'ATLETICO MEZQUITE':[4,'#f4efe2','#8c4a22','#f4efe2','#f0b12f','rami'],'HALCONES DEL CERRO':[5,'#f7f3e3','#1d3f8f','#f5c518','#f5c518','zig'],'CLUB BARRANCA':[6,'#f7f3e3','#c8102e','#1b1b1b','#c8102e','palo'],'CARPINTEROS DEL RIO':[7,'#f7f3e3','#e67e22','#1d3f8f','#c8102e','onde'],'PANADEROS UNIDOS':[8,'#8c2f1c','#f2e3c0','#d9447b','#8c4a22','bolli'],'ESTRELLA DE BARRO':[9,'#f7f3e3','#a8452a','#f7f3e3','#1f9e97','righe'],'DEPORTIVO JACARANDA':[10,'#f6f2ea','#8e5bb5','#f6f2ea','#c9a6e6','bolli'],'LA LOMA':[11,'#16345a','#3aa0d8','#f0b12f','#2f8f4e','sole'],'ARROYO SECO':[12,'#1d1b22','#d9b26a','#1d1b22','#1f9e97','righe'],'OBREROS DEL SUR':[13,'#f7f3e3','#4b5a66','#e67e22','#e67e22','zig'],'GUAJOLOTES':[14,'#f7f3e3','#1b1b1b','#c8102e','#f7f3e3','collana'],'SAN JACINTO':[15,'#2f8f4e','#f2f2f2','#2f8f4e','#2f8f4e','spalle'],'FERROCARRIL VIEJO':[16,'#f5c518','#1b1b1b','#f5c518','#b98a55','righe']};
const ZMXG={};
function zMxImg(n,k){const q=n+k;let m=ZMXG[q];if(!m){m=ZMXG[q]=new Image();m.decoding='async';m.src='mx_'+k+('0'+ZMXK[n][0]).slice(-2)+'.webp';}return m;}
// disegna adesso, o appena arriva: chi chiama non se ne accorge
function zMxPosa(g,m,x,y,w,h){if(m.complete){if(m.naturalWidth)g.drawImage(m,x,y,w,h);return;}const T=g.getTransform(),c=g.canvas,a=c.width;m.addEventListener('load',()=>{if(c.width!==a)return;g.save();g.setTransform(T);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.drawImage(m,x,y,w,h);g.restore();},{once:true});}
const zMxCasa=K=>K&&K.name&&ZMXK[K.name]&&K.shirt===XT[K.name].shirt?ZMXK[K.name]:null;
// il numero non resta coperto dalla maglia che arriva dopo
function zMxPronte(L){return Promise.race([Promise.all(L.flatMap(n=>['l','m'].map(k=>zMxImg(n,k).decode().catch(()=>0)))),new Promise(r=>setTimeout(r,2500))]);}
// la stoffa in campo: il giocatore è alto un dito, quindi poche righe grosse
const ZMXS=new Map();
function zMxStoffa(K,w,h){const q=zMxCasa(K);if(!q)return null;const k=K.name+w;let c=ZMXS.get(k);if(c)return c;c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),[,,a,b,d,t]=q,R=(col,y,z)=>{g.fillStyle=col;g.fillRect(0,y,w,z);},Z=(col,y,z,am,p)=>{g.strokeStyle=col;g.lineWidth=z;g.lineJoin='miter';g.beginPath();for(let x=-p,i=0;x<=w+p;x+=p/2,i++)g.lineTo(x,y+(i%2?am:-am));g.stroke();};
  R(a,0,h);const T=20,B=46; // spalle e orlo, a occhio, in piedi e in corsa
  if(t==='punti')for(let y=0,i=0;y<h;y+=4,i++)for(let x=i%2*2;x<w;x+=4){g.fillStyle=b;g.fillRect(x,y,1.3,1.3);}
  if(t==='bolli')for(let y=1,i=0;y<h;y+=6,i++)for(let x=i%2*3.5;x<w+4;x+=7){g.fillStyle=(i+(x|0))%3?b:d;g.beginPath();g.arc(x,y,1.9,0,7);g.fill();}
  if(t==='collana'){R(b,T,3);R(d,T+4.500,1.800);Z(b,B-5,1.800,1.500,5);}
  if(t==='spalle'){R(b,0,T+7);for(let x=0;x<w+4;x+=5){g.fillStyle=b;g.beginPath();g.arc(x,T+7,2.6,0,7);g.fill();}R(d,B-3,2);}
  if(t==='rami'){for(let y=0;y<h;y+=5)Z(b,y,1,1.400,6);}
  if(t==='zig'){Z(b,T+6,2.600,2.200,8);Z(b,B-6,2.600,2.200,8);}
  if(t==='palo'){for(let x=-4;x<w;x+=11){g.fillStyle=b;g.fillRect(x,0,5,h);}}
  if(t==='onde'){Z(b,B-5,4,1.300,9);Z('#f7f3e3',B-9,1.400,1.300,9);Z(b,T+4,2,1.300,9);}
  if(t==='righe'){for(let y=T-2,i=0;y<B+6;y+=4.500,i++)R(i%2?d:b,y,1.900);}
  if(t==='sole'){R(d,B-6,h);g.fillStyle=b;for(let x=8;x<w;x+=16){g.beginPath();g.arc(x,33,5,0,7);g.fill();}}
  ZMXS.set(k,c);return c;}
