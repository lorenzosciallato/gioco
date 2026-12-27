import sys;sys.path.insert(0,'sb')
from lib import *
for b in ['','0','1','2','3','e34','e14','sc','cuo']:
    for k,v in banca(f'../g102/pub/suoni{b}.js').items():
        x=leggi(v)
        if mono(v):x=x  # ffmpeg ac 2 da mono: due canali uguali a piena ampiezza? vedi sotto
        print(b or 'com',k,'Mmax %.1f media %.1f tp %.2f'%(mmax(x),media(x),tp(x)))
