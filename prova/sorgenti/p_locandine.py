
# ================= LE LOCANDINE · la scheda della sfida diventa il manifesto di quel giorno =================
r("#ui .zmi{all:unset;",open('g102/locandine.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
import os as _os
_lo=open('g102/locandine.js',encoding='utf8').read()
if _os.path.exists('g102/premi.json'):_lo=_lo.replace('/*PREMI*/null',open('g102/premi.json',encoding='utf8').read())
_j=b.index("zPsReg('cls2000'");b=b[:_j]+_lo+"\n"+b[_j:]
_i=b.index("    sk.innerHTML='<div class=\"fa\"></div><div class=\"gr'");_j=b.index("  o.fuori=()=>{vivo=0;",_i)
b=b[:_i]+"    zLoApri(sk,x,{si,cr,sp,dx,dy});}\n"+b[_j:]
r("const f=()=>{sk.hidden=true;sk.innerHTML='';delete sk.dataset.v;};","const f=()=>{sk.hidden=true;sk.innerHTML='';sk.className='sk';delete sk.dataset.v;};za(sk.querySelector('.zl-b'),[{transform:'none'},{transform:'translateY(70px)',opacity:0}],{duration:190,fill:'forwards'});za(sk.querySelector('.zl-sc'),[{transform:'none'},{transform:'scale(1.06)'}],{duration:210,fill:'forwards'});")
r("if(!e.target.closest('.tg')||e.target.closest('.x'))chiudi();","if(!e.target.closest('.x,.gi,.gz')&&zLoClic(e,sk))return;if(!e.target.closest('.tg')||e.target.closest('.x'))chiudi();")

# ================= IL FISCHIO FINALE · la locandina torna, cambiata da quello che e' successo =================
r("#ui .zmi{all:unset;",open('g102/finali.css',encoding='utf8').read()+"\n#ui .zmi{all:unset;")
_j=b.index("zPsReg('cls2000'");b=b[:_j]+open('g102/finali.js',encoding='utf8').read()+"\n"+b[_j:]
def _fz(nome,idjs,okjs='ok'):
    global b
    i=b.index('function '+nome+'(');j=b.index('stage.appendChild(o);',i);assert j-i<4000,(nome,j-i)
    b=b[:j]+'stage.appendChild(o);zFzVeste(o,'+idjs+','+okjs+');'+b[j+len('stage.appendChild(o);'):]
_fz('zZaFine',"'zai1974'");_fz('zLgFinale','C.sfl');_fz('zRgFine',"PM?'col1999':X.id");_fz('zMsDopo',"'ctn2009'",'ok||tr');_fz('zDrFine','id');_fz('zJpFine',"'sma2001'");_fz('zTrFine','id')
