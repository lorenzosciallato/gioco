# ogni disegno alla grandezza che serve davvero su uno schermo da 1080 (misurata giocando le scene: cat/mis*.json), +18% di margine
import json,os,re;from PIL import Image;from stringe import doppio
W='/home/claude/sz/';P=W+'pub/';O=W+'imp/z/x4/';V=W+'imp/z/cal/vecchi/pub/';os.makedirs(O,exist_ok=True)
D={}
for i in range(4):
    for k,v in json.load(open(W+f'cat/mis{i}.json')).items():D[k]=max(D.get(k,0),v)
def fam(n):return re.sub(r'\d$','',n)
F={}
for k,v in D.items():
    n=k[:-5]
    if re.match(r'i_(corpo|divanor|voltar|nuca|lenzr|bk|ab|as|inc|inb|inm|ins)\d',n):F[fam(n)]=max(F.get(fam(n),0),v/Image.open(P+k).size[1])
a0=a1=m0=m1=0;manca=[]
for x in sorted(json.load(open(W+'cat/usati.json'))):
    n=x[:-5]
    if not re.match(r'ib?_.*webp$',x) or re.match(r'i_(pic|vl_)',n):continue
    s=P+x;im=Image.open(s);w,h=im.size;m0+=w*h;a0+=os.path.getsize(s)
    if n[:3]=='ib_':q=Image.open(W+'imp/z/x3/sfondi_no/'+x);q.save(O+x,quality=84,method=6)
    elif re.match(r'i_c\d$',n):doppio(Image.open(V+x if os.path.exists(V+x) else s)).save(O+x,quality=88,alpha_quality=92,method=6)
    elif re.match(r'i_f[kdv]\d|i_inf\d',n):Image.open(s).save(O+x) if 0 else open(O+x,'wb').write(open(s,'rb').read())
    else:
        r=F.get(fam(n)) or ({'i_mistermx':.58,'i_urla':.8,'i_ciuccia':.76,'i_vestito':.43,'i_vestito5':.43}.get(n) or (D[x]/h if x in D else None))
        if r is None:manca.append(n);open(O+x,'wb').write(open(s,'rb').read())
        elif r*1.18>=.94:open(O+x,'wb').write(open(s,'rb').read())
        else:
            k=r*1.18;im=im.convert('RGBA').convert('RGBa');q=im.resize((max(8,round(w*k)),max(8,round(h*k))),Image.LANCZOS,reducing_gap=None).convert('RGBA');q.save(O+x,quality=90,alpha_quality=95,method=6)
    q=Image.open(O+x).size;m1+=q[0]*q[1];a1+=os.path.getsize(O+x)
print('punti',m0/1e6,m1/1e6,'file MB',a0/1e6,a1/1e6,'non misurati',manca)
print({f'inc{i}':Image.open(V+f'i_inc{i}.webp').size[1] for i in (1,2,3,4)})
