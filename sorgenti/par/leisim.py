import sys,json;sys.path.insert(0,'par')
from tuo import *
JS=r'''
window.SIM=function(N,pg,pa,LF,ID){const S_=ZLS[ID],ME=S_.me,ZLF=S_.f;const o={sfx,cpLive,zVib:0};ZLF[0]=LF[0];ZLF[1]=LF[1];ZLF[2]=LF[2];ZLT[ME].str=LF[0];for(const k of S_.T)if(k!==ME)ZLT[k].str=50+(ZLT[k].p-50)*LF[1];
 const ZS={};let win=0,PT=[],GO=[],CH=[],AS=[],lost=[],PAN=0,CO=0,BA=0,WM=[],NP=0,DIR=0;const sv=carSave;
 for(let q=0;q<N;q++){CAR=zPro(zFix(zLgNuova(ID)));const C=CAR;let es=0;
  while(!es){const g=carMyGame(),home=g.h===ME,op=home?g.a:g.h;C.status=carStatusCalc();if(C.status==='panchina')PAN++;
   C.cur={home,bench:C.status==='panchina',passes:0,fails:0,chances:0,selfish:0,lg:0,sh:0,dr:0};C.rel.team=zLgPal(home,op);HOME=kitOf(ZLT[ME]);AWAY=kitOf(ZLT[op],HOME);STRDIFF=(home?ZLF[2]:-ZLF[2])+(ZLT[ME].str-ZLT[op].str)/100;
   newMatch();MATCH.started=true;{const f=C.fx[C.round+1],rr=f&&!C.po?zLgRec(Math.round((f.date-C.fx[C.round].date)/864e5)):45;WEATHER=g.w;MATCH.wr=C.energy-63*zFat()+rr>=52?2:1;WM.push(C.energy);if(MATCH.wr===1)BA++;}let gu=0;gol=0;assist=0;
   while(!MATCH.over&&gu++<400){advanceMinute();MATCH.halftime=false;
    if(MATCH.pending){const t=MATCH.pending.type;MATCH.pending=null;MATCH.zn=(MATCH.zn||0)+1;C.cur.chances++;const r=Math.random(),k=t==='P'?.8:t==='D'?.3:pg;
      if(r<k){score.h++;gol++;karmaAdd(1);MATCH.miss=Math.max(0,MATCH.miss-2);zLgDopo({kind:'goal'});}
      else if(r<k+pa){score.h++;assist++;C.cur.passes++;karmaAdd(.8);zLgDopo({kind:'goal'});}
      else if(r<k+pa+.12){C.cur.passes++;karmaAdd(.45);MATCH.chainMin=1+((Math.random()*3)|0);}
      else{C.cur.fails++;karmaAdd(-.55);MATCH.miss+=.9;if(Math.random()<.2+.08*Math.min(MATCH.miss,4)+.04*Math.max(0,-KARMA))MATCH.counter=true;}}}
   const mg=score.h,og=score.a;if(home){g.hg=mg;g.ag=og}else{g.hg=og;g.ag=mg}if(!C.po)for(const x of C.fx[C.round].games)if(x.r){x.hg=x.r[0];x.ag=x.r[1]}
   const v=carRating(gol,assist,C.cur.passes,C.cur.fails);C.ma=v<6?C.ma+1:0;C.gol+=gol;C.assist+=assist;CO+=C.cur.chances;
   const PO=C.po,d0=PO?PO.d:C.fx[C.round].date;let e2=0;if(PO)e2=zLgPoDopo(C,mg,og);else{C.round++;e2=zLgEsito(C);if(e2===2){zLgPoVia(C);e2=0;NP++;}}const f=C.po?{date:C.po.d}:C.fx[C.round];C.energy=Math.min(100,Math.round(MATCH.energy*100)+zLgRec(f?Math.round((f.date-d0)/864e5):0));C.cur=null;es=e2;}
  if(es>0){win++;if(!C.po)DIR++;}else lost.push(C.round);const m=carTableRows().find(t=>t.name===ME);PT.push(m.pt/m.g*38);GO.push(C.gol/C.round*38);AS.push(C.assist/C.round*38);PAN;CH.push(C.round);}
 const M=a=>+(a.reduce((x,y)=>x+y,0)/Math.max(1,a.length)).toFixed(1);const R={win:+(100*win/N).toFixed(1),diretta:+(100*DIR/N).toFixed(1),playoff:+(100*NP/N).toFixed(1),pt:M(PT),gol:M(GO),ass:M(AS),fine:M(lost),pan:+(PAN/N).toFixed(1),bassa:+(BA/N).toFixed(1),en:M(WM),occ:+(CO/N/M(CH)).toFixed(2)};CAR=null;MATCH=null;st='hub';return JSON.stringify(R);};0'''
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p);ev("sfx=()=>{};0") if 0 else None
    pg.evaluate("window.setTimeout=window.setTimeout");ev("ZTIFO.ev=()=>{};window.localStorage.__proto__.setItem=()=>{};0");ev(JS)
    for LF in json.loads(sys.argv[1]):
        for (a,b_) in ((.30,.10),(.38,.12),(.46,.14)):
            print(LF,a,ev(f"SIM({sys.argv[2]},{a},{b_},{json.dumps(LF)},'{sys.argv[3]}')"),flush=True)
    print(e);b.close()
