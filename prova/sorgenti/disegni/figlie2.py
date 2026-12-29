# le figlie del mister al doppio della definizione. python3 figlie2.py -> scrive in imp/z/x2/ (non nel gioco) e aggiorna le misure dei visi incinta in sor/viso.js
import re,json,os,numpy as np;from PIL import Image;from multiprocessing import Pool;from stringe import doppio
V='/home/claude/sz/imp/z/cal/vecchi/pub/i_';O='/home/claude/sz/imp/z/x2/';J='/home/claude/sz/sor/viso.js'
def uno(n):doppio(Image.open(V+n+'.webp')).save(O+f'i_{n}.webp',quality=90,alpha_quality=95,method=6,exact=False);return n
def atl(q):
    n,w,h,cel,due=q;I=Image.open(V+n+'.webp').convert('RGB');assert I.size==(w,h),(n,I.size,w,h);T=Image.new('RGB',(due[0]*2,due[1]*2),I.getpixel((w-1,h-1)))
    for (x,y,cw,ch),(X,Y) in cel:T.paste(doppio(I.crop((x,y,x+cw,y+ch)),pieno=True).convert('RGB'),(X*2,Y*2))
    T.save(O+f'i_{n}.webp',quality=92,method=6);return n,T.size
def main():
    s=open(J).read();E=[];dec=json.JSONDecoder()
    for m in re.finditer(r'(?:ZPU_E=|ZPU_E,|ZPU_IN=\{E:)(?=\{")',s):d,e=dec.raw_decode(s,m.end());E.append((m.end(),e,d))
    A=[];out=s
    for a,b,d in sorted(E,reverse=True):
        for k,e in d.items():
            n=e['atl'];cel={};w,h=e['w'],e['h'];iw=Image.open(V+n+'.webp').size
            two=n.startswith('inf') and iw==(w,h);hb=max(e['z'][z]['r'][3]-e['z'][z]['r'][1] for z in('os','od'));x0=min(p[0] for p in e['z']['b']['s'].values())
            # la prima cella di os/od (stato 0) non e' usata ma resta
            for z,c in e['z'].items():
                cw,ch=c['r'][2]-c['r'][0],c['r'][3]-c['r'][1]
                for l,p in c['s'].items():
                    q=(p[0]-x0,hb) if two and z=='b' else (p[0],p[1]);cel[(p[0],p[1],cw,ch)]=q;c['s'][l]=list(q)
            due=(max(x0,w-x0),hb+e['z']['b']['r'][3]-e['z']['b']['r'][1]) if two else (w,h);e['w'],e['h']=due;A.append((n,w,h,sorted(cel.items()),due))
        out=out[:a]+json.dumps(d,separators=(',',':'))+out[b:]
    L=[f'{p}{i}' for p in('corpo','divanor','voltar','nuca','lenzr','bk','ab','as') for i in range(1,6)]+[f'{p}{i}' for p in('inc','inb','inm','ins') for i in range(1,5)]
    with Pool(4) as P:
        for r in P.imap_unordered(atl,A):print(r)
        P.map(uno,L)
    open('/home/claude/sz/imp/z/x2/viso_dati.js','w').write(out);print(len(L),len(A),sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6)
if __name__=='__main__':os.makedirs(O,exist_ok=True);main()
