import sys;sys.path.insert(0,'par')
import esitimatrice as E
from esitimatrice import *
with sync_playwright() as p:
    g=G(p,'npl1962');g.pronto('A');g.tiro('gol');g.w(3600)
    for k in range(4):
        print(g.ev("JSON.stringify([st,MATCH.min,MATCH.over,MATCH.halftime,MATCH.tick,MATCH.hold,MATCH.queued,MATCH.away,score,!!M,MATCH.lines.length])"))
        g.ev("M=null;res=null;aim=null;st='comm';MATCH.over=false;MATCH.halftime=false;MATCH.min=30;MATCH.hold=0;MATCH.pending=null;MATCH.plan=[];MATCH.queued=[{text:'GOL!',team:'a',goal:true}];MATCH.tick=99;0");g.leggi()
        for q in range(4):g.w(450);print('  ',g.leggi(),g.ev("JSON.stringify([st,MATCH.min,MATCH.hold,score,MATCH.lines.slice(-2).map(l=>l.text+l.team+l.goal),ZCS.last&&ZCS.last.text,ZTIFO.stato.V])"))
        g.w(3500)
    print(g.e)
