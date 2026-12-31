# le immagini delle scene piccole viaggiano in un file solo per scena (il gioco pubblicato puo' avere al massimo 511 file)
import re,json,base64,os
S={'bimbi':'bimbi','trasloco':'trasloco','sagra':'sagra','radio':'radio','poker':'poker','losco':'losco','mingh':'minghioni','ko':'ko'}
M={}
for k,f in S.items():
    n=re.findall(r"'([^']+)'",re.search(r"ZSX\.%s=\{I:\[([^\]]*)\]"%k,open('sor/%s.js'%f,encoding='utf8').read()).group(1))
    for x in n:M.setdefault(x,set()).add(k)
tutto=''.join(open('sor/'+f,encoding='utf8').read() for f in os.listdir('sor') if f.endswith('.js') and f[:-3] not in S.values())
tutto+=open('base.html',encoding='utf8').read()
fn=lambda n:('ib_'+n[2:] if n.startswith('b_') else 'i_'+n)+'.webp'
P={}
for n,k in M.items():
    if len(k)==1 and "'%s'"%n not in tutto and fn(n) not in tutto:P.setdefault(next(iter(k)),[]).append(n)
for k,L in P.items():
    d=json.dumps({n:base64.b64encode(open('pub/'+fn(n),'rb').read()).decode() for n in L},separators=(',',':'));q='pub/k_%s.json'%k
    if not os.path.exists(q) or open(q).read()!=d:open(q,'w').write(d)
JS='const ZPK_={},ZPQ_={};for(const [k,l] of %s)for(const n of l.split(" "))ZPK_[n]=k;\n'%json.dumps([[k,' '.join(L)] for k,L in P.items()],separators=(',',':'))
JS+="const zPac=k=>ZPQ_[k]||(setTimeout(()=>{delete ZPQ_[k];},2e4),ZPQ_[k]=fetch('k_'+k+'.json').then(r=>{if(!r.ok)throw new Error('immagine '+k);return r.json();}).catch(e=>{delete ZPQ_[k];throw new Error('immagine '+k);}));\n"
FILE={fn(n):k for k,L in P.items() for n in L}
if __name__=='__main__':print({k:(len(L),os.path.getsize('pub/k_%s.json'%k)//1024) for k,L in P.items()})
