import sys;sys.path.insert(0,'par')
from tuo import *
JS=r'''window.SIMR=function(N,pg,pa){let win=0,D=0,CH=0,H=0,A=0;for(let q=0;q<N;q++){newMatch();MATCH.started=true;MATCH.plan=zDrPiano();MATCH.wr=2;KARMA=0;score={h:0,a:0};let gu=0;
 while(!MATCH.over&&gu++<400){advanceMinute();MATCH.halftime=false;if(MATCH.pending){const t=MATCH.pending.type;MATCH.pending=null;CH++;const r=Math.random(),k=t==='P'?.75:t==='D'?pg*.6:pg;
 if(r<k){score.h++;karmaAdd(1);MATCH.miss=Math.max(0,MATCH.miss-2);}else if(r<k+pa){score.h++;karmaAdd(.8);}else if(r<k+pa+.12){karmaAdd(.45);MATCH.chainMin=1+((Math.random()*3)|0);}
 else{karmaAdd(-.55);MATCH.miss+=.9;if(Math.random()<.2+.08*Math.min(MATCH.miss,4)+.04*Math.max(0,-KARMA))MATCH.counter=true;}}}
 H+=score.h;A+=score.a;if(score.h-score.a>=5)win++;}return [Math.round(1000*win/N)/10+'%','gol '+(H/N).toFixed(1)+' - '+(A/N).toFixed(1),'occ '+(CH/N).toFixed(1)].join(' ');};0'''
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);w=pg.wait_for_timeout;ev("zDrVia(1);0");w(500);ev("zDrFine=()=>{};ZTIFO.ev=()=>{};0");ev(JS)
    for s in (-.1,-.2,-.3):
        for a,q in ((.38,.12),(.5,.14),(.62,.14)):print(s,a,ev(f"STRDIFF={s};SIMR(400,{a},{q})"))
    print(e);b.close()
