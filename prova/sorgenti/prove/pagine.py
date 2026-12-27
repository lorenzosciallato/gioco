# apre la bacheca subito (senza spettacolo) e fotografa ogni gruppo; uso: pagine.py W H nome [VINTE|TUTTE]
import sys;sys.path.insert(0,'par')
from tuo import *
import stati
W,H=int(sys.argv[1]),int(sys.argv[2]);nome=sys.argv[3];st=getattr(stati,sys.argv[4]) if len(sys.argv)>4 else ''
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    if st:ev(st)
    ev("ZSFQ=1;ZSFP=0;showModePicker();setTimeout(zSfApri,90);0");w(3000)
    n=ev("ZSFD.length")
    for i in range(n):
        ev(f"(()=>{{const s=document.querySelector('.zba .b-ps');s.scrollTo({{left:{i}*s.clientWidth,behavior:'auto'}});}})()");w(900);pg.screenshot(path=f'tmp/{nome}_p{i}.png')
    print('err',e);b.close()
