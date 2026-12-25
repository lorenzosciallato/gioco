window.bot=(fin)=>{const g=__g,M=g.M;let n=0;
 const sim=(hold)=>{const p=[];let y=0,vy=-575,su=.17;for(let i=0;i<120;i++){const dt=1/120;if(hold&&su>0){su-=dt;vy-=1350*dt;}vy+=(vy<0?2060:2500)*dt;y+=vy*dt;if(y>=0&&i>3)break;p.push(-y);}return p;},S=[sim(false),sim(true)];
 const urta=(o,dx,h)=>{const a=o.x-M.x-dx,b=a+o.w,al=o.vola?6:0,to=al+o.h+(o.vola?6:0),ix=o.w*.16,m=5,c=(x0,x1,y0,y1)=>x1+m>a+ix&&x0-m<b-ix&&h+y1>al+(o.vola?5:0)&&h+y0-2<to*(o.vola?1:.84);return c(-31,39,7,68)||c(30,60,48,82);};
 while(n++<900000&&M.x<fin&&(g.stato==='uscita'||g.stato==='corsa'||g.stato==='rincorsa')){
  const v=g.v||400,L=g.ob.filter(o=>(!o.vola||(o.sale&&!o.su))&&o.x+o.w>M.x-60&&o.x<M.x+v*1.6);
  if(L.length&&M.y>=M.gz-.5&&g.stato==='corsa'){
    const ok=(k,t0)=>{const p=S[k];for(let i=0;i<p.length+6;i++){const h=i<p.length?p[i]:0,t=t0+i/120;for(const o of L)if(urta(o,v*t+(o.vola?52*t:0),h))return false;}return true;};
    // serve saltare? si salta il piu' tardi possibile
    let serve=99;for(let i=0;i<150;i++){if(L.some(o=>urta(o,v*i/120,0))){serve=i/120;break;}}
    if(serve<.42){for(const k of[0,1])if(ok(k,0)){let dopo=ok(k,1/120)&&ok(k,3/120);if(!dopo||serve<.05){g.dito=!!k;g.salta();break;}}}
  }
  g.passo(1/120);
 }
 return [g.stato,Math.round(M.x),g.metri(),Math.round(g.v),g.ob.filter(o=>o.colpito||Math.abs(o.x-M.x)<150).map(o=>[o.n,Math.round(o.x-M.x),Math.round(o.w),!!o.colpito,o.su])];};