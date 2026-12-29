# monta la versione nuova sopra al gioco online (base.html): python3 monta.py
import re,json,os,sys
os.chdir('/home/claude/sz');b=open('base.html',encoding='utf8').read()
def r(a,c,n=1):
    global b
    k=b.count(a)
    if k!=n:raise SystemExit('NON TORNA (%d): %s'%(k,a[:140]))
    b=b.replace(a,c)
def fz(nome,*sost):
    global b
    L=[m.start() for m in re.finditer(r'(?:^|\n)(?:async )?function '+re.escape(nome)+r'\(',b)]
    if not L:raise SystemExit('manca la funzione '+nome)
    i=L[-1];m=re.search(r'\n(?:async )?(?:function |const |let |//)',b[i+2:]);j=i+2+m.start() if m else len(b);q=b[i:j]
    for a,c,n in sost:
        if q.count(a)!=n:raise SystemExit('NON TORNA in %s (%d): %s'%(nome,q.count(a),a[:120]))
        q=q.replace(a,c)
    b=b[:i]+q+b[j:]
for f in ['p_sfondi.py','p_carriera.py','p_bordo.py','p_locandine.py','p_bacheca.py','p_suoni.py','p_varie.py','p_idee.py','p_imprevisti.py','p_leggero.py','p_messico.py']:
    if os.path.exists(f):exec(open(f,encoding='utf8').read())
open('pub/index.html','w',encoding='utf8').write(b);print(len(b))
