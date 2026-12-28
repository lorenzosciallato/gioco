// ================= IL VISO: espressioni DISEGNATE =================
// Occhi, sopracciglia e bocca non li disegna mai il codice. Ogni posa ha il suo viso disegnato e, in un atlante a parte (i_f<posa>.webp),
// gli stessi tre pezzetti di viso (os occhio vicino, od occhio lontano, b bocca) ridisegnati in più espressioni e allineati al punto.
// Cambiare espressione = mettere un altro ritaglio sopra, cucito alla rete della figura. I passaggi vanno per disegni vicini (A aperto, B socchiuso, C chiuso), senza dissolvenze.
// Dati scritti da imp/z/espressioni.py (espressioni<N>.json): r = riquadro nel disegno, s = dove sta ogni espressione nell'atlante.
const ZPU_E={"corpo1":{"atl":"fk1","w":836,"h":83,"z":{"os":{"r":[263,93,350,176],"s":{"A":[87,0],"B":[174,0],"C":[261,0]}},"od":{"r":[359,87,398,170],"s":{"A":[387,0],"B":[426,0],"C":[465,0]}},"b":{"r":[315,183,398,240],"s":{"0":[504,0],"A":[587,0],"B":[670,0],"C":[753,0]}}}},"divanor1":{"atl":"fd1","w":1158,"h":89,"z":{"os":{"r":[243,83,318,172],"s":{"A":[75,0],"B":[150,0],"C":[225,0],"D":[300,0],"E":[375,0]}},"od":{"r":[335,85,374,168],"s":{"A":[489,0],"B":[528,0],"C":[567,0],"D":[606,0],"E":[645,0]}},"b":{"r":[281,187,360,242],"s":{"0":[684,0],"A":[763,0],"B":[842,0],"C":[921,0],"D":[1000,0],"E":[1079,0]}}}},"voltar1":{"atl":"fv1","w":627,"h":95,"z":{"os":{"r":[273,87,356,182],"s":{"A":[83,0],"C":[166,0]}},"od":{"r":[361,85,406,166],"s":{"A":[294,0],"C":[339,0]}},"b":{"r":[321,185,402,242],"s":{"0":[384,0],"A":[465,0],"C":[546,0]}}}}};
// i pezzi di ogni ragazza (li scrive imp/z/pupazzo.py in pupazzo<N>.json): corpo, gomito, braccio con le chiavi, avambraccio e mano aperta, le altre pose
const ZPU_P={1:{c:'corpo1',gom:[.888,.708],te:{u:.54,v:.2,r:.36,pu:.54,pv:.4},bk:{n:'bk1',h:347,pu:.3402,pv:.9039,dito:[.2,.3]},ab:{n:'ab1',h:394,pu:.7685,pv:.8719,dito:[.12,.21],r:-.03},as:{n:'as1',h:304,pu:.397,pv:.8487,dito:[.545,.05],palmo:[.72,.09]},
  nu:'nuca1',v:'voltar1',tv:{u:.64,v:.2,r:.36,pu:.62,pv:.4},d:'divanor1',td:{u:.51,v:.2,r:.36,pu:.5,pv:.42},l:'lenzr1',pop:[[.34,.1,62,.4],[.77,.245,66,-.5],[.17,.36,50,1.3]]}};
// un pupazzo: la figura con la sua rete e i ritagli del viso cuciti sopra. G.vi = {os,od,b}: quale disegno per ogni pezzetto. G.metti(nome) cambia posa
function zpuCrea(n,o){const Z=ZSCN,S=Z.S,G=Z.figura(n,o),N=3,A=new Float32Array(N*N*24),vi={os:'A',od:'A',b:'A'};let E=ZPU_E[n];
  const V={z:G.z+.02,fa(){if(!E||G.al<=.003||Math.abs(G.kx)<.05)return;const gl=S.G.g,im=S.I[E.atl],W=G.im.width,H=G.im.height,q=G.col||[1,1,1];if(!im)return;
      gl.bindTexture(gl.TEXTURE_2D,Z.tex(im));gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.uniform4f(S.G.c,q[0],q[1],q[2],G.al);const t=G.tin;gl.uniform4f(S.G.k,t?t[0]:0,t?t[1]:0,t?t[2]:0,t?t[3]:0);
      for(const z in E.z){const c=E.z[z],p=c.s[vi[z]];if(!p)continue;const m=1.5,x0=c.r[0]+m,y0=c.r[1]+m,x1=c.r[2]-m,y1=c.r[3]-m,P=[];
        for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const x=x0+(x1-x0)*i/N,y=y0+(y1-y0)*j/N,s=Z.pt(G,x/W,y/H);P.push(s[0]/S.W*2-1,1-s[1]/S.H*2,(p[0]+x-c.r[0])/E.w,(p[1]+y-c.r[1])/E.h);}
        let k=0;const pu=(i,j)=>{const a=(j*(N+1)+i)*4;A[k++]=P[a];A[k++]=P[a+1];A[k++]=P[a+2];A[k++]=P[a+3];};for(let j=0;j<N;j++)for(let i=0;i<N;i++){pu(i,j);pu(i+1,j);pu(i,j+1);pu(i+1,j);pu(i+1,j+1);pu(i,j+1);}
        gl.bufferData(gl.ARRAY_BUFFER,A,gl.STREAM_DRAW);gl.drawArrays(gl.TRIANGLES,0,N*N*6);}}};
  S.L.push(V);G.vi=vi;G.metti=m=>{G.n=m;G.im=S.I[m];G.asp=G.im.width/G.im.height;E=ZPU_E[m];};
  // una fila di disegni a tempo: [[ms, {os,od,b}], ...]. Chi arriva dopo ferma chi c'era prima
  let giro=0;G.fila=async L=>{const g=++giro;for(const [ms,e] of L){if(g!==giro||Z.S!==S||S.fin)return false;Object.assign(vi,e);if(ms)await Z.att(ms);}return g===giro;};return G;}
// un pezzo che ruota attaccato a un altro (l'avambraccio al gomito, la mano al polso): r è il suo angolo rispetto al padre
function zpuPezzo(P,B,su,sv){const S=ZSCN.S,s=zsAppeso(P,B.n,{su,sv,ax:B.pu,ay:B.pv,h:10,z:P.z+.05,r:0,bh:B.h,vis:1}),p0=s.prima,G=P.rad||P;s.rad=G;s.prima=()=>{p0();s.h=G.h*s.bh/760;s.kx=P.kx;s.ky=P.ky;s.col=P.col;s.al=P.al*s.vis;s.a=P.a+s.r;};
  s.metti=(B2,u,v)=>{s.n=B2.n;s.im=S.I[B2.n];s.asp=s.im.width/s.im.height;s.ax=B2.pu;s.ay=B2.pv;s.bh=B2.h;if(u!=null){s.su=u;s.sv=v;}};return s;}
