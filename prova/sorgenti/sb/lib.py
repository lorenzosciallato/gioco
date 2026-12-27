import numpy as np,subprocess,json,base64
from scipy.io import wavfile
from scipy.signal import lfilter,butter,sosfilt,resample_poly
S=44100
def L(k):
    x=wavfile.read(f'../el4/{k}.wav')[1]/32768;return np.stack([x,x],1) if x.ndim<2 else x
def _k(x):   # pesatura K (BS.1770) a 44100
    f0,G,Q=1681.974450955533,3.999843853973347,.7071752369554196;K=np.tan(np.pi*f0/S);Vh=10**(G/20);Vb=Vh**.4996667741545416;a0=1+K/Q+K*K
    y=lfilter([(Vh+Vb*K/Q+K*K)/a0,2*(K*K-Vh)/a0,(Vh-Vb*K/Q+K*K)/a0],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],x,axis=0)
    f0,Q=38.13547087602444,.5003270373238773;K=np.tan(np.pi*f0/S);a0=1+K/Q+K*K;return lfilter([1,-2,1],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],y,axis=0)
def mom(x,w=.4):      # sonorita' momentanea ogni 100 ms (una finestra)
    n=int(w*S);h=int(.1*S);x=np.concatenate([x,np.zeros((max(0,n-len(x)+1),2))]);p=np.cumsum(np.concatenate([[0],(_k(x)**2).sum(1)]));i=np.arange(0,len(x)-n+1,h);return -.691+10*np.log10((p[i+n]-p[i])/n+1e-12)
mmax=lambda x:mom(x).max()
media=lambda x:-.691+10*np.log10((_k(x)**2).sum(1).mean()+1e-12)
db=lambda v:10**(v/20)
def tp(x):return abs(resample_poly(x,4,1,axis=0)).max()
def limite(x,p=.89):   # limitatore con anticipo: tira giu' solo i picchi, senza squadrarli
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    y=abs(resample_poly(x,4,1,axis=0)).max(1);y=y[:len(y)//4*4].reshape(-1,4).max(1);y=np.concatenate([y,np.zeros(len(x)-len(y))]);g=np.minimum(1,p/(y+1e-9));w=int(.006*S)|1;g=minimum_filter1d(g,w);r=np.exp(-1/(.09*S));
    o=np.empty_like(g);c=1.
    for i,v in enumerate(g):
        c=v if v<c else 1-(1-c)*r if 1-(1-c)*r<v else v;o[i]=c
    return x*uniform_filter1d(o,w)[:,None]
def leggi(b64):
    r=subprocess.run('ffmpeg -v error -i - -f f32le -ac 2 -ar 44100 -',shell=1,input=base64.b64decode(b64),capture_output=True).stdout;return np.frombuffer(r,'f4').reshape(-1,2).astype(float)
def mono(b64):return subprocess.run('ffprobe -v error -show_entries stream=channels -of csv=p=0 -',shell=1,input=base64.b64decode(b64),capture_output=True,text=False).stdout.strip()==b'1'
def banca(f):
    t=open(f).read();return json.loads(t[t.index('={',25)+1:].rstrip(' ;\n'))
