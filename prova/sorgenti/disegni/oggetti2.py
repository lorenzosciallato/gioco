import json,re,os,numpy as np;from PIL import Image;from multiprocessing import Pool;from stringe import doppio
W='/home/claude/sz/';O=W+'imp/z/x3/';V=W+'imp/z/cal/vecchi/pub/'
def uno(n):
    f=V+n+'.webp';f=f if os.path.exists(f) else W+'pub/'+n+'.webp';a=Image.open(f)
    if n[:3]=='ib_':
        w,h=a.size;doppio(a.convert('RGB'),pieno=True).convert('RGB').resize((w*3//2,h*3//2),Image.LANCZOS).save(O+n+'.webp',quality=86,method=6)
    else:doppio(a).save(O+n+'.webp',quality=90,alpha_quality=95,method=6)
    return n
if __name__=='__main__':
    os.makedirs(O,exist_ok=True);L=[]
    for x in sorted(json.load(open(W+'cat/usati.json'))):
        n=x[:-5]
        if not re.match(r'ib?_.*webp$',x) or os.path.exists(W+'imp/z/x2/'+x) or re.match(r'i_(vl_|cal_|pic|c\d)',x):continue
        if n[:3]=='ib_' or max(Image.open(W+'pub/'+x).size)<=1000:L.append(n)
    with Pool(3) as P:P.map(uno,L)
    print(len(L),*L,sum(os.path.getsize(O+n+'.webp') for n in L)/1e6)
