# ================= V182 · i suoni approvati: ogni livello e ogni epoca col suo banco =================
_i=b.index("const ambient=()=>{},sfx=");_j=b.index("const zRe=(t,n)=>",_i);b=b[:_i]+open('g102/suoni_nuovi.js',encoding='utf8').read()+b[_j:]
r("sfx('riga',team);","sfx('riga',team,text);")                                        # la frase porta con se' il suono del pallone
r("},1300);sfx('fischio');addLine(zBn()===14","},zBn()===34?4200:1300);sfx('fischio','fine');addLine(zBn()===14")   # triplice; a Highbury la banda aspetta che finisca
r("function zPvFine(){if(ZSD)return;","function zPvFine(){if(ZSD||ZDR)return;")            # il tocco sul fischio finale non esce dalla sfida prima del cartello
r("const Y=ZDK[id];ZPV=1;","const Y=ZDK[id];ZPV=1;if(!sub)ZTIFO.apre(Y.id||id);")
r("function zZaVia(scena){zZaMondo();","function zZaVia(scena){zZaMondo();if(scena)ZTIFO.apre('zai1974');")
r("zCurtain(home?me:op,home?op:me,'<span>'+esc(cpLab())","ZTIFO.apre(C.sfl||'');zCurtain(home?me:op,home?op:me,'<span>'+esc(cpLab())")
r("const zSuo=(n,v,rt,t)=>{try{","const zSuo=(n,v,rt,t)=>{try{if(n.slice(0,3)==='fan'){ZTIFO.fan(n,v);return;}")   # le fanfare si possono sfumare
r("setInterval(()=>SND.scena(","setInterval(()=>SND.scena(ZTIFO.muto?0:")                  # Vercelli e La Spezia hanno la loro musica
r("return {scena,muta,vol,verso,","return {scena,muta,vol,verso,get out(){return out;},")
r("try{zRumore('vento',0,.22);}catch(e){}","")                                             # Tregua: il vento finto lascia il posto alla registrazione
# ogni finale dice al pubblico com'e' andata
r("if(w>0)sfx('gol');MATCH.over=true;MATCH.overT=0;st='final';return;}","sfx('esito',w>0?1:0);MATCH.over=true;MATCH.overT=0;st='final';return;}")   # rigori di carriera
r("const Z=ZRG,PM=Z.solo,X=ZRX;","const Z=ZRG,PM=Z.solo,X=ZRX;sfx('esito',ok?1:!PM&&zRgEsito()>0?2:0);")                          # serie di rigori e Martin
r("zTfDai('ctn2009',(ok?ZDC.tg?7:1:0)","sfx('esito',ok?1:tr?2:0);zTfDai('ctn2009',(ok?ZDC.tg?7:1:0)")                              # Anche a Tonga
r("if(ok){zZaPulisci();zLgApri('udn2013',1);return;}","sfx('esito',ok?1:0);if(ok){zZaPulisci();zLgApri('udn2013',1);return;}")   # il cucchiaio
r("function zJpFine(ok){if(document.getElementById('zZa'))return;","function zJpFine(ok){if(document.getElementById('zZa'))return;sfx('esito',ok?1:0);")
import base64 as _b6
for _n in (1,2,3,4):
    _q=_b6.b64encode(open('sor/fan%d.mp3'%_n,'rb').read()).decode();b,_c=re.subn(r"((?:const ZSUO=\{|,)fan%d:')[A-Za-z0-9+/=]+(')"%_n,lambda m:m.group(1)+_q+m.group(2),b,count=1);assert _c==1,_n
