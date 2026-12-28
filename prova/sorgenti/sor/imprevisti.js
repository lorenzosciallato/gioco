// ================= SCENE DEGLI IMPREVISTI: disegni che si muovono davvero, su un foglio solo =================
const ZSCN=(()=>{let S=null;const IM={},IDENT=x=>x,E={io:u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,o:u=>1-Math.pow(1-u,3),i:u=>u*u*u,l:IDENT,b:u=>{const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2);}};
  const carica=n=>IM[n]||(IM[n]=new Promise((ok,ko)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>{delete IM[n];ko(new Error('immagine '+n));};i.src=(n[0]==='#'?n.slice(1):n.startsWith('b_')?'ib_'+n.slice(2):'i_'+n)+'.webp';}));
  // disegnini fatti sul momento: bagliore, tondo, cuore, maglia di catena, popcorn, nuvola
  const FAT={bagliore:g=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.35,'rgba(255,255,255,.45)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128);},
    tondo:g=>{g.beginPath();g.arc(64,64,62,0,7);g.fill();},px:g=>g.fillRect(0,0,128,128),
    cuore:g=>{g.beginPath();g.moveTo(64,116);g.bezierCurveTo(-20,58,14,2,64,36);g.bezierCurveTo(114,2,148,58,64,116);g.fill();},
    maglia:g=>{g.lineWidth=20;g.strokeStyle='#7d858c';g.beginPath();g.ellipse(64,64,50,27,0,0,7);g.stroke();g.lineWidth=8;g.strokeStyle='#c9d0d5';g.beginPath();g.ellipse(64,60,50,26,0,3.3,6.1);g.stroke();},
    taglio:g=>{g.lineWidth=11;g.strokeStyle='#8d959c';g.beginPath();g.moveTo(12,64);g.lineTo(116,64);g.stroke();g.lineWidth=4;g.strokeStyle='#dfe4e7';g.beginPath();g.moveTo(16,60);g.lineTo(112,60);g.stroke();},
    pop:g=>{g.fillStyle='#e9c97c';for(const [x,y,r] of [[44,56,30],[82,48,28],[70,84,31]]){g.beginPath();g.arc(x+3,y+5,r,0,7);g.fill();}g.fillStyle='#fff6dc';for(const [x,y,r] of [[44,54,28],[82,46,26],[68,80,28]]){g.beginPath();g.arc(x,y,r,0,7);g.fill();}},
    stella:g=>{g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,r=i%2?13:62;g.lineTo(64+Math.cos(a)*r,64+Math.sin(a)*r);}g.fill();},
    nube:g=>{g.fillStyle='#f6efdc';g.beginPath();for(const [x,r] of [[22,14],[44,24],[70,30],[96,22],[112,12]]){g.moveTo(x+r,84);g.arc(x,84,r,Math.PI,0);}g.fill();}};
  const fatto=n=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');g.fillStyle='#fff';FAT[n](g);return c;};
  const NX=26,NY=34,VS='attribute vec2 p;attribute vec2 u;varying vec2 v;void main(){v=u;gl_Position=vec4(p,0.,1.);}',FS='precision mediump float;varying vec2 v;uniform sampler2D t;uniform vec4 c;uniform vec4 k;void main(){vec4 q=texture2D(t,v);q.rgb=mix(q.rgb*c.rgb,k.rgb*q.a,k.a);gl_FragColor=q*c.a;}';
  function gl0(cv){const g=cv.getContext('webgl',{alpha:false,antialias:false,premultipliedAlpha:true,powerPreference:'low-power'});if(!g)return null;const m=(t,s)=>{const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);return h;},P=g.createProgram();g.attachShader(P,m(g.VERTEX_SHADER,VS));g.attachShader(P,m(g.FRAGMENT_SHADER,FS));g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))return null;g.useProgram(P);
    const I=[];for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const a=j*(NX+1)+i;I.push(a,a+1,a+NX+1,a+1,a+NX+2,a+NX+1);}const ib=g.createBuffer();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(I.concat([0,1,2,1,3,2])),g.STATIC_DRAW);
    g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());const p=g.getAttribLocation(P,'p'),u=g.getAttribLocation(P,'u');g.enableVertexAttribArray(p);g.enableVertexAttribArray(u);g.vertexAttribPointer(p,2,g.FLOAT,false,16,0);g.vertexAttribPointer(u,2,g.FLOAT,false,16,8);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
    return {g,c:g.getUniformLocation(P,'c'),k:g.getUniformLocation(P,'k'),nI:I.length,T:new Map(),A:new Float32Array((NX+1)*(NY+1)*4),Q:new Float32Array(16)};}
  function tex(G,im){let t=G.T.get(im);if(t)return t;const g=G.g;t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);for(const [a,b] of [[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);G.T.set(im,t);return t;}
  const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
  // dove finisce sullo schermo un punto del mondo (m) o del primo piano (s)
  const mP=(x,y,p)=>{const k=S.W/S.cam.vw;p=p==null?1:p;return [(x-S.cam.x*p-500*(1-p))*k+S.W/2+S.sx,S.base-(S.cam.fy-y)*k+S.sy];},sP=(x,y)=>[x*S.W/1000+S.sx*1.4,S.base+4-y*S.W/1000*S.ks+S.sy*1.4];
  const kS=s=>s.sys==='s'?S.W/1000*S.ks:S.W/S.cam.vw;
  function piega(s,u,v,o){let x=u,y=v;const t=S.t;if(s.vivo){const q=(1-v);y-=Math.sin(t*2.1+s.f)*.0065*s.vivo*q;x+=Math.sin(t*1.25+s.f)*.009*s.vivo*q*q;}
    for(const p of s.pin){const dx=(u-p.u)*s.asp,dy=v-p.v,d=Math.sqrt(dx*dx+dy*dy)/p.r;if(d>=1)continue;const w=(1-d*d)*(1-d*d),a=(p.a||0)*w,pu=p.pu==null?p.u:p.pu,pv=p.pv==null?p.v:p.pv,X=(x-pu)*s.asp,Y=y-pv,c=Math.cos(a),n=Math.sin(a),kx=1+((p.kx||p.k||1)-1)*w,ky=1+((p.ky||p.k||1)-1)*w;x=pu+(X*kx*c-Y*ky*n)/s.asp+(p.dx||0)*w;y=pv+X*kx*n+Y*ky*c+(p.dy||0)*w;}
    o[0]=x;o[1]=y;return o;}
  const lh=[0,0];
  function dim(s){const k=kS(s),h=s.h*k;return [h*s.asp,h];}
  function suSch(s,x,y,o){const [w,h]=dim(s),P=s.sys==='s'?sP(s.x,s.y):mP(s.x,s.y,s.p),X=(x-s.ax)*w*s.kx*s.fx,Y=(y-s.ay)*h*s.ky,c=Math.cos(s.a),n=Math.sin(s.a);o[0]=P[0]+X*c-Y*n;o[1]=P[1]+X*n+Y*c;return o;}
  function pt(s,u,v){const o=piega(s,u,v,[0,0]);return suSch(s,o[0],o[1],[0,0]);}
  function quad(im,P,col,al,add){const G=S.G,g=G.g,Q=G.Q,W=S.W,H=S.H;[[0,0],[1,0],[0,1],[1,1]].forEach(([u,v],i)=>{Q[i*4]=P[i][0]/W*2-1;Q[i*4+1]=1-P[i][1]/H*2;Q[i*4+2]=u;Q[i*4+3]=v;});
    g.bindTexture(g.TEXTURE_2D,tex(G,im));g.blendFunc(g.ONE,add?g.ONE:g.ONE_MINUS_SRC_ALPHA);g.uniform4f(G.c,col[0],col[1],col[2],al);g.uniform4f(G.k,0,0,0,0);g.bufferData(g.ARRAY_BUFFER,Q,g.STREAM_DRAW);g.drawElements(g.TRIANGLES,6,g.UNSIGNED_SHORT,G.nI*2);}
  const ros=(x,y,w,h,a)=>{const c=Math.cos(a||0),n=Math.sin(a||0),f=(X,Y)=>[x+X*c-Y*n,y+X*n+Y*c];return [f(-w/2,-h/2),f(w/2,-h/2),f(-w/2,h/2),f(w/2,h/2)];};
  const segno=(n,x,y,w,h,a,col,al,add)=>quad(S.F[n],ros(x,y,w,h,a),typeof col==='string'?hex(col):col||[1,1,1],al==null?1:al,add);
  function disegna(s){if(s.al<=.003||!s.im)return;const G=S.G,g=G.g,A=G.A,W=S.W,H=S.H;let q=0;const V=[0,0],R=s.uv||[0,0,1,1];
    for(let j=0;j<=NY;j++)for(let i=0;i<=NX;i++){const u=i/NX,v=j/NY;piega(s,u,v,lh);suSch(s,lh[0],lh[1],V);A[q++]=V[0]/W*2-1;A[q++]=1-V[1]/H*2;A[q++]=R[0]+(R[2]-R[0])*u;A[q++]=R[1]+(R[3]-R[1])*v;}
    g.bindTexture(g.TEXTURE_2D,tex(G,s.im));g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);const c=s.col||[1,1,1];g.uniform4f(G.c,c[0],c[1],c[2],s.al);const k=s.tin;g.uniform4f(G.k,k?k[0]:0,k?k[1]:0,k?k[2]:0,k?k[3]:0);g.bufferData(g.ARRAY_BUFFER,A,g.STREAM_DRAW);g.drawElements(g.TRIANGLES,G.nI,g.UNSIGNED_SHORT,0);}
  // un personaggio o un oggetto in scena. sys 'm' sta nel posto, 's' sta davanti a noi, appoggiato al bordo del pannello
  function figura(n,o){const s=Object.assign({n,im:S.I[n]||S.F[n],sys:'m',x:500,y:0,h:300,ax:.5,ay:1,fx:1,kx:1,ky:1,a:0,al:1,z:1,pin:[],vivo:0,f:Math.random()*6},o);s.asp=s.uv?s.im.width*(s.uv[2]-s.uv[0])/(s.im.height*(s.uv[3]-s.uv[1])):s.im.width/s.im.height;S.L.push(s);return s;}
  function cambia(s,n,o){const im=S.I[n];if(!im||s.n===n)return;s.n=n;s.im=im;s.asp=im.width/im.height;Object.assign(s,o||{});s.ky=.9;s.kx=1.07;tw(s,{ky:1,kx:1},420,'b');}
  const tw=(o,to,ms,e)=>{const s=S;return new Promise(k=>{if(!s||s.fin)return k();const da={};for(const q in to)da[q]=o[q];s.Tw=s.Tw.filter(w=>{if(w.o!==o)return true;for(const q in to)delete w.to[q];return true;});s.Tw.push({o,da,to:Object.assign({},to),t:0,ms:ms/1000,e:E[e||'io'],k});});};
  const att=ms=>{const s=S;return new Promise(k=>{if(!s||s.fin)return k();s.Tw.push({o:{},da:{},to:{},t:0,ms:ms/1000,e:IDENT,k});});};
  function spargi(n,N,o){const r=(a,b)=>a+Math.random()*(b-a);for(let i=0;i<N;i++){const a=o.a==null?Math.random()*6.283:o.a+r(-(o.da||.5),o.da||.5),v=r(o.v*.45,o.v);S.P.push({n:Array.isArray(n)?n[i%n.length]:n,x:o.x+r(-1,1)*(o.rx||0),y:o.y+r(-1,1)*(o.ry||0),vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g==null?S.H*1.6:o.g,q:o.q||0,r:r(0,6),w:r(-1,1)*(o.w==null?9:o.w),s:r(o.s*.6,o.s),c:hex(Array.isArray(o.c)?o.c[i%o.c.length]:o.c||'#ffffff'),t:0,d:r(o.d*.6,o.d),cr:o.cr||0,al:o.al||1,add:o.add});}}
  const scossa=(f,d)=>{S.sc={f,d:d||.4,t:0};};
  function giro(now){if(!S||S.fin)return;const s=S;s.raf=requestAnimationFrame(giro);let dt=Math.min(.05,(now-s.t0)/1000);s.t0=now;if(document.hidden)return;dt*=s.v;s.t+=dt;
    // il bordo basso segue il pannello mentre entra ed esce
    const p=UI.querySelector('.zsheet:not(.zvp)'),R=s.el.getBoundingClientRect();const vp=s.ph*s.pan.v;let b=s.H-Math.max(0,vp-6);s.zp.style.transform='translateY('+((s.H-vp)*R.height/s.H).toFixed(2)+'px)';if(p&&!p.closest('.zghost')){const q=p.getBoundingClientRect();b=Math.min(b,(q.top-R.top+(p.querySelector('.zh')?6:0))*s.H/R.height);}s.bv=b;if(s.b0==null)s.b0=s.base=b;if(p||s.vec){s.base+=(b-s.base)*Math.min(1,dt*15);s.vec=p||Math.abs(b-s.base)>1;}else s.base=b;
    for(const w of s.Tw.slice()){w.t+=dt;const u=Math.min(1,w.ms?w.t/w.ms:1),e=w.e(u);for(const q in w.to)w.o[q]=w.da[q]+(w.to[q]-w.da[q])*e;if(u>=1){s.Tw.splice(s.Tw.indexOf(w),1);w.k();}}
    if(s.fin)return;const T=s.sc;if(T){T.t+=dt;const k=Math.max(0,1-T.t/T.d);s.sx=Math.sin(T.t*71)*T.f*k*s.W/360;s.sy=Math.cos(T.t*57)*T.f*k*s.W/360;if(k<=0)s.sc=null;}else s.sx=s.sy=0;
    // la telecamera non esce mai dal disegno
    const c=s.cam0,vh=s.base*1/s.W;const mx=Math.min(1000,(c.fy)/Math.max(.2,vh)*.995);s.cam.vw=Math.min(Math.max(c.vw,(s.hmin||0)*s.W/s.base),mx);s.ks=Math.max(.6,Math.min(1,s.base/(.95*s.W)));s.cam.fy=c.fy;s.cam.x=Math.max(s.cam.vw/2,Math.min(1000-s.cam.vw/2,c.x));if(s.base>=s.H-2){}
    if(s.passo)s.passo(s.t,dt);
    const G=s.G,g=G.g;g.viewport(0,0,s.cv.width,s.cv.height);const f=s.fondo||[.05,.205,.125];g.clearColor(f[0],f[1],f[2],1);g.clear(g.COLOR_BUFFER_BIT);
    s.L.sort((a,b)=>a.z-b.z);for(const l of s.L){if(l.prima)l.prima(s.t);if(l.fa)l.fa(s.t);else disegna(l);}
    for(let i=s.P.length;i--;){const q=s.P[i];q.t+=dt;if(q.t>q.d){s.P.splice(i,1);continue;}const fr=Math.exp(-q.q*dt);q.vx*=fr;q.vy=q.vy*fr+q.g*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.r+=q.w*dt;const u=q.t/q.d,z=q.s*(1+q.cr*u)*s.W/360;segno(q.n,q.x,q.y,z,z,q.r,q.c,q.al*Math.min(1,(1-u)*3),q.add);}
    if(s.sopra)s.sopra(s.t);if(s.nero>0)segno('px',s.W/2,s.H/2,s.W*1.1,s.H*1.1,0,s.neroC||[.03,.06,.05],s.nero);}
  async function apri(N,o){o=o||{};const imgs={};await Promise.all(N.map(async n=>{imgs[n]=await carica(n);}));const S_=!!S,V_=[...UI.children].filter(x=>!x.classList.contains('zghost'));if(S)chiudi(1);
    const el=document.createElement('div');el.id='zSn';el.style.cssText='position:absolute;inset:0;z-index:1;overflow:hidden;background:#0c1f15';const cv=document.createElement('canvas');cv.style.cssText='position:absolute;inset:0;width:100%;height:100%;display:block';el.appendChild(cv);const zp=document.createElement('div');zp.className='zpan';el.appendChild(zp);const prima=!S_&&V_.length>0;if(prima&&!ZCALM)el.style.clipPath='circle(0px at 50% 50%)';stage.insertBefore(el,UI);UI.style.display='flex';if(!prima)zHubSync();
    const W=el.clientWidth||stage.clientWidth,H=el.clientHeight||stage.clientHeight,d=Math.min(2,window.devicePixelRatio||1);cv.width=Math.round(W*d);cv.height=Math.round(H*d);const G=gl0(cv);if(!G){el.remove();return null;}
    const F={};for(const n in FAT)F[n]=fatto(n);const ph=Math.round(Math.min(H*.58,Math.max(300,H*.42)));S={el,cv,G,W,H,zp,ph,pan:{v:o.su&&prima?1:0},I:imgs,F,L:[],P:[],Tw:[],t:0,t0:performance.now(),v:ZCALM?6:1,sx:0,sy:0,base:H,ks:1,b0:null,nero:o.nero==null?(prima?0:1):o.nero,cam:{x:500,fy:1250,vw:700},cam0:{x:500,fy:1100,vw:820}};
    for(const n in imgs)tex(G,imgs[n]);for(const n in F)tex(G,F[n]);const s=S;s.rs=()=>{if(S!==s)return;const w=el.clientWidth,h=el.clientHeight;if(!w)return;s.W=w;s.H=h;cv.width=Math.round(w*d);cv.height=Math.round(h*d);};addEventListener('resize',s.rs);
    cv.addEventListener('pointerdown',()=>{s.v=5;});cv.addEventListener('pointerup',()=>{setTimeout(()=>{s.v=ZCALM?6:1;},500);});cv.addEventListener('webglcontextlost',e=>e.preventDefault());s.raf=requestAnimationFrame(giro);if(prima)s.iris=new Promise(k=>requestAnimationFrame(()=>requestAnimationFrame(k))).then(()=>zsApre(el)).then(()=>{for(const v of V_)v.remove();zHubSync();s.iris=null;});return S;}
  function chiudi(subito){const s=S;if(!s||s.chi&&!subito)return;const x=s.G.g.getExtension('WEBGL_lose_context'),e=s.el,fermo=()=>{if(s.fin)return;s.fin=true;if(S===s)S=null;cancelAnimationFrame(s.raf);removeEventListener('resize',s.rs);for(const w of s.Tw)w.k();},via=()=>{fermo();if(x)x.loseContext();};
    if(subito||ZCALM&&(subito=1)){fermo();za(e,[{opacity:1},{opacity:0}],{duration:300,fill:'both'});setTimeout(()=>{e.remove();via();},ZCALM?0:320);}else{s.chi=1;zsChiude(e,via);}}   // mentre si chiude la scena continua a vivere
  const fondoI=(n,z)=>{const s=figura(n,{x:500,y:1250,h:1250,z:z||0});s.fa=()=>{const a=mP(0,0),b=mP(1000,1250);quad(s.im,[a,[b[0],a[1]],[a[0],b[1]],b],s.col||[1,1,1],s.al);};return s;};
  const buio=(a,ms)=>tw(S,{nero:a},ms||320,'l');
  return {apri,chiudi,figura,cambia,tw,att,spargi,scossa,segno,quad,pt,mP,sP,fondoI,buio,carica,hex,get S(){return S;}};})();
