# matrice esiti x modalita': si gioca davvero e si controlla quali suoni partono
import sys,json;sys.path.insert(0,'par')
import audio
from audio import *
audio.SPIA="""()=>{window.__s=[];const o=AudioBufferSourceNode.prototype.start,k=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(!(d instanceof AudioDestinationNode))this.__d=d;return k.call(this,d,...a)};AudioBufferSourceNode.prototype.start=function(...a){let g=this.__d;while(g&&!(g instanceof GainNode))g=g.__d;__s.push([this.buffer,this.loop,g?g.gain.value:1,this.context.currentTime]);return o.apply(this,a)}}"""
LEGGI="""(()=>{const B=ZTIFO.banchi,N=new Map();for(const b in B)for(const k in B[b])if(B[b][k]&&B[b][k].b)N.set(B[b][k].b,b+':'+k);for(const k in ZSUB)if(k.endsWith('_'))N.set(ZSUB[k],k);return JSON.stringify(__s.splice(0).map(q=>[N.get(q[0])||'?',+q[2].toFixed(2),q[1]]));})()"""
ESITI=[]
class G:
    def __init__(s,p,i):
        s.i=i;s.b,s.pg,s.e,s.ev=apri2(p);s.w=s.pg.wait_for_timeout
        if i.startswith('L'):s.ev(f"CAR=null;ZPVC={json.dumps(i[1:])};zPvGioca();0")
        else:s.ev(f"CAR=null;localStorage.removeItem('sz_l_{i}');ZGIO['{i}']();0")
        s.w(2600)
        if s.pg.locator('#hPlay').count():s.pg.locator('#hPlay').first.tap(no_wait_after=True)
        s.w(1500);s.asp("(!!MATCH||!!ZRG||!!ZDC)&&!document.getElementById('zcur')&&!document.getElementById('zLu')&&!!ZTIFO.stato.letto" if i!='rig2026' else "1",30000);s.w(900)
        for _ in range(6):
            if s.ev("!!MATCH&&!MATCH.started"):s.pg.touchscreen.tap(180,298);s.w(900)
    def leggi(s):
        L=json.loads(s.ev(LEGGI));R=set()
        for n,v,l in L:
            if l:continue
            k=n.split(':')[-1]
            if k=='gol1':
                if v>.4:R.add('BOATO')
            elif k=='no1':R.add('DELUSIONE')
            elif k=='app':R.add('APPLAUSO')
            elif k in('c1','c2'):R.add('calcio')
            elif k=='gu':R.add('guanto')
            elif k=='re':R.add('rete')
            elif k in('pa1','pa2'):R.add('palo')
            elif k=='uno':R.add('fischio')
            elif k=='tre':R.add('TRIPLICE')
            elif k in('arm1','arm2'):R.add('armonica')
            elif k in('fan3_','fan4_'):R.add(k)
        return R
    def ver(s,nome,si,no=''):
        R=s.leggi();S,N=set(si.split()),set(no.split());ok=S<=R and not(N&R);ESITI.append((s.i,nome,ok));print(('ok   ' if ok else 'ERR  ')+f'{s.i:18}{nome:34}',' '.join(sorted(R)),'' if ok else f'| attesi {S-R} vietati {N&R} | errori {s.e}',flush=True)
    def asp(s,c,t=8000):
        for _ in range(t//60):
            if s.ev(c):return True
            s.w(60)
        print('     attesa scaduta:',s.i,c,s.ev("st"),flush=True);return False
    def pronto(s,tipo='A'):
        s.ev("M=null;res=null;aim=null;st='comm';MATCH.over=false;MATCH.min=ZSD?82:ZDR&&ZDR.Y.da?ZDR.Y.da[0]+1:30;if(ZSD)score={h:0,a:3};if(ZDR&&ZDR.Y.ex)score={h:0,a:0};if(ZDR)ZDR.rip=0;MATCH.halftime=false;MATCH.hold=0;MATCH.queued=[];MATCH.plan=[];MATCH.chainMin=0;MATCH.pending={type:'%s'};MATCH.pendingT=.05;0"%tipo);s.asp("st==='aim'");s.w(1700)
    def tiro(s,k):
        s.leggi();s.ev("aim={sx:0,sy:0,cx:0,cy:0,power:.8,dPow:.8,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x)+camRot,active:false};classify();startStrike();strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");s.asp("st==='fly'",3000)
        s.ev({'gol':"goal();0",'parata':"M.rebound=M.loose=false;fail('Parato');0",'fuori':"fail('Fuori');0",'palo':"(()=>{const b=M.ball;for(const m of M.mates)m.x=-50;M.kicker.x=-60;M.pastKeeper=true;b.x=GX+POST;b.z=1;b.y=-.1;b.vx=0;b.vy=-15;b.vz=0;checks(.4);})();0",'sbaglia':"fail('Palla mancata');0"}[k]);s.w(700)
    def chiudi(s):
        if s.e:ESITI.append((s.i,'errori pagina',False));print('ERRORI',s.i,s.e)
        s.b.close()
def azioni(g,tipo='A',serie=('gol','parata','fuori','palo')):
    for k in serie:
        g.pronto(tipo);g.tiro(k);g.ver({'gol':'gol mio','parata':'tiro parato','fuori':'tiro fuori','palo':'palo'}[k]+' ('+tipo+')',{'gol':'rete BOATO','parata':'guanto DELUSIONE','fuori':'DELUSIONE','palo':'palo DELUSIONE'}[k],{'gol':'DELUSIONE'}.get(k,'BOATO'));g.w(3600)
def subito(g):
    g.ev("M=null;res=null;aim=null;st='comm';MATCH.over=false;MATCH.halftime=false;MATCH.min=30;MATCH.hold=0;MATCH.pending=null;MATCH.plan=[];MATCH.queued=[{text:'GOL!',team:'a',goal:true}];MATCH.tick=99;__s.length=0;0");g.w(1800);A=g.ev('!!MATCH.away');g.ver('gol subito'+(' fuori casa' if A else ''),'BOATO' if A else 'DELUSIONE','DELUSIONE' if A else 'BOATO')
def contro(g):
    g.w(3500);g.ev("0");g.leggi();g.ev("newMoment('A');st='fly';M.counterMode={};endCounter('save');0");g.w(500);A=g.ev('!!MATCH.away');g.ver('mia parata su contropiede'+(' fuori casa' if A else ''),'guanto DELUSIONE' if A else 'guanto APPLAUSO')
def pausa(g):
    g.w(1200);g.ev("M=null;res=null;aim=null;st='comm';MATCH.queued=[];MATCH.pending=null;MATCH.chainMin=0;MATCH.plan=[70];MATCH.min=44;MATCH.hold=0;0");g.asp("MATCH.halftime");g.w(1300);g.ver('intervallo','fischio APPLAUSO','TRIPLICE');g.ev("MATCH.halftime=false;0")
def fine(g,h,a,nome,si,no=''):
    g.ev("if(MATCH&&!MATCH.over&&!document.getElementById('zZa')){M=null;res=null;aim=null;st='comm';MATCH.pending=null;MATCH.halftime=false;MATCH.min=50;MATCH.hold=99;}0");g.w(6500)
    g.ev("M=null;res=null;aim=null;st='comm';MATCH.over=false;score={h:%d,a:%d};MATCH.pending=null;MATCH.queued=[];MATCH.plan=[];MATCH.chainMin=0;MATCH.halftime=false;MATCH.xt=0;MATCH.min=(ZDR&&ZDR.Y.fin||90)-1;if(ZDR){ZDR.gs=[99];ZDR.rip=0;}MATCH.hold=0;0"%(h,a));g.leggi();g.asp("!MATCH||st==='final'");g.w(4700);g.ver(f'fine {h}-{a} {nome}',si,no)
def rigori(g,copione,nome,finale,si,no=''):
    # copione: coppie (io, lui): io gol/parata/fuori/palo, lui gol/paro/fuori
    for io,lui in copione:
        if not g.asp("st==='aim'||!!document.getElementById('zZa')",9000):return
        if g.ev("!!document.getElementById('zZa')"):break
        g.w(400);g.tiro(io);g.ver(nome+' io: '+io,{'gol':'rete BOATO','parata':'guanto DELUSIONE','fuori':'DELUSIONE','palo':'palo DELUSIONE'}[io],'DELUSIONE' if io=='gol' else 'BOATO')
        if not g.asp("M&&M.rg&&M.zz&&M.zz.p&&M.zz.f===0||!!document.getElementById('zZa')||!ZRG",9000):return
        if g.ev("!ZRG||!!document.getElementById('zZa')"):break
        g.leggi();g.asp("M.zz.f===1");g.ev({'paro':"(()=>{const Z=M.zz;Z.im=Z.fu=false;Z.c=Z.s;Z.tc=Z.tk;})();0",'gol':"(()=>{const Z=M.zz;Z.im=Z.fu=false;Z.c=Z.s?-Z.s:1;Z.tc=Z.tk;})();0",'fuori':"(()=>{const Z=M.zz;Z.fu=true;Z.im=false;Z.c=1;Z.tc=Z.tk;})();0"}[lui]);g.asp("!M.zz||M.zz.f>=2");g.w(500);g.ver(nome+' lui: '+lui,{'paro':'fischio calcio guanto BOATO','gol':'fischio calcio DELUSIONE','fuori':'fischio calcio BOATO'}[lui],'BOATO' if lui=='gol' else 'DELUSIONE')
    if finale:g.asp("!ZRG||!!document.getElementById('zZa')",9000);g.w(600);v=g.ev("JSON.stringify([ZTIFO.stato.V,ZTIFO.stato.te])");R=g.leggi();print('     finale',nome,sorted(R),v,flush=True);ok=all(x in str(R)+v for x in si.split()) or 'BOATO' in R and si=='gol' and not any(x in R for x in no.split());ESITI.append((g.i,'finale '+nome,ok));print(('ok   ' if ok else 'ERR  ')+f'{g.i:18}finale {nome}')
def so(g,seq,nome):   # rigori di carriera raccontati: seq = 1 segna 0 sbaglia, alternati noi/loro, dopo due tocca a me
    g.w(3000);g.ev("M=null;res=null;aim=null;st='comm';score={h:1,a:1};MATCH.over=false;MATCH.halftime=false;MATCH.min=90;MATCH.pending=null;MATCH.queued=[];MATCH.plan=[];MATCH.speed=1;MATCH.off=0;MATCH.so={a:[],b:[],t:99};0")
    for k,v in enumerate(seq):
        if k%2==0 and g.ev("MATCH.so.a.length===2"):
            g.ev("MATCH.so.t=0;0");g.asp("st==='aim'");g.w(300);g.tiro('gol' if v else 'parata');g.ver(f'{nome} tiro mio {"gol" if v else "parato"}','BOATO' if v else 'guanto DELUSIONE','DELUSIONE' if v else 'BOATO');g.asp("st==='comm'");g.ev("MATCH.so&&(MATCH.so.t=99);0");g.w(1200);continue
        g.leggi();g.ev("(()=>{const o=Math.random;Math.random=()=>%s;try{MATCH.so.t=0;cpSo(0);}finally{Math.random=o;}if(MATCH.so)MATCH.so.t=99;})();0"%('.1' if v else '.9'));g.w(900);bene=v if k%2==0 else not v
        g.ver(f'{nome} {"nostro" if k%2==0 else "loro"} {"segna" if v else "sbaglia"}','calcio BOATO' if bene else 'calcio DELUSIONE','DELUSIONE' if bene else 'BOATO');g.w(1200)
    g.leggi();g.ev("MATCH.so.t=0;cpSo(0);0");g.w(700);R=g.leggi();v=g.ev("JSON.stringify([ZTIFO.stato.V,MATCH.pen,st])");vin=g.ev("MATCH.pen>0");ok=('BOATO' in R or 'gol' in v) if vin else ('DELUSIONE' in R or '"no"' in v);ESITI.append((g.i,nome+' chiusa',ok));print(('ok   ' if ok else 'ERR  ')+f'{g.i:18}{nome} chiusa',sorted(R),v,flush=True)
def caso(p,i):
    g=G(p,i);print('=====',i,g.ev("JSON.stringify(ZTIFO.stato)")[:120],flush=True)
    try:
        if i.startswith('L'):
            azioni(g);azioni(g,'P');subito(g);contro(g);pausa(g);so(g,[1,0,1,0,1,0],'dischetto vinto')
            g.ev("MATCH=null;st='hub';0");g.w(1500);g.ev(f"ZPVC={json.dumps(i[1:])};zPvGioca();0");g.w(5500);g.pg.touchscreen.tap(180,298);g.w(1000);so(g,[0,1,0,1,0],'dischetto perso')
            g.ev("MATCH.so=null;0");fine(g,2,1,'vinta','TRIPLICE BOATO','DELUSIONE')
            g.ev("0");fine(g,0,1,'persa','TRIPLICE DELUSIONE','BOATO');fine(g,1,1,'pari','TRIPLICE APPLAUSO','BOATO DELUSIONE')
        elif i in('ita2000','ita1990','mln2005','rig2026'):
            if i=='rig2026':g.ev("zRwGioca({me:'ITALIA' in ZNN?'ITALIA':ZRWN[0],r:4,op:[0,1,2,3,4].map(k=>ZRWN[k+5]),log:[[1,0],[1,0],[1,0],[1,0]]});0");g.asp("st==='aim'",30000)
            rigori(g,[('gol','paro'),('gol','gol'),('gol','fuori'),('gol','paro')],'serie vinta',1,'gol','DELUSIONE')
            if i=='ita1990':g.w(7000);print('     dopo:',g.ev("ZDR&&ZDR.id+' '+st"));fine(g,1,0,'mondiale vinto','TRIPLICE BOATO','DELUSIONE');g.pg.locator('#zzR').tap(no_wait_after=True);g.w(6000);
            elif i=='rig2026':g.ev("document.getElementById('zZa').remove();zZaPulisci();zRwGioca({me:ZRWN[0],r:0,op:[0,1,2,3,4].map(k=>ZRWN[k+5]),log:[]});0");g.w(6000)
            else:g.pg.locator('#zzR').tap(no_wait_after=True);g.w(1500)
            rigori(g,[('parata','gol'),('fuori','gol'),('palo','gol')],'serie persa',1,'','BOATO')
        elif i=='col1999':
            for esito in('paro','paro','paro','gol'):
                if esito=='gol':g.pg.locator('#zzR').tap(no_wait_after=True);g.w(5500)
                g.ev("MATCH.min={0:4,1:74,2:89}[ZRG.sv];MATCH.queued=[];MATCH.hold=0;MATCH.tick=99;0");g.asp("M&&M.rg&&M.zz&&M.zz.p&&M.zz.f===0",9000);g.leggi();g.asp("M.zz.f===1");g.ev({'paro':"(()=>{const Z=M.zz;Z.c=Z.s;Z.tc=Z.tk;Z.im=Z.fu=false})();0",'gol':"(()=>{const Z=M.zz;Z.c=Z.s?-Z.s:1;Z.tc=Z.tk;})();0"}[esito]);g.asp("M.zz.f>=2");g.w(500);g.ver('rigore di Palomo: '+esito,'fischio calcio guanto BOATO' if esito=='paro' else 'DELUSIONE','DELUSIONE' if esito=='paro' else 'BOATO');g.w(2500)
            g.pg.locator('#zzR').tap(no_wait_after=True);g.w(5500);g.ev("M=null;st='comm';MATCH.pending=null;MATCH.queued=[];MATCH.min=10;MATCH.hold=0;MATCH.tick=99;__s.length=0;0");g.w(1600);g.ver('gol della Colombia','BOATO','DELUSIONE');g.w(3000);g.ev("M=null;st='comm';MATCH.pending=null;MATCH.queued=[];MATCH.min=47;MATCH.hold=0;MATCH.tick=99;__s.length=0;0");g.w(1500);g.ver('rigore nostro parato','guanto DELUSIONE','BOATO')
        elif i in('ctn2009','udn2013'):
            for k,si,no in(('parata','guanto DELUSIONE','BOATO'),('fuori','DELUSIONE','BOATO'),('palo','palo DELUSIONE','BOATO'),('sbaglia','DELUSIONE','BOATO'),('gol','rete BOATO','DELUSIONE')):
                if not g.asp("st==='aim'"):break
                g.w(500);g.tiro(k);g.ver({'parata':'tiro parato','fuori':'fuori','palo':'palo','sbaglia':'palla mancata','gol':'gol'}[k],si,no);g.asp("!!document.getElementById('zZa')||!!CAR",7000);g.w(700);g.ver('   e il finale','','BOATO' if k!='gol' else 'DELUSIONE')
                if k!='gol':g.pg.locator('#zzR').tap(no_wait_after=True);g.w(2500)
            if i=='ctn2009':
                g.pg.locator('#zzR').tap(no_wait_after=True);g.asp("st==='aim'");g.w(500);g.leggi();g.ev("aim={sx:0,sy:0,cx:0,cy:0,power:.8,dPow:.8,ang:Math.atan2(-M.ball.y,GX-1-M.ball.x)+camRot,active:false};classify();startStrike();strike.hit={u:0,v:.1,px:100,py:300,t:.05,mis:false};st='hit';0");g.asp("st==='fly'");g.ev("(()=>{const b=M.ball;b.x=GX;b.y=-.1;b.z=BAR-.05;b.vy=-15;b.vz=0;M.pastKeeper=true;checks(.3);})();0");g.w(700);g.ver('traversa e gol','palo rete BOATO','DELUSIONE')
        elif i=='sma2001':
            for k,si,no in(('gol','rete BOATO','DELUSIONE'),('parata','guanto DELUSIONE','BOATO'),('gol','rete BOATO','DELUSIONE'),('fuori','DELUSIONE','BOATO')):
                g.asp("st==='aim'");g.w(1700);g.tiro(k);g.ver(k,si,no);g.w(600)
            for h,k,n in((32,'BOATO','riuscita'),(5,'DELUSIONE','fallita')):
                g.w(3600);g.leggi();g.ev(f"score.h={h};zJpFine({'true' if h>30 else 'false'});0");g.w(500);g.ver('fine '+n,k,'DELUSIONE' if h>30 else 'BOATO');g.ev("document.getElementById('zZa').remove();0")
        else:
            if i=='zai1974':g.w(12500);g.leggi()
            azioni(g,serie=('gol','parata','fuori') if i=='sas1914' else ('gol','parata','fuori','palo'));subito(g) if i not in('sas1914',) else None
            if g.ev("!ZDR&&!ZSD"):pausa(g)
            F={'zai1974':((3,3,1),(1,3,0)),'int2025':((5,0,1),(2,0,2),(0,1,0)),'ita1934':((3,3,1),(2,3,0)),'sas1914':((3,2,3),),'msr2002':((4,0,1),(2,0,2),(1,2,0)),'smd1992':((2,1,1),(1,2,0))}.get(i,((2,0,1),(0,2,0),(1,1,2)) if g.ev('!cpKO()') else ((2,0,1),(0,2,0)))
            for n,(h,a,v) in enumerate(F):
                if n:
                    g.w(1500)
                    if g.pg.locator('#zzR').count():g.pg.locator('#zzR').first.tap(no_wait_after=True);g.w(6500 if i!='ita1934' else 3500)
                fine(g,h,a,{1:'riuscita',0:'fallita',2:'a meta',3:'tregua'}[v],('' if v==3 else 'TRIPLICE ')+{1:'BOATO',0:'DELUSIONE',2:'APPLAUSO',3:'armonica APPLAUSO'}[v],{1:'DELUSIONE',0:'BOATO APPLAUSO',2:'BOATO DELUSIONE',3:'TRIPLICE fischio'}[v])
    except Exception as x:ESITI.append((i,'GUASTO',False));print('GUASTO',i,str(x)[:300],g.e,flush=True)
    g.chiudi()
if __name__=='__main__':
    with sync_playwright() as p:
        for i in sys.argv[1:]:caso(p,i)
    print('TOTALE',sum(1 for x in ESITI if x[2]),'su',len(ESITI),'falliti',[x[:2] for x in ESITI if not x[2]])
