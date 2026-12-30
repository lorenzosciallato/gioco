// ---------- le coppie: scoperte, coperte e poi mescolate sotto i tuoi occhi. Ogni carta fa sempre un percorso intero, senza mai sparire ne' ammucchiarsi ----------
function cpMemory(t,rel,fn){st='hub';const F=MEMI[rel]||MEMI.team,sh=a=>{for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]];}return a;},T=sh([...F,...F,...F,...F]),K=sh(T.map((_,i)=>i%4));let tries=2,open=null,on=false,done=false;
  frame(zHead(t,'<span id="mmT">Trova una coppia!</span>',null)+'<div class="zmm">'+T.map((k,i)=>'<button data-mm="'+i+'" aria-label="Carta '+(i+1)+'"><span class="f">'+zIco(k,64)+'</span><span class="b" style="--c:'+MEMC[K[i]]+'"></span></button>').join('')+'</div>');
  const B=[...UI.querySelectorAll('[data-mm]')],msg=x=>{const e=document.getElementById('mmT');if(e)e.textContent=x;},ok=()=>B[0].isConnected,q=ZCALM?.6:1,att=ms=>new Promise(k=>setTimeout(k,ms*q));
  // dove sta ogni carta adesso: colonna e riga, partendo dal suo posto. Le misure sono in parti di carta, quindi va bene su ogni schermo
  const P=B.map((_,i)=>[i%4,i>>2]),tr=(i,x,y,s)=>{const a=x-i%4,b=y-(i>>2);return 'translate(calc('+(a*100).toFixed(2)+'% + '+(a*9).toFixed(2)+'px),calc('+(b*100).toFixed(2)+'% + '+(b*9).toFixed(2)+'px)) scale('+s.toFixed(3)+')';};
  // un viaggio ad arco: parte piano, corre, arriva piano; chi si muove sta sopra ed e' un filo piu' grande
  const va=(i,nx,ny,arco,ms,su)=>{const [x,y]=P[i],dentro=v=>Math.max(-.05,Math.min(3.05,v)),dx=nx-x,dy=ny-y,N=20,R=[];for(let k=0;k<=N;k++){const u=k/N,e=u*u*(3-2*u),h=Math.sin(Math.PI*e);R.push({transform:tr(i,dentro(x+dx*e-dy*arco*h),dentro(y+dy*e+dx*arco*h),1+su*h)});}
    P[i]=[nx,ny];const b=B[i];b.style.zIndex=su>.08?4:3;const a=za(b,R,{duration:ms*q,easing:'linear',fill:'forwards'});b.style.transform=tr(i,nx,ny,1);const fine=()=>{b.style.zIndex='';};if(a&&a.finished)a.finished.then(()=>{a.cancel();fine();},()=>{});else setTimeout(fine,ms*q);};
  const chi=(x,y)=>P.findIndex(p=>p[0]===x&&p[1]===y);
  // scambi fra carte vicine: una coppia o due alla volta, in zone diverse, cosi' le strade non si incrociano mai
  const scambi=(n,ms)=>{const via=[];for(let g=0;via.length<n&&g<200;g++){const a=Math.random()*16|0,b=Math.random()*16|0,A=P[a],Z=P[b],d=Math.abs(A[0]-Z[0])+Math.abs(A[1]-Z[1]);if(d<1||d>2)continue;
    const R=[Math.min(A[0],Z[0]),Math.max(A[0],Z[0]),Math.min(A[1],Z[1]),Math.max(A[1],Z[1])];if(via.some(q=>R[0]<=q[1]&&q[0]<=R[1]&&R[2]<=q[3]&&q[2]<=R[3]))continue;via.push(R);va(a,Z[0],Z[1],.55,ms,.12);va(b,A[0],A[1],.55,ms,-.08);}};
  // due angoli opposti girano di un posto, come una giostra
  const giostra=ms=>{const M=[],v=Math.random()<.5;const o=Math.random()<.5?0:2;for(const [x,y] of [[0,o],[2,2-o]]){const L=[[x,y],[x+1,y],[x+1,y+1],[x,y+1]];if(v)L.reverse();L.forEach((p,k)=>M.push([chi(p[0],p[1]),L[(k+1)%4]]));}for(const [i,p] of M)va(i,p[0],p[1],0,ms,-.24);};
  (async()=>{await att(2300);if(!ok())return;for(let r=0;r<4;r++){for(let c=0;c<4;c++)B[r*4+c].classList.add('dn');zTock(r*2,.12);await att(70);if(!ok())return;}await att(650);
    for(const [f,n,ms] of [[scambi,1,820],[scambi,1,760],[scambi,2,760],[giostra,0,1000],[scambi,2,700],[scambi,2,680]]){if(!ok())return;f===giostra?f(ms):f(n,ms);zTonf(.07);zTock(6,.1);await att(ms+130);}
    if(!ok())return;msg('Scegli due carte');on=true;})();
  const end=x=>{done=true;setTimeout(()=>{if(ok())fn(x);},950);};
  B.forEach((b,i)=>b.onclick=()=>{if(!on||done||!b.classList.contains('dn'))return;b.classList.remove('dn');zTock(8,.16);if(open==null){open=i;return;}const a=open;open=null;
    if(T[a]===T[i]){B[a].classList.add('ok');b.classList.add('ok');zTin(4,.03);zTin(9,.12);msg('Coppia trovata!');end(tries===2?8:5);return;}
    tries--;on=false;if(!tries){msg('Niente da fare');setTimeout(()=>B.forEach(x=>x.classList.remove('dn')),350);end(0);return;}msg('Ancora un tentativo');setTimeout(()=>{B[a].classList.add('dn');b.classList.add('dn');on=true;},800);});}
