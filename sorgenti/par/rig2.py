import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zRgVia();0");w(5500)
    ev("ZTIFO.ev=()=>{};0")
    print(ev(r"""(()=>{st='scena';const R={};const tab=zRgTab,F=zRgFine,C=zRgCalcia,I=zIris;
     for(const [nome,q,pi,solo] of [['ITA a caso presto',0,.72,0],['ITA a caso tardi',1,.72,0],['ITA riflessi medi',2,.72,0],['ITA riflessi pronti',3,.72,0],['MARTIN a caso',1,0,1],['MARTIN medi',2,0,1],['MARTIN pronti',3,0,1]]){let win=0,vit=0,sv=0,tir=0,par=0;
      for(let g=0;g<400;g++){const Z={a:[],b:[],sv:0};if(solo){Z.solo=1;Z.dopo=()=>{};}let w=0;ZRG=Z;while(!(w=solo?(Z.b.length!==Z.sv?-1:Z.sv>=3?1:0):zRgEsito())){if(!solo&&Z.a.length<=Z.b.length){Z.a.push(Math.random()<pi);continue;}
        const s0=Z.sv;M=null;zRgVuoto();const p_=mk(GX+1.4,14.9,ZRK.o);M.defs=[p_];const r=Math.random(),s=r<.38?-1:r<.76?1:0,z=M.zz={t:0,f:0,p:p_,x0:p_.x,y0:p_.y,s,c:null,ts:1,tk:2.4};zRgTiro(z);const scelta=()=>q<2?pick([-1,0,1]):z.s,quando=q===0?.8:q===1?2.3:2.4+(q===2?.36:.29)+(Math.random()+Math.random()-1)*.12;let k=0;
        while(z.f<2&&k++<400){if(z.t>=quando&&z.c==null)zRgScegli(scelta());zRgUp(.016);}tir++;par+=Z.sv-s0;}
        if(w>0)vit++;if(w>0&&(solo||Z.sv>=2))win++;sv+=Z.sv;}
      R[nome]=[win/4+'% sfida',vit/4+'% serie',(100*par/tir).toFixed(0)+'% parate'];}ZRG=null;return JSON.stringify(R);})()"""),e);b.close()
